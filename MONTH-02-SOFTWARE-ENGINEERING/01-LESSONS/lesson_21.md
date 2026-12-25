<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 21 — LINUX I

### FILES · PERMISSIONS · PIPES · PROCESSES · SIGNALS

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/WEEK-04_DOCS_TOOLING-F59E0B?style=for-the-badge" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_21-16A34A?style=for-the-badge" />

<br>

**18 CHECKS · 2 REAL PIPES · 2 REAL CHILD PROCESSES · 1 REFUSED WRITE**

*Every command in yesterday's README lands on this layer.
Today you learn what it actually promises.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. Why This Layer
3. The Tree, Paths and Inodes
4. The Nine Permission Bits
5. Reading Modes the Way `ls -l` Does
6. Octal Notation
7. `umask`: What New Files Do Not Get
8. Directories Need `x`
9. setuid, setgid, Sticky
10. Why `777` Is Always Wrong
11. Secrets Want `600`
12. Reading Metadata From Python
13. Ownership and Groups
14. Hard Links and Symlinks
15. Pipes: One Process's stdout
16. Redirection and Exit Codes
17. The Process Tree
18. Signals: TERM, INT, KILL
19. What SIGKILL Cannot Do
20. Graceful Shutdown Is a Protocol
21. The Measurement: Kill Versus Protocol
22. Zombies and Orphans
23. Diagnostics: `ps`, `lsof`, `df`, `du`
24. Shell or Python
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

- Read any permission string and convert between `ls -l` and octal, including the special bits.
- Predict what a new file's mode will be, given a requested mode and a `umask`.
- Explain why a directory without `x` cannot be entered, even with `r`.
- Join two processes with a real pipe, and separate stdout from stderr.
- Read and produce exit codes, and explain what they promise to a `&&` chain.
- Choose between SIGTERM, SIGINT and SIGKILL, and explain why graceful shutdown needs a
  protocol rather than a signal.

---

# 2. WHY THIS LAYER

Month 1 wrote Python. Month 2 Week 1–3 built the discipline around it. None of it touches the
layer everything runs on:

- a script that works locally and fails in CI because a file is not executable;
- a deployment that cannot read its own config because the mode was `600` and the user changed;
- a service that ignores SIGTERM and gets SIGKILLed, losing a write;
- a pipeline that hides an error because `2>` was forgotten.

None of these are Python bugs. All of them are the operating system doing exactly what it was
told. Today makes that layer legible.

---

# 3. THE TREE, PATHS AND INODES

A filesystem is a tree of **names**, and the names point at **inodes** — the objects that hold
the bytes and the metadata.

Three consequences worth internalising:

1. **A path is not a file.** `/srv/app/config.yml` is a sequence of directory lookups. Any
   component can be swapped, replaced, or made a symlink between two runs.
2. **The same inode can have several names** (hard links), and a file's bytes survive until the
   last name is removed and no process holds it open.
3. **Metadata is per inode**, which is why `chmod` affects every hard link to the same file.

This is also why "delete" is a lie: `rm` removes a name. The bytes go when the link count reaches
zero and nothing has the file open.

---

# 4. THE NINE PERMISSION BITS

Three groups of three:

```text
-rwxr-xr--  1 user group  size date name
 │└┬┘└┬┘└┬┘
 │ │  │  └── other:  r--  (read only)
 │ │  └───── group:  r-x  (read, execute)
 │ └──────── owner:  rwx  (read, write, execute)
 └────────── type:   - regular file (d directory, l symlink)
```

Read means "may read the bytes", write means "may modify", execute means "may run as a program"
for a file — and "may traverse into" for a directory (see §8).

The lab renders these strings itself:

```text
  0o644  -rw-r--r--  a normal file
  0o600  -rw-------  a secret
  0o755  -rwxr-xr-x  an executable
```

---

# 5. READING MODES THE WAY `ls -l` DOES

```python
def describe_mode(mode: int) -> str:
    kind = "d" if stat.S_ISDIR(mode) else "-"
    bits = ""
    for shift in (6, 3, 0):
        chunk = (mode >> shift) & 0o7
        bits += "r" if chunk & 0o4 else "-"
        bits += "w" if chunk & 0o2 else "-"
        bits += "x" if chunk & 0o1 else "-"
    ...
```

Shift by 6, 3 and 0 to get owner, group and other; mask `0o4`, `0o2`, `0o1` for read, write,
execute. Nine characters, one meaning each.

Being able to generate the string from the integer is the skill that makes permission problems
readable: `is 0o640 enough?` becomes a visual question (`-rw-r-----`), not an arithmetic one.

---

# 6. OCTAL NOTATION

| Digits | Means | Notes |
|---|---|---|
| `644` | `-rw-r--r--` | the normal file |
| `600` | `-rw-------` | a secret |
| `755` | `-rwxr-xr-x` | an executable, or a directory |
| `700` | `-rwx------` | a private directory |
| `640` | `-rw-r-----` | group-readable config |
| `444` | `-r--r--r--` | read-only |

Octal works because three bits fit one digit: `4=r`, `2=w`, `1=x`, so `7=rwx`, `5=r-x`, `0=---`.

An extra digit on the front carries the special bits: `0o4755` (setuid), `0o2755` (setgid),
`0o1777` (sticky).

---

# 7. `umask`: WHAT NEW FILES DO NOT GET

A process has a `umask` — a set of bits that are **removed** from every newly created file:

```python
def apply_umask(requested: int, umask: int) -> int:
    return requested & ~umask & 0o777
```

```text
  umask 022, requested 666 → 0o644 (-rw-r--r--)
  umask 077, requested 666 → 0o600 (-rw-------)
```

Two habits from this one function:

- **`0o666` is the right request for a data file**; the umask decides the rest. Asking for `0o777`
  and relying on the umask is how a file becomes executable by accident.
- **`umask 077` is the correct default for a service that handles secrets**, because it makes
  every file the process creates private without each call site remembering.

---

# 8. DIRECTORIES NEED `x`

The most common misunderstanding in the whole model:

| Directory mode | You can |
|---|---|
| `r--` | list the names |
| `--x` | traverse into it if you know the name |
| `r-x` | list and traverse |
| `rwx` | list, traverse, create, delete |

So `-r--------` on a directory is nearly useless: you can read the list of names but cannot open
any of them. `--x` is the interesting case — it lets a web server reach
`/var/www/secret/index.html` without letting anyone enumerate what else is in there.

Deleting a file also depends on the **directory's** write bit, not the file's. That is why
`0o444` does not protect a file from `rm` on POSIX — and why the lab's read-only check is about
*opening for write*, which is the guarantee `chmod 0444` actually gives.

---

# 9. setuid, setgid, STICKY

Three bits that do much more than they look:

| Bit | Octal | On a file | On a directory |
|---|---|---|---|
| setuid | `4000` | runs with the owner's user id | ignored on Linux |
| setgid | `2000` | runs with the group's id | new files inherit the directory's group |
| sticky | `1000` | obsolete | only the owner may delete their files |

```text
  0o4755  -rwsr-xr-x  setuid? True
  0o1777  -rwxrwxrwt  sticky? True
```

The rendering detail matters: setuid shows as `s` **when execute is also set**, and `S` when it
is not — a capital `S` is almost always a bug, because a setuid binary nobody can execute is
pointless. `/tmp` is `1777` for a reason: everybody can write, but nobody can delete your file.

setuid is also the classic privilege-escalation vector. Any script you write that needs it is a
design smell; a long-running service should drop privileges instead.

---

# 10. WHY `777` IS ALWAYS WRONG

`chmod -R 777` is the sound of a problem being deferred:

- it grants write access to every user on the machine, permanently;
- it is applied recursively, so configs, keys and code all become writable;
- it usually "fixes" a problem whose real cause was ownership or the working directory;
- it is invisible afterwards — nothing fails, so nobody revisits it.

The lab flags the bit rather than the intent:

```python
def is_world_writable(mode: int) -> bool:
    return bool(mode & 0o002)
```

A world-writable file inside a world-writable directory is how a local user becomes your
application. The correct fixes, in order: fix ownership (`chown`), fix the umask, and grant the
narrowest group permission that solves the actual problem.

---

# 11. SECRETS WANT `600`

A configuration file holding a token should be `600`, owned by the user that runs the service.
Anything wider is a leak with a delay:

- `644` exposes the token to every local user;
- `640` exposes it to the whole group, which is often every developer;
- a file created with the default umask is `644` unless you say otherwise.

In Python, be explicit:

```python
handle = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
```

`open()` uses `0o666` minus the umask, which is why a "secret" written by a script is readable by
everyone on a machine with `umask 022`. The generous-looking default is the bug.

---

# 12. READING METADATA FROM PYTHON

```python
import os
import stat

info = os.stat(path)
stat.S_IMODE(info.st_mode)      # the permission bits: 0o644
stat.S_ISDIR(info.st_mode)      # directory?
info.st_size                    # bytes
info.st_mtime                   # modification time
info.st_uid, info.st_gid        # owner and group
```

The lab uses exactly this to prove the write refusal was real:

```text
  chmod 0444 then write → PermissionError: True
  stat reports  0o444  -r--r--r--   (windows keeps only the read-only bit)
```

Note the honest platform note. Windows keeps a read-only attribute and maps `0o444` onto it;
`0o600` and `0o644` are indistinguishable there. That is not a detail to hide — a permission test
that silently "passes" on Windows is worse than one that says what it cannot verify.

---

# 13. OWNERSHIP AND GROUPS

Permissions are checked against three identities: the file's owner, the file's group, and
everyone else. Whichever matches you first is the only rule that applies — the groups are not
combined.

Practical consequences:

- a file owned by `root` with mode `644` is readable but not writable by the service user;
- adding a user to a group does not affect processes already running (they keep their old group
  list) — restart the service;
- `chown` requires privilege; `chmod` on your own files does not.

In containers this is the single most common "works locally, fails in Docker" cause: the image
runs as a different uid than the volume's files were created with.

---

# 14. HARD LINKS AND SYMLINKS

| | Hard link | Symlink |
|---|---|---|
| Points at | an inode | a path |
| Survives deleting the original name | yes | no (dangling) |
| Can cross filesystems | no | yes |
| Can point at a directory | no (normally) | yes |
| Permission of the link itself | same inode | usually ignored |

For deployment, symlinks are the mechanism behind atomic releases: `current → releases/2026-12-25`
and a rename of the symlink is the switch. That rename is atomic, which is why the pattern exists.

A dangling symlink is a normal state, not corruption — and a program that `stat`s it gets
`ENOENT`, while `lstat` sees the link.

---

# 15. PIPES: ONE PROCESS'S stdout

A pipe is a kernel buffer with two ends. `stdout` of one process is wired to `stdin` of the next:

```python
producer = subprocess.Popen([sys.executable, "-c", PRODUCER], stdout=subprocess.PIPE, text=True)
consumer = subprocess.Popen(
    [sys.executable, "-c", CONSUMER], stdin=producer.stdout, stdout=subprocess.PIPE, text=True
)
producer.stdout.close()
output = consumer.communicate()[0]
```

```text
  b 3
  a 1
  c 1
```

Three things this teaches that a shell one-liner hides:

1. **The operating system does the connecting**, not Python. Two unrelated programs agree only on
   a byte stream.
2. **`producer.stdout.close()` in the parent is mandatory.** Without it the parent holds a write
   end open, the consumer never sees EOF, and `communicate()` hangs forever.
3. **No shell is involved**, so no quoting bugs, no `;` injection, no locale surprises.

The classic failure mode is the reverse: a producer that writes more than the pipe buffer (64 KiB
on Linux) blocks until the consumer reads. Which is fine — until the consumer dies, and the
producer gets SIGPIPE.

---

# 16. REDIRECTION AND EXIT CODES

```text
  '>' leaves 'second\n'
  '>>' leaves 'second\nthird\n'
  stderr separated: stdout='out' stderr='err'
```

- `>` **truncates**, it does not "overwrite at the end". A log written with `>` loses everything
  on restart.
- `>>` appends, which is what you want for logs and what you must clean up eventually.
- `2>` separates errors, so a pipeline's data stays parseable. `2>&1` merges them — useful in
  logs, fatal in a pipeline that parses JSON.
- `&>` (bash) merges both; POSIX-correct form is `>file 2>&1`.

And the exit code, which every `&&` chain depends on:

```text
  sys.exit(3) surfaces as returncode 3
```

The convention: **0 means success, anything else means failure** — and the specific non-zero code
is a message. Day 22 builds on this: a script that exits 1 for "bad usage" and 2 for "the work
failed" can be handled differently by whatever calls it.

---

# 17. THE PROCESS TREE

Every process except the first has a parent, and inherits its environment, working directory,
open file descriptors, signal dispositions and umask.

That inheritance explains a whole class of bugs:

- a `SIGTERM` handler installed in the shell does not protect the child;
- a child that inherits an open listening socket keeps the port bound after the parent exits;
- `cd` in a subshell does not affect the parent;
- `umask` set in a startup script leaks into every file the service ever creates.

A service manager (systemd, Docker, Kubernetes) exists mostly to make this tree explicit: one
supervisor, declared environment, signals forwarded, restart policy.

---

# 18. SIGNALS: TERM, INT, KILL

| Signal | Number | Catchable | Meaning | Typical sender |
|---|---|---|---|---|
| SIGTERM | 15 | yes | "please stop" | `kill`, systemd, Docker |
| SIGINT | 2 | yes | "interrupt" | Ctrl-C |
| SIGHUP | 1 | yes | "reload" (convention) | terminal closing, `nginx -s reload` |
| SIGKILL | 9 | **no** | "stop now" | `kill -9`, the OOM killer |
| SIGPIPE | 13 | yes | "reader is gone" | writing to a closed pipe |

Rules worth memorising:

1. **SIGTERM is a request, not a command.** A process may ignore it forever; that is legal.
2. **SIGINT is the same deal** with a different convention (interactive).
3. **SIGKILL cannot be caught, blocked or ignored.** No handlers, no cleanup, no flush.
4. **Signals are not messages.** They carry no payload; anything more detailed is a protocol.

---

# 19. WHAT SIGKILL CANNOT DO

This is the reason graceful shutdown is a design topic and not a one-line handler:

```text
  hard kill: alive before=True, returncode=1
```

A killed process:

- does not run `finally`, `atexit`, or context managers;
- does not flush buffered writes — a partial line can survive in the file;
- leaves temp files, lock files and half-written rows;
- may leave a database mid-transaction (the database recovers; your application's invariants may
  not).

On this host `terminate()` maps to `TerminateProcess`, which is closer to SIGKILL than SIGTERM —
another honest portability note. The lesson stands either way: **a process that is killed has no
chance to say goodbye.**

---

# 20. GRACEFUL SHUTDOWN IS A PROTOCOL

If you need cleanup, you need something SIGKILL cannot take away:

| Mechanism | Survives SIGKILL | Notes |
|---|---|---|
| SIGTERM handler | no | good first step; must be fast and bounded |
| a "stop" message on stdin/socket | no | deterministic ordering, testable |
| a lock or lease with a timeout | yes | the only thing that survives a kill |
| write-ahead log / atomic rename | yes | the real answer for data |

The lab's cooperative worker uses the second row:

```python
for line in sys.stdin:
    if line.strip() == "stop":
        print("shutting down", flush=True)
        sys.exit(0)
```

```text
  cooperative stop: returncode=0, said 'shutting down' in 5 ms
```

Two properties make this a good pattern: the stop is **ordered** (after the work already in
flight), and it is **testable** without sending signals — which means it works identically on
Linux, macOS and Windows.

---

# 21. THE MEASUREMENT: KILL VERSUS PROTOCOL

| | Hard kill | Cooperative stop |
|---|---|---|
| Exit code | non-zero | 0 |
| Says goodbye | no | yes |
| Flushes buffers | no | yes |
| Removable by the OS | yes | no, but it does not need to be |
| Works on Windows | yes (as TerminateProcess) | yes |

The design lesson: **make the clean path the cheap path.** If stopping cooperatively is easier
than being killed, your service will stop cleanly. That is why every serious server drains,
stops accepting, finishes in-flight work, then exits 0.

---

# 22. ZOMBIES AND ORPHANS

Two states that confuse everyone:

- **Zombie**: a finished child whose exit status has not been read by its parent. It holds a slot
  in the process table, no memory. Fixed by `wait()` — which `subprocess` does for you, and which
  a long-running supervisor must do in a loop.
- **Orphan**: a child whose parent died. It is re-parented to init (or the container's PID 1),
  which reaps it. In containers, PID 1 must reap, or zombies accumulate — which is why `tini` and
  `docker run --init` exist.

The lab's `victim.wait(timeout=10)` and `worker.communicate(...)` are both reaping. A CI job that
leaks child processes leaks them for the same reason.

---

# 23. DIAGNOSTICS: `ps`, `lsof`, `df`, `du`

Five commands that answer most "why is the machine like this" questions:

| Command | Answers | First thing to look at |
|---|---|---|
| `ps aux` | what is running, as whom | CPU and RSS columns |
| `ps -ef --forest` | the process tree | the parent of the culprit |
| `lsof -p PID` | which files and sockets it holds | deleted-but-open files |
| `df -h` | is the disk full | 100% on `/` is a classic outage |
| `du -sh * \| sort -h` | what is using the space | usually logs or a database |

The pair that solves the most incidents: **`df -h` full but `du` finds nothing** means a deleted
file still held open by a process. `lsof +L1` finds it; restarting that process frees the space.

---

# 24. SHELL OR PYTHON

| Task | Shell | Python |
|---|---|---|
| One command, one pipeline | yes | overkill |
| Parsing structured output | fragile | yes |
| Error handling and retries | painful | yes |
| Anything with a loop and a condition | fragile | yes |
| Portable across Linux/macOS/Windows | often no | mostly yes |

The rule this course uses: **shell to start things, Python to decide things.** A 200-line bash
script with `awk` inside is a Python program that has not been written yet — and the lab's pipe
demo is exactly that migration, done in twenty lines.

---

# 25. PORTABILITY NOTES

The honest platform table for this lesson:

| Concept | Linux / macOS | Windows |
|---|---|---|
| mode bits | full POSIX | read-only attribute only |
| `chmod 600` vs `644` | different | indistinguishable |
| directories need `x` | yes | no such check |
| SIGTERM | catchable | no equivalent; `terminate()` is TerminateProcess |
| SIGINT | catchable | catchable (Ctrl-C / CTRL_BREAK) |
| pipes, exit codes, redirection | yes | yes |
| hard links | yes | yes, NTFS only |
| symlinks | yes | yes, often needs privilege |

The transferable skills are pipes, exit codes, process trees and shutdown ordering. The
permission model is POSIX knowledge that you must *not* assume you have verified on Windows — the
lab prints `windows keeps only the read-only bit` precisely so nobody mistakes a green check for
a proof.

---

# 26. THE LAB YOU RAN

`lesson_21.py` renders permission strings, applies a umask, proves a write refusal with a real
`chmod`, joins two child processes with a real OS pipe, measures a hard kill against a
cooperative stop, and reports the platform honestly. Standard library only.

```text
HOST: nt  (python 3.14.7)

PERMISSIONS
  0o644  -rw-r--r--  a normal file
  0o600  -rw-------  a secret
  0o755  -rwxr-xr-x  an executable
  0o4755  -rwsr-xr-x  setuid? True
  0o1777  -rwxrwxrwt  sticky? True

  umask 022, requested 666 → 0o644 (-rw-r--r--)
  umask 077, requested 666 → 0o600 (-rw-------)
  chmod 0444 then write → PermissionError: True
  stat reports  0o444  -r--r--r--   (windows keeps only the read-only bit)

PIPES
  b 3
  a 1
  c 1

  '>' leaves 'second\n'
  '>>' leaves 'second\nthird\n'
  stderr separated: stdout='out' stderr='err'

PROCESSES
  sys.exit(3) surfaces as returncode 3
  hard kill: alive before=True, returncode=1
  cooperative stop: returncode=0, said 'shutting down' in 5 ms

18/18 system checks passed
A hard kill has no cleanup. Only a protocol gets you a goodbye.
```

**The defect the checks caught.** My first `describe_mode` put the special bits at string indices
`8, 5, 2` instead of `2, 5, 8`, so `0o4755` rendered as `-rwxr-xr-s` and `0o1777` as
`-rwtrwxrwx` — the `s` in the wrong column and the `t` where `r` belongs. Two checks failed and
the run exited 1, which is the whole point of asserting on the rendered string instead of on a
boolean "setuid present".

The direction of the bug is instructive: the bit positions (4000/2000/1000) count from the top,
but the characters count from the left. **Octal is a number; `ls -l` is a string.** Confusing the
two is the most common mistake in permission tooling, and it is invisible until you print it.

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `chmod -R 777` | world-writable code and config | fix ownership, set a umask |
| secrets created with `open()` | 644 by default, readable by all | `os.open(..., 0o600)` |
| `>` for a log file | truncates on every restart | `>>`, plus rotation |
| `2>&1` in a parsed pipeline | errors corrupt the data stream | keep stderr separate |
| relying on SIGTERM being honoured | a stuck process needs SIGKILL and loses data | drain-and-exit protocol |
| cleanup only in a signal handler | lost on SIGKILL | WAL, atomic rename, leases |
| ignoring exit codes in a script | failures silently succeed | `set -e` or explicit checks |
| forgetting to close a pipe end | `communicate()` hangs forever | close the parent's copy |
| leaving the child unreaped | zombie slots accumulate | `wait()` in the supervisor |
| assuming Windows checks permissions | green tests, no guarantee | state the platform limit |

---

# 28. CHEAT SHEET

```bash
ls -l              # -rw-r--r--: owner, group, other
chmod 600 file     # rw-------, secrets
chmod 755 dir      # rwxr-xr-x, directories and executables
umask 077          # everything this process creates is private

cmd > out.log      # truncate
cmd >> out.log     # append
cmd 2> err.log     # stderr only
cmd > out.log 2>&1 # both

echo $?            # exit code of the last command
kill PID           # SIGTERM: please stop
kill -INT PID      # SIGINT
kill -9 PID        # SIGKILL: no handler, no cleanup

ps aux / ps -ef --forest
lsof -p PID / lsof +L1
df -h / du -sh * | sort -h
```

```python
stat.S_IMODE(os.stat(path).st_mode)          # 0o644
os.chmod(path, 0o600)
os.open(path, os.O_WRONLY | os.O_CREAT, 0o600)

producer = subprocess.Popen(..., stdout=subprocess.PIPE, text=True)
consumer = subprocess.Popen(..., stdin=producer.stdout, stdout=subprocess.PIPE, text=True)
producer.stdout.close()                      # or communicate() hangs
```

```text
0 success, non-zero failure, and the code is the message
SIGTERM asks, SIGKILL takes; only a protocol survives both
make the clean path the cheap path
shell to start things, Python to decide things
```

---

# 29. EXERCISES

1. **Render ten modes.** Generate the `ls -l` string for `644, 600, 755, 700, 640, 444, 777, 4755,
   2755, 1777` and check each against a real `ls -l` on Linux.
2. **Predict a umask.** For umask `022`, `027`, `077` and requests `666`/`777`, write the resulting
   mode before running anything, then verify.
3. **Prove the directory bit.** Create a directory with `--x` and confirm you can open a known file
   but cannot list it. Restore it afterwards.
4. **Break a pipe.** Remove `producer.stdout.close()` from the lab and watch `communicate()` hang.
   Add a timeout and record what you see.
5. **Compare shutdowns.** Send SIGTERM, then SIGKILL, to a child that writes to a file in a loop.
   Find a torn line in the file after the kill.
6. **Find a leaked file.** On a Linux box, delete a large file held open by a process and reconcile
   `df -h` with `du` using `lsof +L1`.

---

# 30. ASSESSMENT

1. What does `-rw-r-----` mean in octal, and who can write it?
2. Why can a directory with mode `r--` not be used to open the files it lists?
3. Why does `chmod 0444` not prevent `rm` on POSIX?
4. What does `umask 077` change about every file a service creates?
5. What is the difference between `s` and `S` in a permission string?
6. Why is a pipe a byte stream and not a message channel?
7. What happens if the parent does not close its copy of the producer's stdout?
8. Which signal can never be caught, and what does that cost a process mid-write?
9. Why is a stdin "stop" message a better shutdown mechanism than a signal handler?
10. `df -h` says full, `du` says empty. What is happening and what command finds it?

---

# 31. WHAT COMES NEXT

Day 22 — **Linux II: shell scripting, environment, cron, SSH.**
Today you read the system. Tomorrow you write for it: a deployment-style script with real exit
codes, `set -euo pipefail`, environment and secrets handling, a cron entry that does not overlap
itself, and SSH keys that are not passwords.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
a path is a name; the inode holds the bytes and the mode
nine bits, three identities, first match wins
octal is a number; ls -l is a string — do not confuse the direction
a directory needs x to be entered, and w to have files deleted
umask removes bits from everything a process creates
777 is always a deferred problem
secrets are created with 0o600, not with open()
0 is success, non-zero is failure, and the code is the message
SIGTERM asks, SIGKILL takes; cleanup needs a protocol
make the clean path the cheap path
```

## The Two Questions When Something Cannot Read a File

1. Who is the process running as, and which of the three identity rules matches first?
2. Which directory on the path is missing `x`, rather than which file is missing `r`?

## Checklist

- [ ] I can convert any `ls -l` string to octal and back.
- [ ] I can predict a new file's mode from a request and a umask.
- [ ] Secrets in my projects are created `0o600`.
- [ ] No `777` anywhere in my scripts.
- [ ] My scripts check exit codes and separate stderr.
- [ ] My pipeline code closes the parent's copy of the pipe.
- [ ] My services drain and exit 0 on SIGTERM.
- [ ] I know why SIGKILL loses data and what survives it.
- [ ] I check `df -h` and `lsof +L1` before restarting anything.
- [ ] `python lesson_21.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# A HARD KILL HAS NO CLEANUP.

### Day 21 — Linux I

*SIGTERM asks. SIGKILL takes.
Only a protocol gets you a goodbye.*

</div>
