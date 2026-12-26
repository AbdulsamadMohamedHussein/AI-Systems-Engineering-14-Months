"""
DAY 22 — LINUX II: SHELL, ENVIRONMENT, CRON, SSH
Four things are measured, and three of them are executed by a real shell.

    strict mode   `set -e`, `set -u`, `set -o pipefail` — each one turned on
                  and off, against a script that is designed to expose it
    exit codes    a deploy script with 0 / 1 / 2 / 3 / 4, run under five
                  conditions, so the contract is observed instead of promised
    cron          a crontab linter, plus a real non-overlapping run using
                  `mkdir` as an atomic lock (portable, no flock needed)
    ssh           a command-line linter: no passwords, BatchMode, host key
                  policy, and an explicit key

Usage
    python lesson_22.py

Exit code
    0  the shell behaved as documented and every lint behaved as documented
    1  no usable bash, or a measurement disagreed with the lesson
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

BASH_CANDIDATES = [
    "bash",
    "/bin/bash",
    "/usr/bin/bash",
    r"C:\Program Files\Git\bin\bash.exe",
    r"C:\Program Files\Git\usr\bin\bash.exe",
]


def find_bash() -> str | None:
    """A bash that actually runs, not just one that exists on PATH."""
    for candidate in BASH_CANDIDATES:
        try:
            probe = subprocess.run(
                [candidate, "-c", "echo ok"], capture_output=True, text=True, timeout=15, check=False
            )
        except (OSError, subprocess.SubprocessError):
            continue
        if probe.returncode == 0 and "ok" in probe.stdout:
            return candidate
    return None


# ---------------------------------------------------------------------------
# The deploy script: strict mode, a required secret, and four exit codes
# ---------------------------------------------------------------------------
DEPLOY = """#!/usr/bin/env bash
set -euo pipefail
IFS=$'\\n\\t'

readonly APP_DIR="${APP_DIR:-app}"
readonly DEPENDENCY="${DEPENDENCY:-tar}"
readonly TOKEN="${API_TOKEN:?API_TOKEN is required}"
readonly TARGET="${1:-}"

usage() { echo "usage: deploy.sh <host>" >&2; exit 2; }
die() { echo "error: $1" >&2; exit "${2:-1}"; }

[[ -n "$TARGET" ]] || usage
command -v "$DEPENDENCY" >/dev/null 2>&1 || die "$DEPENDENCY is missing" 3
[[ -f "$APP_DIR/app.py" ]] || die "no app.py in $APP_DIR" 4

echo "token accepted: ${#TOKEN} characters"
echo "deployed to $TARGET"
"""

# Each pair isolates one part of strict mode.
STRICT_CASES = [
    ("set -e on, a failing command", "set -e\nfalse\necho reached\n", 1, False),
    ("set -e off, same script", "false\necho reached\n", 0, True),
    ("set -u on, an unset variable", "set -u\necho \"$MISSING\"\n", 1, False),
    ("set -eo pipefail, failure mid-pipeline", "set -eo pipefail\nfalse | true\necho reached\n", 1, False),
    ("set -e alone, same pipeline", "set -e\nfalse | true\necho reached\n", 0, True),
]

BAD_SCRIPT = """#!/bin/sh
TOKEN=hardcoded-secret
cd /srv/app
rm -rf $BUILD_DIR/
echo done
"""


def shell_findings(script: str) -> list[str]:
    findings: list[str] = []
    lines = script.splitlines()

    if not lines or not lines[0].startswith("#!"):
        findings.append("no shebang")
    elif "bash" not in lines[0]:
        findings.append("shebang does not name bash")
    elif "env bash" not in lines[0]:
        findings.append("shebang is not portable between systems")

    for flag, label in (("-e", "set -e"), ("-u", "set -u")):
        if not re.search(rf"^set -[a-z]*{flag[1:]}", script, re.M):
            findings.append(f"{label} is missing")
    if not re.search(r"^set -[a-z]*o pipefail", script, re.M):
        findings.append("set -o pipefail is missing; a pipeline hides failures")

    if not re.search(r"^IFS=", script, re.M):
        findings.append("IFS is not set; loops will split on spaces")

    for line in lines:
        if re.match(r"^\s*cd\s+[^\n]*$", line) and "||" not in line:
            findings.append("`cd` without `|| exit`: a failed cd continues in the wrong directory")
        if "rm -rf" in line and "$" in line and ':?' not in line:
            findings.append("`rm -rf` on a variable without a `${VAR:?}` guard")
        if re.search(r"\$\{?[A-Za-z_]\w*\}?", line) and "[[ " in line and '"' not in line:
            findings.append(f"unquoted variable in a test: {line.strip()}")

    secret_assignment = re.compile(
        r"^\s*(?:readonly\s+|export\s+)?([A-Z_]*(?:TOKEN|SECRET|PASSWORD|API_KEY)[A-Z_]*)\s*=\s*(.+)$",
        re.M,
    )
    for match in secret_assignment.finditer(script):
        value = match.group(2).strip()
        if not value.startswith(("${", '"${', "'${")):
            findings.append(f"{match.group(1)} is assigned a literal; read it from the environment")

    return findings


# ---------------------------------------------------------------------------
# cron: the linter, and a real non-overlapping run
# ---------------------------------------------------------------------------
BAD_CRONTAB = """* * * * * sync.sh > /dev/null
"""

GOOD_CRONTAB = """PATH=/usr/local/bin:/usr/bin:/bin
MAILTO=ops@example.com
*/15 * * * * /usr/bin/flock -n /tmp/sync.lock /srv/app/sync.sh >> /var/log/sync.log 2>&1
"""


def cron_findings(crontab: str) -> list[str]:
    findings: list[str] = []
    if not re.search(r"^PATH=", crontab, re.M):
        findings.append("PATH is not set; cron's default PATH will not find your tools")
    if not re.search(r"^MAILTO=", crontab, re.M):
        findings.append("MAILTO is not set; failures will be mailed to the local user and lost")

    for number, line in enumerate(crontab.splitlines(), start=1):
        if not line.strip() or line.lstrip().startswith("#") or re.match(r"^[A-Z]+=", line):
            continue
        fields = line.split()
        if len(fields) < 6:
            findings.append(f"line {number}: fewer than five schedule fields plus a command")
            continue
        command = " ".join(fields[5:])
        if not command.startswith("/"):
            findings.append(f"line {number}: command is not an absolute path")
        if "flock" not in command and "mkdir" not in command:
            findings.append(f"line {number}: no overlap guard; a slow run will pile up")
        if ">" not in command:
            findings.append(f"line {number}: no output redirection; the failure disappears")
        if "2>&1" not in command:
            findings.append(f"line {number}: stderr is not redirected")
    return findings


GUARDED_JOB = """#!/usr/bin/env bash
set -euo pipefail
lockdir="${LOCK_DIR:-.sync.lock}"
if ! mkdir "$lockdir" 2>/dev/null; then
  echo "already running; exiting" >&2
  exit 75
fi
trap 'rmdir "$lockdir"' EXIT
sleep "${1:-0}"
echo "work done"
"""


# ---------------------------------------------------------------------------
# ssh: the command-line rules that matter
# ---------------------------------------------------------------------------
BAD_SSH = "sshpass -p 'hunter2' ssh -o StrictHostKeyChecking=no deploy@host 'systemctl restart app'"

GOOD_SSH = (
    "ssh -i ~/.ssh/deploy_ed25519 -o BatchMode=yes "
    "-o StrictHostKeyChecking=accept-new deploy@host 'systemctl restart app'"
)


def ssh_findings(command: str) -> list[str]:
    findings: list[str] = []
    if "sshpass" in command or re.search(r"\s-p\s", command):
        findings.append("password authentication; use a key")
    if "-o BatchMode=yes" not in command:
        findings.append("BatchMode is not set; a prompt will hang an unattended job")
    if "StrictHostKeyChecking=no" in command:
        findings.append("host key checking is disabled; pin or accept-new instead")
    elif "StrictHostKeyChecking" not in command:
        findings.append("no host key policy stated")
    if " -i " not in command:
        findings.append("no explicit identity file; the job depends on an interactive agent")
    return findings


def main() -> int:
    bash = find_bash()
    print(f"BASH: {bash or 'not found'}\n")
    if bash is None:
        print("No working bash. Install Git Bash, WSL, or run this on Linux.")
        return 1

    print(f"bash is {subprocess.run([bash, '-c', 'echo $BASH_VERSION'], capture_output=True, text=True, check=False).stdout.strip()}\n")

    clean_env = {key: value for key, value in os.environ.items() if key != "API_TOKEN"}

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)
        deploy = root / "deploy.sh"
        deploy.write_text(DEPLOY, encoding="utf-8", newline="\n")

        def run(*args: str, env_extra: dict | None = None) -> subprocess.CompletedProcess:
            return subprocess.run(
                [bash, "deploy.sh", *args],
                cwd=root,
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
                env={**clean_env, **(env_extra or {})},
            )

        # app.py absent → exit 4; present → exit 0
        no_app = run("host-1", env_extra={"API_TOKEN": "abc123"})

        (root / "app").mkdir()
        (root / "app" / "app.py").write_text("print('hi')\n", encoding="utf-8")

        no_arg = run(env_extra={"API_TOKEN": "abc123"})
        no_token = run("host-1")
        # The dependency is injectable, so its absence is testable.
        no_dep = run("host-1", env_extra={"API_TOKEN": "abc123", "DEPENDENCY": "no-such-tool-xyz"})
        happy = run("host-1", env_extra={"API_TOKEN": "abc123"})

        print("STRICT MODE, MEASURED\n")
        print(f"  {'script':<38}{'exit':>6}  reached the end?")
        strict_results: list[tuple[str, int, bool]] = []
        for index, (label, body, expected_code, expected_reach) in enumerate(STRICT_CASES):
            path = root / f"strict_{index}.sh"
            path.write_text(body, encoding="utf-8", newline="\n")
            done = subprocess.run(
                [bash, path.name], cwd=root, capture_output=True, text=True, timeout=30, check=False
            )
            reached = "reached" in done.stdout
            strict_results.append((label, done.returncode, reached))
            flag = "" if (done.returncode == expected_code and reached == expected_reach) else "   <- unexpected"
            print(f"  {label:<38}{done.returncode:>6}  {reached}{flag}")

        print("\nEXIT CODES, OBSERVED\n")
        scenarios = [
            ("no argument", no_arg, 2, "usage:"),
            ("API_TOKEN unset", no_token, 1, "API_TOKEN"),
            ("a dependency missing", no_dep, 3, "tar is missing"),
            ("happy path", happy, 0, "deployed to host-1"),
        ]
        for label, done, expected, needle in scenarios:
            stream = done.stderr if expected else done.stdout
            ok = done.returncode == expected and needle in stream
            print(f"  {label:<18} exit={done.returncode} (want {expected})  {'PASS' if ok else 'FAIL'}")

        print("\n  a missing dependency is a distinct code: 3, not 1")
        print(f"  the secret is never printed, only its length: "
              f"{'token accepted' in happy.stdout}")
        print(f"  app.py absent first → exit {no_app.returncode}")

        # ---- cron ---------------------------------------------------------
        print("\nCRON\n")
        bad_cron = cron_findings(BAD_CRONTAB)
        good_cron = cron_findings(GOOD_CRONTAB)
        for finding in bad_cron:
            print(f"  {finding}")
        print(f"  the fixed crontab has {len(good_cron)} findings")

        guarded = root / "sync.sh"
        guarded.write_text(GUARDED_JOB, encoding="utf-8", newline="\n")
        lockdir = root / ".sync.lock"
        long_run = subprocess.Popen(
            [bash, "sync.sh", "2"], cwd=root, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True
        )
        # Wait for the lock to exist, otherwise the "second" run races the first.
        deadline = time.time() + 10
        while not lockdir.exists() and time.time() < deadline:
            time.sleep(0.02)
        second = subprocess.run(
            [bash, "sync.sh", "0"], cwd=root, capture_output=True, text=True, timeout=30, check=False
        )
        first_out, _ = long_run.communicate(timeout=60)
        overlapping = second.returncode
        print(f"\n  first run (slow): finished, said {first_out.strip()!r}")
        print(f"  second run while locked: exit {overlapping} (75 = EX_TEMPFAIL, try later)")
        print("  after the first exits, a third run: ", end="")
        third = subprocess.run(
            [bash, "sync.sh", "0"], cwd=root, capture_output=True, text=True, timeout=30, check=False
        )
        print(f"exit {third.returncode}")

        # ---- ssh ----------------------------------------------------------
        print("\nSSH\n")
        bad_ssh = ssh_findings(BAD_SSH)
        good_ssh = ssh_findings(GOOD_SSH)
        for finding in bad_ssh:
            print(f"  {finding}")
        print(f"  the fixed command has {len(good_ssh)} findings")

        # ---- lint the deploy script itself --------------------------------
        print("\nSCRIPT LINT\n")
        bad_findings = shell_findings(BAD_SCRIPT)
        good_findings = shell_findings(DEPLOY)
        for finding in bad_findings:
            print(f"  {finding}")
        print(f"\n  the deploy script has {len(good_findings)} findings")
        for finding in good_findings:
            print(f"    {finding}")

    strict_ok = all(
        result[1] == case[2] and result[2] == case[3]
        for result, case in zip(strict_results, STRICT_CASES, strict=True)
    )

    checks = [
        ("a working bash was found", bash is not None),
        ("set -e aborts before the end", strict_results[0][1] == 1 and not strict_results[0][2]),
        ("without set -e the script continues", strict_results[1][1] == 0 and strict_results[1][2]),
        ("set -u rejects an unset variable", strict_results[2][1] == 1),
        ("pipefail surfaces a mid-pipeline failure", strict_results[3][1] == 1),
        ("without pipefail the failure is hidden", strict_results[4][1] == 0),
        ("every strict-mode case matched", strict_ok),
        ("no argument exits 2 with usage", no_arg.returncode == 2 and "usage:" in no_arg.stderr),
        ("a missing secret exits 1 and names it", no_token.returncode == 1 and "API_TOKEN" in no_token.stderr),
        ("a missing dependency exits 3", no_dep.returncode == 3 and "no-such-tool-xyz is missing" in no_dep.stderr),
        ("an absent app.py exits 4, not 1", no_app.returncode == 4 and "no app.py" in no_app.stderr),
        ("the happy path exits 0", happy.returncode == 0 and "deployed to host-1" in happy.stdout),
        ("the secret value is never printed", "abc123" not in happy.stdout),
        ("the bad crontab is rejected", len(bad_cron) >= 4),
        ("the fixed crontab is clean", good_cron == []),
        ("a concurrent run is refused", overlapping == 75),
        ("the lock is released afterwards", third.returncode == 0),
        ("the bad ssh command is rejected", len(bad_ssh) >= 4),
        ("the fixed ssh command is clean", good_ssh == []),
        ("the bad script is rejected", len(bad_findings) >= 4),
        ("the deploy script is clean", good_findings == []),
    ]

    print("\n" + "-" * 66)
    for label, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}   {label}")
    passed = sum(1 for _, ok in checks if ok)
    print(f"{passed}/{len(checks)} shell checks passed")
    print("-" * 66)

    if passed == len(checks):
        print("A script that cannot fail loudly is a script that fails silently.")
        return 0

    print("The shell disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
