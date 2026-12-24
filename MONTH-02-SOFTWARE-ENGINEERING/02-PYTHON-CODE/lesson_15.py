"""
DAY 15 — TEST DOUBLES: FAKES, MOCKS, INJECTION, MONKEYPATCHING
One service, two implementations of it, and two ways to test it.

The feature: log study minutes, compute the streak, notify on day three.

    behaviour suite    fakes in, assertions on state and returned values
    interaction suite  mocks in, assertions on the calls that were made

Then the service is refactored to cache its reads. Behaviour is identical.
One suite stays green. The other one does not. That is the lesson.

A second part shows monkeypatching a module-level gateway, the alias that a
patch cannot reach, and the same code written for injection instead.

Usage
    python lesson_15.py

Exit code
    0  every suite behaves as designed, including the ones designed to fail
    1  a double did something this lesson does not predict
"""

from __future__ import annotations

import sys
from collections.abc import Callable
from dataclasses import dataclass
from datetime import date, timedelta
from typing import Protocol
from unittest.mock import patch

# ---------------------------------------------------------------------------
# The code under test
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Session:
    day: date
    minutes: int


def current_streak(sessions: list[Session], today: date) -> int:
    """Consecutive days with at least one session, ending today."""
    days = {session.day for session in sessions}
    streak = 0
    cursor = today
    while cursor in days:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


class Repository(Protocol):
    def add(self, session: Session) -> None: ...

    def all(self) -> list[Session]: ...


class Clock(Protocol):
    def today(self) -> date: ...


class Notifier(Protocol):
    def send(self, message: str) -> None: ...


class StudyService:
    """V1: reads the whole history after every write."""

    def __init__(self, repo: Repository, clock: Clock, notifier: Notifier):
        self.repo = repo
        self.clock = clock
        self.notifier = notifier

    def log(self, minutes: int) -> int:
        session = Session(self.clock.today(), minutes)
        self.repo.add(session)
        streak = current_streak(self.repo.all(), self.clock.today())
        if streak == 3:
            self.notifier.send(f"{streak} day streak")
        return streak


class CachedStudyService(StudyService):
    """V2: identical behaviour, but the history is read once and then cached."""

    def __init__(self, repo: Repository, clock: Clock, notifier: Notifier):
        super().__init__(repo, clock, notifier)
        self.cache: list[Session] | None = None

    def log(self, minutes: int) -> int:
        session = Session(self.clock.today(), minutes)
        self.repo.add(session)
        if self.cache is None:
            self.cache = self.repo.all()
        else:
            self.cache = [*self.cache, session]
        streak = current_streak(self.cache, self.clock.today())
        if streak == 3:
            self.notifier.send(f"{streak} day streak")
        return streak


# ---------------------------------------------------------------------------
# Fakes: small real objects. Mocks: recorders with expectations.
# ---------------------------------------------------------------------------
class FakeRepository:
    """State in, state out. It can be contract-tested like any other repository."""

    def __init__(self, sessions=()):
        self.sessions = list(sessions)

    def add(self, session: Session) -> None:
        self.sessions.append(session)

    def all(self) -> list[Session]:
        return list(self.sessions)


class FakeClock:
    def __init__(self, today: date):
        self.current = today

    def today(self) -> date:
        return self.current

    def advance(self, days: int = 1) -> None:
        self.current += timedelta(days=days)


class FakeNotifier:
    def __init__(self):
        self.outbox: list[str] = []

    def send(self, message: str) -> None:
        self.outbox.append(message)


class MockRepository:
    """An interaction double: it exists so a test can verify calls."""

    def __init__(self, sessions=()):
        self.sessions = list(sessions)
        self.calls: list[str] = []

    def add(self, session: Session) -> None:
        self.calls.append("add")
        self.sessions.append(session)

    def all(self) -> list[Session]:
        self.calls.append("all")
        return list(self.sessions)


class MockNotifier:
    def __init__(self):
        self.calls: list[str] = []

    def send(self, message: str) -> None:
        self.calls.append(message)


# ---------------------------------------------------------------------------
# A tiny harness, in the same shape as Days 13 and 14
# ---------------------------------------------------------------------------
Check = tuple[str, Callable[[], None]]


def failures(checks: list[Check]) -> list[str]:
    messages: list[str] = []
    for name, check in checks:
        try:
            check()
        except AssertionError as error:
            messages.append(f"{name}: {error}")
    return messages


def day(back: int = 0) -> date:
    return date(2026, 12, 25) - timedelta(days=back)


# ---- behaviour: the same six questions, asked of either implementation -----
def behaviour_suite(service_class) -> list[Check]:
    def make(history=()):
        repo = FakeRepository(history)
        clock = FakeClock(day())
        notifier = FakeNotifier()
        return service_class(repo, clock, notifier), repo, clock, notifier

    def first_session_starts_a_streak():
        service, _, _, _ = make()
        assert service.log(30) == 1

    def same_day_does_not_extend_the_streak():
        service, _, _, _ = make()
        service.log(30)
        assert service.log(45) == 1

    def a_gap_resets_the_streak():
        service, _, _, _ = make([Session(day(2), 30)])
        assert service.log(30) == 1

    def yesterday_plus_today_is_two():
        service, _, _, _ = make([Session(day(1), 25)])
        assert service.log(30) == 2

    def day_three_notifies_once():
        service, _, _, notifier = make([Session(day(2), 20), Session(day(1), 25)])
        assert service.log(30) == 3
        assert notifier.outbox == ["3 day streak"], notifier.outbox

    def before_the_goal_nothing_is_sent():
        service, _, _, notifier = make([Session(day(1), 25)])
        service.log(30)
        assert notifier.outbox == [], notifier.outbox

    return [
        ("first session starts a streak", first_session_starts_a_streak),
        ("same day does not extend the streak", same_day_does_not_extend_the_streak),
        ("a gap resets the streak", a_gap_resets_the_streak),
        ("yesterday plus today is two", yesterday_plus_today_is_two),
        ("day three notifies once", day_three_notifies_once),
        ("before the goal nothing is sent", before_the_goal_nothing_is_sent),
    ]


# ---- interaction: the same scenarios, but the assertions are about calls ---
def interaction_suite(service_class) -> list[Check]:
    def make(history=()):
        repo = MockRepository(history)
        clock = FakeClock(day())
        notifier = MockNotifier()
        return service_class(repo, clock, notifier), repo, notifier

    def log_writes_then_reads():
        service, repo, _ = make()
        service.log(30)
        assert repo.calls == ["add", "all"], repo.calls

    def every_log_reads_the_history():
        service, repo, _ = make()
        service.log(30)
        service.log(45)
        assert repo.calls == ["add", "all", "add", "all"], repo.calls

    def one_read_per_write():
        service, repo, _ = make()
        for minutes in (20, 25, 30):
            service.log(minutes)
        reads = repo.calls.count("all")
        writes = repo.calls.count("add")
        assert reads == writes, f"{reads} reads for {writes} writes"

    def the_notifier_is_told_exactly_once():
        service, _, notifier = make([Session(day(2), 20), Session(day(1), 25)])
        service.log(30)
        assert notifier.calls == ["3 day streak"], notifier.calls

    return [
        ("log writes then reads", log_writes_then_reads),
        ("every log reads the history", every_log_reads_the_history),
        ("one read per write", one_read_per_write),
        ("the notifier is told exactly once", the_notifier_is_told_exactly_once),
    ]


# ---- the fake must earn trust the same way any implementation must ---------
def contract_suite() -> list[Check]:
    def starts_empty():
        assert FakeRepository().all() == []

    def add_then_all():
        repo = FakeRepository()
        session = Session(day(), 30)
        repo.add(session)
        assert repo.all() == [session]

    def all_returns_a_copy():
        repo = FakeRepository()
        repo.add(Session(day(), 30))
        snapshot = repo.all()
        snapshot.append(Session(day(), 99))
        assert len(repo.all()) == 1, "all() must not hand out internal state"

    return [
        ("contract: starts empty", starts_empty),
        ("contract: add then all", add_then_all),
        ("contract: all returns a copy", all_returns_a_copy),
    ]


# ---------------------------------------------------------------------------
# Part two: a module-level gateway, monkeypatched — and the same logic injected
# ---------------------------------------------------------------------------
SMTP_OUTBOX: list[str] = []


def send_email(message: str) -> None:
    """The real gateway. A test must never let this run."""
    SMTP_OUTBOX.append(message)


def legacy_report(streak: int) -> str:
    """Old code: the collaborator is a module-level name, not a parameter."""
    if streak >= 3:
        send_email(f"streak: {streak}")
        return "notified"
    return "silent"


EMAIL_ALIAS = send_email  # another module did `from here import send_email`


def aliased_report(streak: int) -> str:
    if streak >= 3:
        EMAIL_ALIAS(f"streak: {streak}")
        return "notified"
    return "silent"


def injectable_report(streak: int, send=send_email) -> str:
    """The same logic, with the collaborator passed in."""
    if streak >= 3:
        send(f"streak: {streak}")
        return "notified"
    return "silent"


def patch_suite() -> list[Check]:
    def patch_intercepts_the_direct_call():
        SMTP_OUTBOX.clear()
        with patch(f"{__name__}.send_email") as mocked:
            assert legacy_report(3) == "notified"
            mocked.assert_called_once_with("streak: 3")
        assert SMTP_OUTBOX == [], "the real gateway must not run"

    def the_same_patch_misses_the_alias():
        SMTP_OUTBOX.clear()
        with patch(f"{__name__}.send_email"):
            aliased_report(3)
        # The demonstration: the patch looked successful and the email still went out.
        assert SMTP_OUTBOX == ["streak: 3"], SMTP_OUTBOX
        SMTP_OUTBOX.clear()

    def injection_needs_no_patch():
        SMTP_OUTBOX.clear()
        sent: list[str] = []
        assert injectable_report(3, send=sent.append) == "notified"
        assert sent == ["streak: 3"]
        assert SMTP_OUTBOX == [], "the real gateway must not run"

    return [
        ("patch intercepts the direct call", patch_intercepts_the_direct_call),
        ("the same patch misses the alias", the_same_patch_misses_the_alias),
        ("injection needs no patch", injection_needs_no_patch),
    ]


def main() -> int:
    versions = (("V1", StudyService), ("V2", CachedStudyService))
    results = {
        label: {
            "behaviour": failures(behaviour_suite(service_class)),
            "interaction": failures(interaction_suite(service_class)),
        }
        for label, service_class in versions
    }
    sizes = {"behaviour": len(behaviour_suite(StudyService)), "interaction": 4}

    print("THE REFACTOR, MEASURED")
    print("  V1 reads the history after every write; V2 caches it. Behaviour is identical.\n")
    print(f"  {'suite':<14}{'V1 (before)':>14}{'V2 (after)':>14}")
    for suite_name, size in sizes.items():
        cells = []
        for label, _ in versions:
            broken = len(results[label][suite_name])
            cells.append(f"{size - broken}/{size}" + ("" if broken == 0 else "  RED"))
        print(f"  {suite_name:<14}{cells[0]:>14}{cells[1]:>14}")

    print("\n  what the interaction suite said about V2:")
    for message in results["V2"]["interaction"]:
        print(f"    {message}")
    if not results["V2"]["interaction"]:
        print("    nothing — which would contradict this lesson")

    print("\nTRUSTING THE FAKE\n")
    contract_failures = failures(contract_suite())
    for name, _ in contract_suite():
        print(f"  {'FAIL' if any(name in m for m in contract_failures) else 'PASS'}  {name}")

    print("\nMONKEYPATCH, AND ITS LIMITS\n")
    patch_failures = failures(patch_suite())
    for name, _ in patch_suite():
        print(f"  {'FAIL' if any(name in m for m in patch_failures) else 'PASS'}  {name}")
    for message in patch_failures:
        print(f"      {message}")

    v2_interaction = results["V2"]["interaction"]
    checks = [
        ("behaviour is green before the refactor", not results["V1"]["behaviour"]),
        ("behaviour is green after the refactor", not results["V2"]["behaviour"]),
        ("the interaction suite was green before", not results["V1"]["interaction"]),
        ("the interaction suite broke on the refactor", len(v2_interaction) == 2),
        (
            "every interaction failure is about reads, not behaviour",
            all("all" in message or "read" in message for message in v2_interaction),
        ),
        ("the fake satisfies the repository contract", not contract_failures),
        ("the patch demonstrations behaved as documented", not patch_failures),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} design checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("Fakes survived the refactor. Mocks described the old implementation.")
        return 0

    print("A double is not doing what this lesson claims.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
