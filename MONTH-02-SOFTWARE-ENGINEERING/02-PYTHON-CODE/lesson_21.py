"""
DAY 21 — LINUX I: FILES, PERMISSIONS, PIPES, PROCESSES
Everything here is executed, not described. Where the host OS refuses to
model POSIX (Windows has no real mode bits), the lab says so instead of
pretending.

    permissions  mode bits, umask, the setuid flag, and a real read-only file
    pipes        two real child processes joined by an OS pipe, plus > and >>
    processes    exit codes, a hard kill, and a cooperative shutdown
    signals      what SIGTERM, SIGINT and SIGKILL actually promise

Usage
    python lesson_21.py

Exit code
    0  every permission, pipe and process check behaved as documented
    1  the host disagreed with this lesson
"""

from __future__ import annotations

import os
import stat
import subprocess
import sys
import tempfile
import time
from pathlib import Path

POSIX = os.name == "posix"

# ---------------------------------------------------------------------------
# Part 1: the permission model, and one real permission failure
# ---------------------------------------------------------------------------
def describe_mode(mode: int) -> str:
    """`0o644` → `-rw-r--r--`, the way `ls -l` shows it, including setuid."""
    kind = "d" if stat.S_ISDIR(mode) else "-"
    bits = ""
    for shift in (6, 3, 0):
        chunk = (mode >> shift) & 0o7
        bits += "r" if chunk & 0o4 else "-"
        bits += "w" if chunk & 0o2 else "-"
        bits += "x" if chunk & 0o1 else "-"
    # bits is user rwx, group rwx, other rwx: the execute slot is 2, 5 and 8.
    special = [(2, stat.S_ISUID, "s"), (5, stat.S_ISGID, "s"), (8, stat.S_ISVTX, "t")]
    for index, flag, letter in special:
        if mode & flag:
            # `s` means executable and setuid; `S` means setuid without execute.
            bits = bits[:index] + (letter if bits[index] == "x" else letter.upper()) + bits[index + 1:]
    return kind + bits



def apply_umask(requested: int, umask: int) -> int:
    """A new file never gets the bits the umask forbids."""
    return requested & ~umask & 0o777


def has_setuid(mode: int) -> bool:
    return bool(mode & stat.S_ISUID)


def is_world_writable(mode: int) -> bool:
    return bool(mode & 0o002)


# ---------------------------------------------------------------------------
# Part 2: pipes — two real processes, one real pipe
# ---------------------------------------------------------------------------
PRODUCER = """
import sys

for word in ["b", "a", "b", "c", "b"]:
    print(word, flush=True)
"""

CONSUMER = """
import collections
import sys

counts = collections.Counter(line.strip() for line in sys.stdin if line.strip())
for word, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
    print(f"{word} {count}")
"""

# ---------------------------------------------------------------------------
# Part 3: processes — exit codes, a hard kill, a cooperative shutdown
# ---------------------------------------------------------------------------
EXITER = "import sys; sys.exit(3)"

LONG_RUNNER = """
import sys
import time

print("ready", flush=True)
try:
    for _ in range(200):
        time.sleep(0.05)
except KeyboardInterrupt:
    sys.exit(0)
"""

COOPERATIVE_WORKER = """
import sys

print("ready", flush=True)
for line in sys.stdin:
    if line.strip() == "stop":
        print("shutting down", flush=True)
        sys.exit(0)
print("input closed; shutting down", flush=True)
"""


def run_pipeline() -> str:
    """Producer stdout → consumer stdin, through an OS pipe, no shell."""
    producer = subprocess.Popen(
        [sys.executable, "-c", PRODUCER], stdout=subprocess.PIPE, text=True
    )
    consumer = subprocess.Popen(
        [sys.executable, "-c", CONSUMER],
        stdin=producer.stdout,
        stdout=subprocess.PIPE,
        text=True,
    )
    if producer.stdout is not None:
        producer.stdout.close()
    output = consumer.communicate()[0]
    producer.wait()
    return output.strip()


def main() -> int:
    print(f"HOST: {os.name}  (python {sys.version.split()[0]})\n")

    # ---- permissions ------------------------------------------------------
    print("PERMISSIONS\n")
    table = [(0o644, "a normal file"), (0o600, "a secret"), (0o755, "an executable")]
    for mode, note in table:
        print(f"  {mode:#05o}  {describe_mode(mode)}  {note}")
    print(f"\n  {0o4755:#06o}  {describe_mode(0o4755)}  setuid? {has_setuid(0o4755)}")
    print(f"  {0o1777:#06o}  {describe_mode(0o1777)}  sticky? {bool(0o1777 & stat.S_ISVTX)}")
    print(f"\n  umask 022, requested 666 → {apply_umask(0o666, 0o022):#05o} "
          f"({describe_mode(apply_umask(0o666, 0o022))})")
    print(f"  umask 077, requested 666 → {apply_umask(0o666, 0o077):#05o} "
          f"({describe_mode(apply_umask(0o666, 0o077))})")

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)

        secret = root / "secret.txt"
        secret.write_text("token\n", encoding="utf-8")
        os.chmod(secret, 0o444)
        real_mode = stat.S_IMODE(secret.stat().st_mode)
        try:
            secret.write_text("overwritten\n", encoding="utf-8")
            read_only_blocked = False
        except PermissionError:
            read_only_blocked = True
        finally:
            os.chmod(secret, 0o644)
        print(f"\n  chmod 0444 then write → PermissionError: {read_only_blocked}")
        print(f"  stat reports  {real_mode:#05o}  {describe_mode(real_mode)}"
              f"{'' if POSIX else '   (windows keeps only the read-only bit)'}")

        # ---- pipes --------------------------------------------------------
        print("\nPIPES\n")
        pipeline = run_pipeline()
        for line in pipeline.splitlines():
            print(f"  {line}")

        log = root / "out.log"
        log.write_text("first\n", encoding="utf-8")
        with log.open("w", encoding="utf-8") as handle:
            handle.write("second\n")
        truncated = log.read_text(encoding="utf-8")
        with log.open("a", encoding="utf-8") as handle:
            handle.write("third\n")
        appended = log.read_text(encoding="utf-8")
        print(f"\n  '>' leaves {truncated!r}")
        print(f"  '>>' leaves {appended!r}")

        noisy = subprocess.run(
            [sys.executable, "-c", "import sys; print('out'); print('err', file=sys.stderr)"],
            capture_output=True,
            text=True,
            check=False,
        )
        print(f"  stderr separated: stdout={noisy.stdout.strip()!r} stderr={noisy.stderr.strip()!r}")

        # ---- processes ----------------------------------------------------
        print("\nPROCESSES\n")
        failing = subprocess.run([sys.executable, "-c", EXITER], check=False)
        print(f"  sys.exit(3) surfaces as returncode {failing.returncode}")

        victim = subprocess.Popen(
            [sys.executable, "-c", LONG_RUNNER],
            stdout=subprocess.PIPE,
            text=True,
        )
        if victim.stdout is not None:
            victim.stdout.readline()
        alive_before = victim.poll() is None
        victim.terminate()
        victim.wait(timeout=10)
        print(f"  hard kill: alive before={alive_before}, returncode={victim.returncode}")

        worker = subprocess.Popen(
            [sys.executable, "-c", COOPERATIVE_WORKER],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            text=True,
        )
        if worker.stdout is not None:
            worker.stdout.readline()
        started = time.perf_counter()
        output, _ = worker.communicate("stop\n", timeout=10)
        elapsed_ms = (time.perf_counter() - started) * 1000
        print(f"  cooperative stop: returncode={worker.returncode}, "
              f"said {output.strip()!r} in {elapsed_ms:.0f} ms")

        # ---- signals ------------------------------------------------------
        print("\nSIGNALS\n")
        print("  SIGTERM  polite request; a handler may run, then the process exits")
        print("  SIGINT   what Ctrl-C sends; same deal, catchable")
        print("  SIGKILL  cannot be caught or ignored; no cleanup, no flush")
        print(f"  on this host, terminate() maps to "
              f"{'SIGTERM' if POSIX else 'TerminateProcess (no handler runs)'}")

        checks = [
            ("644 reads as -rw-r--r--", describe_mode(0o644) == "-rw-r--r--"),
            ("600 reads as -rw-------", describe_mode(0o600) == "-rw-------"),
            ("755 reads as -rwxr-xr-x", describe_mode(0o755) == "-rwxr-xr-x"),
            ("umask 022 turns 666 into 644", apply_umask(0o666, 0o022) == 0o644),
            ("umask 077 turns 666 into 600", apply_umask(0o666, 0o077) == 0o600),
            ("the setuid bit is visible", has_setuid(0o4755) and not has_setuid(0o755)),
            ("setuid shows as s, not x", describe_mode(0o4755) == "-rwsr-xr-x"),
            ("the sticky bit shows as t", describe_mode(0o1777) == "-rwxrwxrwt"),
            ("777 is flagged world-writable", is_world_writable(0o777)),
            ("a read-only file refuses writes", read_only_blocked),
            ("the pipe produced sorted counts", pipeline == "b 3\na 1\nc 1"),
            ("'>' truncates", truncated == "second\n"),
            ("'>>' appends", appended == "second\nthird\n"),
            ("stderr is separated from stdout", noisy.stdout.strip() == "out" and noisy.stderr.strip() == "err"),
            ("exit code 3 is preserved", failing.returncode == 3),
            ("the child was alive before the kill", alive_before),
            ("a hard kill is not a clean exit", victim.returncode != 0),
            ("a cooperative stop exits 0 and says goodbye", worker.returncode == 0 and "shutting down" in output),
        ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} system checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A hard kill has no cleanup. Only a protocol gets you a goodbye.")
        return 0

    print("The host disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
