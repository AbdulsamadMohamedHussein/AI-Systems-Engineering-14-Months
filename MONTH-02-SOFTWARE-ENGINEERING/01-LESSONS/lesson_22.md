<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 22 — LINUX II

### SHELL SCRIPTS · ENVIRONMENT · CRON · SSH

<img src="https://img.shields.io/badge/BASH-5.2-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-04_DOCS_TOOLING-F59E0B?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_22-16A34A?style=for-the-badge" />

<br>

**5 STRICT-MODE MEASUREMENTS · 5 EXIT CODES · 1 REAL LOCK · 21 CHECKS**

*A script that cannot fail loudly is a script that fails silently.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why Scripts Outlive Their Authors
3. The Shebang
4. `set -e`: and What It Really Does
5. `set -u`: the Cheapest Bug Catcher
6. `set -o pipefail`: the One People Forget
7. `IFS`: the Silent Splitter
8. Quoting: the Only Rule That Matters
9. Exit Codes as a Contract
10. `die`, `usage`, and Named Failures
11. Environment Variables and Secrets
12. Letting a Variable Be Missing: `${VAR:?}`
13. Config Resolution Order
14. `trap`: Cleanup That Runs
15. Atomic Locks Without `flock`
16. Cron: Five Fields and a World of Pain
17. Why Cron Fails Silently
18. Overlapping Runs
19. Logging From Cron
20. SSH: Keys, Not Passwords
21. `BatchMode` and Host Key Policy
22. `known_hosts` and the TOFU Problem
23. The Deploy Loop, End to End
24. Shell or Python, Revisited
25. Portability Notes
26. The Lab You Ran
27. Anti-Patterns
28. Cheat Sheet
29. Exercises
30. Assessment
31. What Comes Next
32. Revision Notes + Checklist

---

# 1. LEARNING OBJECTIVES

By the end of today you can:

- Write a script that stops on the first failure, refuses undefined variables, and does not hide a
  mid-pipeline error — and prove each of those with a measurement.
- Design an exit-code contract that a caller can branch on, and keep secrets out of the file.
- Use `trap` and an atomic `mkdir` lock so two runs cannot overlap.
- Write a crontab entry that survives its own failure, and lint one that will not.
- Make an unattended `ssh` command that cannot prompt, and explain the host-key policy trade-off.

---

# 2. WHY SCRIPTS OUTLIVE THEIR AUTHORS

A shell script is the most durable artefact most teams own. It is copied into a Dockerfile, then
into a CI step, then into a runbook, then into someone's history — usually without its
assumptions.

That durability is why the discipline matters more here than in application code: **a bug in a
deploy script runs at the worst possible moment, with the least oversight, and leaves the least
evidence.** Everything in this lesson is about making failures loud, early, and legible.

---

# 3. THE SHEBANG

```bash
#!/usr/bin/env bash
```

- `#!/usr/bin/env bash` finds bash on `PATH`; `#!/bin/bash` assumes it is at `/bin/bash`.
- On macOS, `/bin/bash` is 3.2; Homebrew's bash is elsewhere. `env` gets you the intended one.
- Never `#!/bin/sh` unless the script is genuinely POSIX — on Debian, `sh` is `dash`, which has no
  `[[ ]]`, no arrays, and different `echo` behaviour.

The lab's bad script uses `#!/bin/sh` while relying on bash-only edits elsewhere; the linter says
so, because this mismatch is a class of bug that only appears on *other* machines.

---

# 4. `set -e`: AND WHAT IT REALLY DOES

`set -e` aborts the script when a command fails. Measured:

```text
  set -e on, a failing command               1  reached the end? False
  set -e off, same script                    0  reached the end? True
```

The same failing `false`, two different outcomes — the only difference is one line.

What `set -e` does **not** catch, and this is the part that bites:

| Situation | `set -e` catches it? |
|---|---|
| `false` as a simple command | yes |
| `false \| true` (failure inside a pipeline) | **no** — see §6 |
| `if false; then` | no, by design |
| `false \|\| cleanup` | no, by design |
| a failure inside `$( )` | depends on the shell and context |
| a function called in an `if` condition | no |

So `set -e` is a good default and a bad guarantee. The guarantee comes from combining it with
`pipefail` and from writing the checks you actually mean.

---

# 5. `set -u`: THE CHEAPEST BUG CATCHER

```text
  set -u on, an unset variable               1  reached the end? False
```

An unset variable in bash expands to an empty string, which is how `rm -rf "$BUILD_DIR/"` becomes
`rm -rf /` on a bad day. `set -u` turns that into an immediate, named failure:

```text
  deploy.sh: line 6: MISSING: unbound variable
```

Two refinements worth knowing:

- `${VAR:-default}` — a *default*, safe under `set -u`;
- `${VAR:?message}` — *required*, exits with your message. That is the idiom for secrets (§12).

---

# 6. `set -o pipefail`: THE ONE PEOPLE FORGET

```text
  set -eo pipefail, failure mid-pipeline     1  reached the end? False
  set -e alone, same pipeline                0  reached the end? True
```

This pair is the most useful measurement of the day. `false | true` exits **0** under `set -e`,
because bash reports the exit status of the *last* command in the pipeline. The first command's
failure is invisible — which is exactly the shape of `mysqldump | gzip > backup.gz` producing a
truncated, unreadable backup while the script reports success.

`set -o pipefail` makes the pipeline's status the rightmost non-zero one. There is no reason not
to use it.

---

# 7. `IFS`: THE SILENT SPLITTER

```bash
IFS=$'\n\t'
```

The default `IFS` includes a space, so this loop silently breaks on file names with spaces:

```bash
for file in $(ls); do rm "$file"; done
```

`IFS=$'\n\t'` removes the space from the split set. But the deeper fix is to stop splitting
command output at all:

```bash
find . -name '*.log' -print0 | while IFS= read -r -d '' file; do rm -- "$file"; done
```

`-print0` and `-d ''` pass names as NUL-separated data, which is the only separator that cannot
appear in a file name. The lab sets `IFS` because it is the right default; the loop rule is what
actually keeps spaces safe.

---

# 8. QUOTING: THE ONLY RULE THAT MATTERS

```bash
[[ -f "$APP_DIR/app.py" ]]     # quoted
[ -f $APP_DIR/app.py ]         # word-split, then glob-expanded
```

Unquoted expansion is split on `IFS` and then treated as a glob. So a directory named
`my app*` can make an unquoted test match files you never meant, or fail when you expected
success.

The practical rule: **quote every expansion, always**, and use `[[ ]]` (bash) rather than `[ ]` —
`[[ ]]` does not word-split inside, does not glob, and supports `&&`/`||` natively.

The one exception worth knowing: never quote the right-hand side of a `case` pattern, and never
quote `$@` as a single string when you mean the arguments (`"$@"`, not `"$*"`).

---

# 9. EXIT CODES AS A CONTRACT

The lab's deploy script defines five:

| Code | Meaning | Who uses it |
|---|---|---|
| 0 | success | everyone |
| 1 | unexpected failure, or a required secret missing | operator reads stderr |
| 2 | bad usage | the caller can show help |
| 3 | missing dependency | provisioning fixes it |
| 4 | bad configuration or missing file | deploy config is wrong |

Measured, not promised:

```text
  no argument        exit=2 (want 2)  PASS
  API_TOKEN unset    exit=1 (want 1)  PASS
  a dependency missing exit=3 (want 3)  PASS
  an absent app.py   exit=4 (want 4)  PASS
  happy path         exit=0 (want 0)  PASS
```

Why bother, when "non-zero" already means failure? Because **a caller can branch**: a wrapper can
retry on 3 after installing the dependency, refuse to retry on 2, and page a human on 4. Exit code
1 for everything forces every caller to parse prose.

Convention notes: 126 (not executable) and 127 (not found) come from the shell; 128+N means
killed by signal N (137 is SIGKILL — that is the number you will see when Kubernetes kills your
container).

---

# 10. `die`, `usage`, AND NAMED FAILURES

```bash
usage() { echo "usage: deploy.sh <host>" >&2; exit 2; }
die()   { echo "error: $1" >&2; exit "${2:-1}"; }

[[ -n "$TARGET" ]] || usage
command -v "$DEPENDENCY" >/dev/null 2>&1 || die "$DEPENDENCY is missing" 3
```

Two lines that replace a hundred `if` blocks. Three properties make this pattern work:

1. **Errors go to stderr**, so `stdout` stays machine-readable.
2. **The message names the thing** — `"$DEPENDENCY is missing"`, not "failed".
3. **The code is a parameter**, so the caller's contract is visible at the call site.

Note the testability detail in the lab: the dependency is `"${DEPENDENCY:-tar}"` rather than a
hard-coded `tar`. That is not decoration — a hard-coded dependency **cannot be tested for
absence**, which is why the lab's first attempt to demonstrate exit 3 failed and had to be
redesigned. Making the knife swappable is how you test the cut.

---

# 11. ENVIRONMENT VARIABLES AND SECRETS

```bash
TOKEN=hardcoded-secret      # in the file, in git, forever
TOKEN="${API_TOKEN:?}"      # in the environment, required, never printed
```

A secret in a script is a secret in:

- the git history (and every clone, fork and backup);
- the CI logs of any `set -x` run;
- the process list, if passed as an argument;
- the shell history, if exported interactively.

The lab checks two things: the value is never echoed (`"abc123" not in happy.stdout`) and only its
length is reported:

```text
  token accepted: 6 characters
```

Length is safe to print; the value is not. And required-ness is enforced at startup, so a missing
secret fails in the first millisecond rather than halfway through a deploy.

---

# 12. LETTING A VARIABLE BE MISSING: `${VAR:?}`

```bash
readonly TOKEN="${API_TOKEN:?API_TOKEN is required}"
```

Three forms, three meanings:

| Form | Unset variable becomes | `set -u` safe |
|---|---|---|
| `$VAR` | empty string | no |
| `${VAR:-default}` | `default` | yes |
| `${VAR:?message}` | exit 1 with `message` | yes |

`${VAR:?}` is the right default for anything the script cannot invent: a token, a host, a path to
a key. It converts "we will fail somewhere confusing later" into "we failed here, with a name".

---

# 13. CONFIG RESOLUTION ORDER

Decide once, write it down, and never let a script guess:

```text
1. explicit argument        deploy.sh host-1
2. environment variable     APP_DIR=/srv/app
3. config file              /etc/study-tracker/deploy.conf
4. a built-in default       APP_DIR=.  (only for things that have a safe default)
```

The lab's script implements 1, 2 and 4 (`"${APP_DIR:-app}"`). The rule that matters: **a default
must be safe** — a wrong default for a directory is survivable, a wrong default for a
production host is an incident.

And never read a secret from a config file that lives in the repository. Environment or a secret
store, nothing else.

---

# 14. `trap`: CLEANUP THAT RUNS

```bash
trap 'rmdir "$lockdir"' EXIT
```

`trap ... EXIT` runs when the script ends — normally, by `exit N`, by `set -e`, or by a catchable
signal (not SIGKILL, Day 21). Three uses:

- release a lock (§15);
- remove a temp directory;
- print a summary line for the log.

Two rules: the trap string is evaluated **at trap time**, so quote it (`'...'`, not `"..."`) to
avoid expanding variables too early; and keep it idempotent, because it may run after a partial
failure.

---

# 15. ATOMIC LOCKS WITHOUT `flock`

Today's portable overlap guard:

```bash
lockdir="${LOCK_DIR:-.sync.lock}"
if ! mkdir "$lockdir" 2>/dev/null; then
  echo "already running; exiting" >&2
  exit 75
fi
trap 'rmdir "$lockdir"' EXIT
```

Measured:

```text
  first run (slow): finished, said 'work done'
  second run while locked: exit 75 (75 = EX_TEMPFAIL, try later)
  after the first exits, a third run: exit 0
```

Why `mkdir` and not a file test? Because `mkdir` is **atomic across processes**: exactly one
caller can create a directory, the rest get `EEXIST`. `[[ -f "$lock" ]] && exit` has a race
between the test and the create — the classic TOCTOU bug, and it will fire precisely when two
runs start within the same millisecond, which is exactly when you deploy twice.

`75` is `EX_TEMPFAIL` from `sysexits.h`: "temporary failure, try again later" — a code a retry
wrapper can honour.

---

# 16. CRON: FIVE FIELDS AND A WORLD OF PAIN

```text
* * * * * command
│ │ │ │ └── day of week (0-7, 0 and 7 are Sunday)
│ │ │ └──── month (1-12)
│ │ └────── day of month (1-31)
│ └──────── hour (0-23)
└────────── minute (0-59)
```

The lab lints a crontab against five rules:

| Rule | Why |
|---|---|
| `PATH=` is set | cron's `PATH` is usually just `/usr/bin:/bin` |
| `MAILTO=` is set | otherwise output goes to a mailbox nobody reads |
| command is absolute | cron does not run in your working directory |
| a lock is used | a slow run must not stack |
| output is redirected with `2>&1` | silence is not success |

```text
  PATH is not set; cron's default PATH will not find your tools
  MAILTO is not set; failures will be mailed to the local user and lost
  line 1: command is not an absolute path
  line 1: no overlap guard; a slow run will pile up
  line 1: no overlap guard...
  line 1: stderr is not redirected
```

---

# 17. WHY CRON FAILS SILENTLY

Cron runs your job with:

- a minimal environment (no `.bashrc`, no `PATH` from your shell, no aliases);
- a different working directory (`$HOME`);
- a mail spool instead of your terminal;
- no `tty`, so anything interactive hangs forever.

So `script.sh: command not found` goes into a mail file nobody has opened since 2019, and the job
has "succeeded" for eight months. That is why every serious setup routes cron output into a log
and alerts on the log, not on cron itself.

The modern alternative is worth naming: systemd timers (journald, dependency handling, random
delay) or your platform's scheduler. Cron is still everywhere, so knowing its four traps remains
essential.

---

# 18. OVERLAPPING RUNS

If a job takes 20 minutes and runs every 15, you do not have a schedule; you have a queue.

The failure modes:

- two processes writing the same file, interleaved;
- the second run reading a half-written state;
- load climbing until the machine stops responding, with no single crash to point at.

Three fixes, in increasing order of correctness:

1. **a lock** (today's `mkdir`), exit 75 and let the next run do it;
2. **a longer interval** than the worst-case runtime, with monitoring on duration;
3. **a queue** — one worker, many requests, which is the only answer that does not drop work.

---

# 19. LOGGING FROM CRON

```text
*/15 * * * * /usr/bin/flock -n /tmp/sync.lock /srv/app/sync.sh >> /var/log/sync.log 2>&1
```

The pieces:

- `>>` appends, so the previous run survives;
- `2>&1` captures errors, because stderr is where the interesting half lives;
- `flock -n` fails immediately instead of queueing (the `-n` matters);
- an absolute path for the script, because cron's `PATH` is not yours.

And one more: **log something on success too.** A log with only failures cannot tell you when the
job last worked — which is the first question in every incident.

---

# 20. SSH: KEYS, NOT PASSWORDS

Never:

```bash
sshpass -p 'hunter2' ssh -o StrictHostKeyChecking=no deploy@host 'systemctl restart app'
```

Four separate problems in one line, and the lab names all four:

```text
  password authentication; use a key
  BatchMode is not set; a prompt will hang an unattended job
  host key checking is disabled; pin or accept-new instead
  no explicit identity file; the job depends on an interactive agent
```

Instead:

```bash
ssh -i ~/.ssh/deploy_ed25519 -o BatchMode=yes \
    -o StrictHostKeyChecking=accept-new deploy@host 'systemctl restart app'
```

- a dedicated key, `600`, with no passphrase only if the environment is itself protected (or a
  passphrase plus an agent);
- `BatchMode=yes`, so a prompt fails instead of hanging a pipeline for an hour;
- `accept-new`, which pins on first use and then *refuses* a changed key.

---

# 21. `BatchMode` AND HOST KEY POLICY

`BatchMode=yes` disables all interactivity: password prompts, passphrase prompts, host-key
confirmation. An unattended job that can prompt **will** eventually prompt, and the CI job will
sit until its timeout.

It also converts a silent hang into a fast, readable failure:

```text
Host key verification failed.
```

which is a message you can act on, unlike a job that has been "running" for 40 minutes.

---

# 22. `known_hosts` AND THE TOFU PROBLEM

| Policy | Behaviour | Use |
|---|---|---|
| `StrictHostKeyChecking=no` | accepts any key, silently | never in automation |
| `accept-new` | pins on first contact, refuses changes | CI provisioning |
| `yes` | refuses unknown hosts | production, with pinned keys |
| `ask` | prompts | interactive only |

`no` defeats the entire point of host keys: a machine-in-the-middle can present its own key and
you will never know. `accept-new` is the pragmatic middle: the first run trusts, every later run
verifies — so a changed key is an incident, not a Tuesday.

For production, pin the keys out of band (a known-hosts file committed to the repo, or `ssh-keyscan`
checked against a documented fingerprint).

---

# 23. THE DEPLOY LOOP, END TO END

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

readonly TARGET="${1:?usage: deploy.sh <host>}"
readonly TOKEN="${DEPLOY_TOKEN:?DEPLOY_TOKEN is required}"

lockdir="/tmp/deploy-${TARGET}.lock"
mkdir "$lockdir" 2>/dev/null || { echo "deploy already running" >&2; exit 75; }
trap 'rmdir "$lockdir"' EXIT

ssh -i ~/.ssh/deploy_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=accept-new \
    "$TARGET" 'systemctl restart study-tracker'
echo "deployed to $TARGET"
```

Every rule from today in fourteen lines: strict mode, `IFS`, required secrets, an atomic lock, a
trap, a non-interactive ssh, an explicit exit. This is the shape of every deploy script worth
keeping.

---

# 24. SHELL OR PYTHON, REVISITED

| Job | Shell | Python |
|---|---|---|
| orchestrate three commands | yes | overkill |
| parse JSON from an API | fragile (`jq` or pain) | yes |
| retry with backoff | awkward | trivial |
| anything with three or more conditions | fragile | yes |
| run identically on Linux and Windows | no | mostly |

Day 21's rule still holds: **shell to start things, Python to decide things.** Today added the
corollary: if a shell script needs a data structure, it is a Python program wearing a shebang.

---

# 25. PORTABILITY NOTES

| Concept | Linux / macOS | Windows |
|---|---|---|
| `bash` | native | Git Bash / WSL |
| `chmod 600` on a key | meaningful | mostly ignored by OpenSSH for Windows |
| `cron` | native | Task Scheduler |
| `mkdir` as a lock | atomic | atomic too, but `rmdir` cleanup can lag |
| `flock` | native | absent |
| signals | full | limited (Day 21) |

The lab does not pretend: it discovers a real bash (Git Bash here), prints its version, and says
`BASH: not found` with instructions if there is none. Testing shell behaviour without a shell
would be Day 19's mistake again — the quickstart that was never run.

---

# 26. THE LAB YOU RAN

`lesson_22.py` finds a working bash, writes a real deploy script, runs it under five conditions,
measures five strict-mode differences, lints a crontab and an ssh command, and demonstrates a
non-overlapping job with a `mkdir` lock.

```text
BASH: C:\Program Files\Git\bin\bash.exe
bash is 5.2.26(1)-release

STRICT MODE, MEASURED

  script                                  exit  reached the end?
  set -e on, a failing command               1  False
  set -e off, same script                    0  True
  set -u on, an unset variable               1  False
  set -eo pipefail, failure mid-pipeline     1  False
  set -e alone, same pipeline                0  True

EXIT CODES, OBSERVED

  no argument        exit=2 (want 2)  PASS
  API_TOKEN unset    exit=1 (want 1)  PASS
  a dependency missing exit=3 (want 3)  PASS
  an absent app.py   exit=4 (want 4)  PASS
  happy path         exit=0 (want 0)  PASS

CRON / SSH / SCRIPT LINT → all findings named, fixed versions clean

21/21 shell checks passed
```

**Three defects found while writing it, all instructive:**

1. **The pipefail case was designed wrong.** I asserted that `set -o pipefail` alone would abort
   on `false | true`. It does not — `pipefail` only changes the *reported status*; `set -e` is
   what acts on it. The honest measurement is the pair in the table: `set -eo pipefail` exits 1,
   `set -e` alone exits 0. The lesson got better because the first version was wrong.
2. **A hard-coded dependency cannot be tested for absence.** Setting `PATH=""` did not make
   `command -v tar` fail (Git Bash falls back to a built-in path), so exit 3 was unreachable.
   Fixed by making it `"${DEPENDENCY:-tar}"` — injectable dependency, testable absence. That is
   Day 15's seam argument, applied to a shell script.
3. **A lint heuristic matched the wrong thing.** The "literal secret" rule tested
   `script.split("=", 1)` — the *first* `=` in the file, which was `IFS=$'\n\t'` — so the real
   script was flagged and the bad one was not. Fixed by iterating matching assignment lines
   instead of scanning the whole file. A checker that looks at the wrong region is worse than no
   checker: it produces confident noise.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| no `set -euo pipefail` | failures continue as if fine | three lines at the top |
| `set -e` without `pipefail` | truncated backups that "succeeded" | `set -euo pipefail` |
| unquoted variables | word-splitting and globbing surprises | `"$VAR"` everywhere |
| secrets in the script | leaked into git and CI logs | `"${VAR:?}"` from the environment |
| `[ -f "$lock" ] && exit` | TOCTOU race under concurrent runs | `mkdir` or `flock` |
| hard-coded dependency names | the absence path is untestable | `"${DEP:?}"` / `"${DEP:-x}"` |
| `cd` without `|| exit` | the rest of the script runs in the wrong place | `cd x || die "no x" 2` |
| cron without `PATH` | "command not found" into `/dev/null` | set `PATH` explicitly |
| cron with `>` | every run erases the last evidence | `>>` plus rotation |
| `sshpass -p ...` | password in the process list and history | key + `BatchMode=yes` |
| `StrictHostKeyChecking=no` | man-in-the-middle accepted silently | `accept-new`, or pinned keys |
| exit 1 for everything | callers must parse prose | an exit-code contract |

---

# 28. CHEAT SHEET

```bash
#!/usr/bin/env bash
set -euo pipefail
IFS=$'\n\t'

readonly TOKEN="${API_TOKEN:?API_TOKEN is required}"
readonly APP_DIR="${APP_DIR:-app}"

usage() { echo "usage: $0 <host>" >&2; exit 2; }
die()   { echo "error: $1" >&2; exit "${2:-1}"; }

lockdir="${TMPDIR:-/tmp}/job.lock"
mkdir "$lockdir" 2>/dev/null || exit 75
trap 'rmdir "$lockdir"' EXIT

command -v "$DEPENDENCY" >/dev/null || die "$DEPENDENCY is missing" 3
```

```bash
# cron that survives
PATH=/usr/local/bin:/usr/bin:/bin
MAILTO=ops@example.com
*/15 * * * * /usr/bin/flock -n /tmp/job.lock /srv/app/job.sh >> /var/log/job.log 2>&1
```

```bash
# unattended ssh
ssh -i ~/.ssh/deploy_ed25519 -o BatchMode=yes -o StrictHostKeyChecking=accept-new host 'cmd'
```

```text
0 ok · 1 unexpected · 2 usage · 3 dependency · 4 config · 75 busy
`set -e` acts; `pipefail` reports — you need both
a lock must be atomic; a test-then-create is a race
cron has no PATH, no cwd, and no reader for its mail
keys not passwords; BatchMode so a prompt becomes a failure
```

---

# 29. EXERCISES

1. **Prove each flag.** Write three five-line scripts that differ only by `set -e`, `set -u` and
   `set -o pipefail`, and record the exit code of each.
2. **Add an exit-code contract** to one of your scripts: 2 for usage, 3 for a missing dependency,
   4 for bad config. Test all four paths.
3. **Inject a dependency.** Replace a hard-coded command name with `"${TOOL:-name}"` and write the
   test that proves the missing-tool branch works.
4. **Replace a lock test.** Find any `if [ -f lockfile ]` in your projects and convert it to
   `mkdir` or `flock`. Write down what the old version would do under two simultaneous runs.
5. **Lint your crontab.** Apply today's five rules and fix what fails, including `MAILTO`.
6. **Go non-interactive.** Take one `ssh` command from a runbook and make it `BatchMode`,
   `accept-new`, and key-based. Confirm it fails fast instead of prompting.

---

# 30. ASSESSMENT

1. What does `set -e` not catch, and which flag closes the most important of those gaps?
2. Why is `${VAR:?message}` better than `set -u` alone for a token?
3. What race does `[ -f "$lock" ] && exit` have, and why does `mkdir` not?
4. Why do all four of `BatchMode`, an explicit `-i`, `accept-new` and "no sshpass" matter?
5. Which three environment facts about cron cause most silent failures?
6. What does exit code 75 mean, and why is it better than 1 for a busy lock?
7. Why is quoting more important than any other shell habit?
8. Why can a hard-coded dependency name never be tested for absence?
9. What does `>> file 2>&1` capture that `> file` does not?
10. When should this script have been Python instead?

---

# 31. WHAT COMES NEXT

Day 23 — **Reproducible environments: venv, uv, Docker.**
Scripts now run correctly on *this* machine. Tomorrow removes "this machine" from the equation: a
locked dependency set, a pinned Python, and a multi-stage Dockerfile that a colleague can build
in one command.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
#!/usr/bin/env bash, then set -euo pipefail — both, always
`set -e` acts; `pipefail` reports; neither works alone
quote every expansion; use [[ ]] over [ ]
secrets come from the environment via "${VAR:?}", never from the file
an exit code is a message: 0/1/2/3/4/75 have different callers
a lock must be atomic — mkdir, not a file test
trap EXIT for cleanup; SIGKILL is not covered
cron has no PATH, no cwd, and no reader for its mail
keys not passwords; BatchMode so a prompt becomes a failure
make dependencies injectable so their absence is testable
```

## The Two Questions Before Shipping a Script

1. If it fails on line 3, what does the operator see, and how does the caller know *why*?
2. Can two copies run at once, and what happens if they do?

## Checklist

- [ ] Shebang uses `env bash`, and the script needs nothing but bash.
- [ ] `set -euo pipefail` and `IFS` are set at the top.
- [ ] Every expansion is quoted.
- [ ] No secret literal anywhere in the file.
- [ ] Exit codes are distinct and documented.
- [ ] Dependencies are injectable and their absence is tested.
- [ ] A lock is atomic, with a trap to release it.
- [ ] Cron entries set `PATH`, `MAILTO`, use absolute paths, and log with `2>&1`.
- [ ] `ssh` uses a key, `BatchMode=yes`, and `accept-new` or pinned keys.
- [ ] The script was run under both the happy path and at least two failure paths.
- [ ] `python lesson_22.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# A SCRIPT THAT CANNOT FAIL LOUDLY FAILS SILENTLY.

### Day 22 — Linux II

*`set -e` acts. `pipefail` reports.
Neither one is enough without the other.*

</div>
