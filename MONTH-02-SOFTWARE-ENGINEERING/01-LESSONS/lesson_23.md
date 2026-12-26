<div align="center">

<img src="https://img.shields.io/badge/MONTH_02-SOFTWARE_ENGINEERING-2563EB?style=for-the-badge" />

# DAY 23 — REPRODUCIBLE ENVIRONMENTS

### VENV · PINNING · LOCK FILES · DOCKER LAYERS

<img src="https://img.shields.io/badge/PYTHON-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" />
<img src="https://img.shields.io/badge/DOCKER-LAYERS-2496ED?style=for-the-badge&logo=docker&logoColor=white" />
<img src="https://img.shields.io/badge/MONTH-02-DAY_23-16A34A?style=for-the-badge" />

<br>

**1 REAL VENV · 4 UNPINNED CLAIMS · 2 DRIFTS · 7 DOCKERFILE DEFECTS**

*Reproducible means: same inputs, same bytes, on a machine you do not own.*

</div>

---

# TABLE OF CONTENTS

1. Learning Objectives
2. What Reproducible Means
3. The Three Machines Problem
4. Virtual Environments: What They Isolate
5. `pyvenv.cfg` and `sys.prefix`
6. venv, virtualenv, conda, uv
7. Requirements Files
8. Pinning: `==`, `~=`, `>=`
9. Hashes and `--require-hashes`
10. Lock Files and Transitive Dependencies
11. `uv`: Speed and a Lockfile
12. pyproject Versus requirements Drift
13. Booting the App
14. Docker: Layers Are the Build
15. Layer Order: the Expensive Step First
16. The Cache Simulation
17. Multi-Stage Builds
18. Base Images: Tags, Digests, slim
19. Running as Non-Root
20. HEALTHCHECK and Signals
21. `.dockerignore`
22. Pinning the Interpreter
23. Determinism Beyond Dependencies
24. What Cannot Be Reproduced
25. Dev and Prod Images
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

- Explain exactly what a virtual environment isolates, and prove it with `sys.prefix`.
- Turn a requirements file from "works today" into "works the same tomorrow", including hashes.
- Detect drift between `pyproject.toml` and a lock file, in both directions.
- Order Dockerfile layers so a source edit does not reinstall dependencies — and measure the
  difference.
- Write a multi-stage Dockerfile that runs as a non-root user with a health check.

---

# 2. WHAT REPRODUCIBLE MEANS

A build is reproducible when the same inputs produce the same output **on a machine that is not
yours**. Not "it works on my laptop", not "it worked yesterday", not "it works if you have the
right Python".

Three inputs define a Python build:

| Input | Declared where | Fails when |
|---|---|---|
| interpreter | `requires-python`, base image tag | 3.11 vs 3.12 subtleties |
| dependencies | `pyproject.toml` + lock | ranges resolve differently |
| code | the commit | someone runs an uncommitted tree |

Reproducibility is not a property of your code. It is a property of **the declaration of its
inputs**.

---

# 3. THE THREE MACHINES PROBLEM

Every project runs on at least three machines, and they disagree in silence:

| Machine | Difference that bites |
|---|---|
| yours | a global package you installed in March |
| your colleague's | macOS, Python 3.9 from Xcode, ARM |
| CI / production | Ubuntu 24.04, Python 3.12, no shell history |

The gap is usually invisible until the first deploy, because Python is forgiving: a missing
dependency and an extra global one both "work" locally. The whole of today is about closing that
gap by **declaring** rather than **hoping**.

---

# 4. VIRTUAL ENVIRONMENTS: WHAT THEY ISOLATE

A venv is a directory with:

- a copy (or symlink) of the interpreter;
- its own `site-packages`;
- a `pyvenv.cfg` pointing at the base installation.

Measured, with a real venv:

```text
  python -m venv .venv            exit 0
  interpreter                     .venv\Scripts\python.exe
  sys.prefix outside              C:\Python\Python314
  sys.prefix inside               C:\Users\hp\...\.venv
  site-packages inside            C:\Users\hp\...\.venv
  isolated site-packages          True
```

What it isolates: **third-party packages and their versions**. What it does *not* isolate: the
interpreter version itself (it is a link to the base), the stdlib, OS libraries, environment
variables, or the working directory.

That distinction is why "use a venv" is necessary and not sufficient.

---

# 5. `pyvenv.cfg` AND `sys.prefix`

```ini
home = C:\Python\Python314
include-system-site-packages = false
version = 3.14.7
```

`sys.prefix` is the switch that makes the venv work: when Python starts from `.venv/Scripts/python`,
it reads `pyvenv.cfg`, sets `sys.prefix` to the venv, and puts `.venv/Lib/site-packages` first on
the import path.

Practical consequences:

- **use the venv's interpreter explicitly** (`.venv/bin/python`, not `python`) in scripts and CI;
- `include-system-site-packages = false` is the default and should stay that way;
- activating a shell is convenience, not mechanism — every CI step should call the path.

---

# 6. VENV, VIRTUALENV, CONDA, UV

| Tool | Isolates | Speed | Notes |
|---|---|---|---|
| `venv` | packages | fast | stdlib, always available |
| `virtualenv` | packages | faster | extra features, third-party |
| `conda` | packages **and** interpreters | slow | good for non-Python deps |
| `uv` | packages | fastest | Rust, also does resolution and locking |

The lab uses `venv` because it is in the stdlib and therefore demonstrable without installing
anything — the same reasoning as every other lab in this month.

For real work, `uv` is the current default choice: `uv venv`, `uv sync`, `uv lock` give you a venv
**and** a lockfile in one step, an order of magnitude faster.

---

# 7. REQUIREMENTS FILES

```text
requests
httpx>=0.27
requests==2.32.3
```

Three lines, three different promises:

- `requests` — any version, including one released tomorrow;
- `httpx>=0.27` — anything newer, so a breaking 1.0 will be installed silently;
- `requests==2.32.3` — exactly this one.

Only the third is a declaration you can reproduce.

---

# 8. PINNING: `==`, `~=`, `>=`

The lab's linter names the two weak forms:

```text
  unpinned   2 finding(s)
      line 1: requests is unpinned; any version may install
      line 2: httpx is unpinned; any version may install
  ranged     2 finding(s)
      line 1: requests>=2.0 allows a newer version later
      line 2: httpx~=0.27 allows a newer version later
  pinned     0 finding(s)
```

| Form | Meaning | Reproducible |
|---|---|---|
| `==` | exactly this version | yes |
| `~=` | compatible release (`~=0.27` → `>=0.27,<1.0`) | no |
| `>=` | this or anything newer | no |
| `!=` | exclude one version | no |

The nuance worth knowing: **pins belong in the lock file, ranges belong in `pyproject.toml`.** A
library declares compatible ranges; an application locks exact versions. Using ranges in a
deployed app is the mistake; using pins in a library is a different mistake (it fights everyone
else's resolver).

---

# 9. HASHES AND `--require-hashes`

A version pin still trusts the index. A hash pin does not:

```text
requests==2.32.3 \
    --hash=sha256:70761cfe03c773ceb22aa2f671b4757976145175cdfca038c02654d061d6dcc6
```

```bash
pip install --require-hashes -r requirements.lock
```

Now a tampered or substituted package fails the install. This is the difference between
"the same version" and "the same bytes" — and it is the only defence against a compromised index
or a typosquatted package that shares a version number.

Cost: hashes must be regenerated whenever anything changes, which is exactly what a lock tool is
for. `pip-compile --generate-hashes`, `uv lock`, `poetry export` all do it.

---

# 10. LOCK FILES AND TRANSITIVE DEPENDENCIES

The lab's drift check exposes the real problem:

```text
  httpx: pyproject says ==0.28.1, requirements says ==0.28.0
  idna: in requirements, not declared in pyproject (transitive?)
```

`idna` is nobody's direct dependency — it arrives through `requests` and `httpx`. Two consequences:

1. **A direct-only requirements file is not a lock.** It cannot reproduce the environment,
   because it does not mention `idna`, `certifi`, `urllib3`, `h11`…
2. **Transitive pins change without your knowledge.** `httpx 0.28.1` may need `idna 3.10`; a later
   resolver run picks `3.11` for the same direct spec.

A lock file pins **every** package, direct and transitive, with hashes. That is the whole point of
it existing separately from `pyproject.toml`.

---

# 11. `uv`: SPEED AND A LOCKFILE

```bash
uv venv                      # a venv, in milliseconds
uv add httpx                 # adds to pyproject, resolves, locks
uv sync                      # installs exactly what uv.lock says
uv lock --upgrade-package httpx   # deliberate, reviewable upgrade
```

Why it is the current default:

- resolution and install are 10–100× faster than pip;
- `uv.lock` is committed and checked, so drift is visible in review (Day 20's argument);
- `uv sync --frozen` fails if the lock is stale, which is what CI should run.

The principle, whatever the tool: **CI installs from the lock, never from ranges.**

---

# 12. PYPROJECT VERSUS REQUIREMENTS DRIFT

Two files describing the same dependencies is a duplication, and duplication rots (Day 19).
Today's check is Day 20's spec-versus-routes argument in a new costume:

```python
findings = drift(PYPROJECT, requirements_lock_text)   # both directions
```

Both directions matter:

- **pyproject → lock**: a declared dependency missing from the lock cannot be installed
  reproducibly;
- **lock → pyproject**: an undeclared package in the lock is either transitive (fine, expect it)
  or an accidental dependency nobody declared (a bug that outlives its author).

The fix is structural, not disciplinary: generate the lock from `pyproject.toml` and check it in
CI. Two hand-written files cannot stay in agreement.

---

# 13. BOOTING THE APP

```bash
python -m src.app          # works from the project root, honours PYTHONPATH
python src/app.py          # works if and only if its directory is on sys.path
```

`python -m` is the reproducible form: it puts the current directory on `sys.path` the same way in
every environment, so relative imports and `__init__.py` packages behave identically locally, in
CI and in the container.

That is why the lab's Dockerfile ends with `CMD ["python", "-m", "src.app"]` rather than a path —
the exec form plus `-m` is the combination that survives a WORKDIR change.

---

# 14. DOCKER: LAYERS ARE THE BUILD

A Dockerfile is a list of layers, each cached by the hash of its instruction **and the state of
everything before it**. Understand that sentence and Docker becomes predictable:

- a layer is reused only if its instruction and every earlier layer are unchanged;
- changing an early layer invalidates **everything after it**;
- therefore the order of instructions is a performance decision, not a style one.

The whole art of a good Dockerfile is: **put what changes rarely at the top, and what changes
often at the bottom.**

---

# 15. LAYER ORDER: THE EXPENSIVE STEP FIRST

The lab lints the classic mistake:

```text
  source is copied before dependencies are installed; every code change reinstalls
```

`COPY . .` before `RUN pip install` means **every source edit changes the copy layer, which
invalidates the install layer**, which re-downloads and reinstalls everything. On a project with
a heavy dependency tree, that is minutes per build, per push.

The fix is ordering, not tooling:

```dockerfile
COPY pyproject.toml requirements.lock ./
RUN pip install --no-cache-dir --prefix=/install -r requirements.lock
COPY src ./src
```

Dependencies change weekly; source changes hourly. So dependencies go first.

---

# 16. THE CACHE SIMULATION

```text
  scenario                        naive hits  layered hits
  first build (nothing cached)             0             0
  only src/app.py changed                  0             2
  only pyproject.toml changed              0             0
```

Read the middle row: after a one-line source change, the layered build keeps **2 of 4** layers —
the manifest copy and the dependency install — and only rebuilds the source copy and the CMD. The
naive build keeps **0 of 3** and reinstalls everything.

And the third row is the honest other half: when the *manifest* changes, the layered build loses
the install too (0 hits). You cannot get both; layering only optimises for the change that
happens most often.

The lab does not need a Docker daemon for this, because the cache rule is a pure function of
layer order and inputs. That is also why the rule transfers to BuildKit, Kaniko and every CI
cache — the mechanism is the same, only the storage differs.

---

# 17. MULTI-STAGE BUILDS

```dockerfile
FROM python:3.12-slim AS builder
COPY pyproject.toml requirements.lock ./
RUN pip install --no-cache-dir --prefix=/install -r requirements.lock

FROM python:3.12-slim
COPY --from=builder /install /usr/local
COPY src ./src
```

Three wins:

- **size**: compilers, headers and pip caches stay in the builder;
- **attack surface**: no build toolchain in the runtime image;
- **clarity**: the final stage states exactly what production needs.

The linter flags a single-stage build for the first reason people forget: gcc in a runtime image
is not just bytes, it is an exploit primitive.

---

# 18. BASE IMAGES: TAGS, DIGESTS, SLIM

| Form | Reproducible | Notes |
|---|---|---|
| `python` | no | implicit `latest` |
| `python:latest` | no | moves under you |
| `python:3.12-slim` | mostly | tag can be re-pushed |
| `python:3.12.7-slim@sha256:...` | yes | exact bytes |

The pragmatic ladder: pin the minor version (`3.12-slim`) so security updates flow, and pin the
digest in a release build so the artefact is reproducible. Renovate/Dependabot can bump the digest
in a reviewable PR — which is the point: **make the change visible instead of automatic.**

`slim` (Debian slim) is usually the right base; `alpine` is smaller but its musl libc breaks many
wheels, which turns a 30 MB saving into a Rust toolchain in your build.

---

# 19. RUNNING AS NON-ROOT

```text
  no USER: the container runs as root
```

Root in a container is root on the host kernel for anything that escapes the container. Two lines:

```dockerfile
RUN useradd --create-user app && chown -R app /app
USER app
```

The detail people miss: `USER` must come **after** the `chown`, and the application must not need
to write anywhere outside its own directory — otherwise the correct fix is a mounted volume with
the right ownership, not root.

Also relevant: file ownership of copied files, and the fact that `USER` in one stage does not
carry to the next.

---

# 20. HEALTHCHECK AND SIGNALS

```dockerfile
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health')"
```

Without it, an orchestrator cannot distinguish:

- a process that is running but hung;
- a process that is running and healthy.

Kubernetes has its own probes, but `HEALTHCHECK` is what makes `docker run` honest, and it is the
cheap version of the same idea.

Signals matter alongside it (Day 21): the **exec form** (`CMD ["python", "-m", "src.app"]`) makes
your process PID 1, so it receives SIGTERM directly and can drain. The shell form
(`CMD python -m src.app`) puts `/bin/sh` at PID 1, which does **not** forward signals — your
handler never runs, and the orchestrator escalates to SIGKILL after the grace period.

---

# 21. `.dockerignore`

The build context is everything sent to the daemon. Without a `.dockerignore`, that includes:

- `.git` (often hundreds of MB, and your entire history);
- `.venv` (gigabytes, and platform-specific);
- `__pycache__`, `.pytest_cache`, `.mypy_cache`;
- `.env` — **secrets**, silently baked into a layer.

A minimal file:

```text
.git
.venv
__pycache__
*.pyc
.pytest_cache
.mypy_cache
.env
```

Two reasons it matters: speed (context transfer) and safety (a secret in a layer is in every image
pulled from that registry, forever).

---

# 22. PINNING THE INTERPRETER

Three places must agree, and this course has checked them since Day 12:

| Place | Declares |
|---|---|
| `pyproject.toml` → `requires-python` | what the code supports |
| CI matrix | what is tested |
| Dockerfile base image | what runs |

If the README says 3.10, `requires-python` says `>=3.10`, CI runs 3.12 and the image is
`python:3.12-slim`, you have three claims and no guarantee. Pick the runtime version, test on it,
and state it once.

---

# 23. DETERMINISM BEYOND DEPENDENCIES

Pinned packages are necessary and nowhere near sufficient. Things that still differ between two
identical builds:

| Source | Symptom | Fix |
|---|---|---|
| time / timezone | tests that pass in UTC+3 only | inject a clock (Day 15) |
| locale | sorting, number formats, `str.lower()` | set `LC_ALL=C.UTF-8` |
| random seeds | different "shuffle" order | seed explicitly (Day 14) |
| `PYTHONHASHSEED` | set iteration order changes | do not rely on ordering |
| filesystem case | `README.md` vs `readme.md` | match the canonical name |
| CPU architecture | float results, wheel availability | build per platform |
| network | "latest" data at build time | vendor or pin it |

The rule: **anything you did not declare is an input you did not know you had.**

---

# 24. WHAT CANNOT BE REPRODUCED

An honest list, because pretending otherwise is how teams get surprised:

- **the OS kernel and libc** — `slim` vs `alpine` differ in ways that surface at runtime;
- **remote services** — an API that changed its response shape;
- **wall-clock time** — "yesterday's data" is not a reproducible input;
- **hardware** — ARM vs x86 floating point, and GPU drivers;
- **secrets** — by design; the build should not depend on them.

Reproducibility is a direction, not a state. The practical goal: every *declared* input is
pinned, and every *undeclared* input is either removed or recorded in the lock.

---

# 25. DEV AND PROD IMAGES

Three useful shapes:

| Shape | Contents | Use |
|---|---|---|
| one image, dev extras | pytest, debugger, reload | local |
| one image, no dev extras | runtime only | production |
| two files (`Dockerfile`, `Dockerfile.dev`) | different bases, different CMD | clearest |

What to avoid: a single image that contains the toolchain *and* is deployed, "because it is
easier". That is the single-stage problem from §17, and it doubles the attack surface for
convenience.

Compose (or `docker compose`) belongs on the dev side; production should run one process per
container, with the orchestration outside the image.

---

# 26. THE LAB YOU RAN

`lesson_23.py` creates a real venv and probes it with its own interpreter, lints four requirements
forms, detects pyproject-versus-lock drift in both directions, lints two Dockerfiles, and simulates
the layer cache for two layouts.

```text
VIRTUAL ENVIRONMENT
  python -m venv .venv            exit 0
  sys.prefix outside              C:\Python\Python314
  sys.prefix inside               ...\.venv
  isolated site-packages          True

PINNING
  unpinned   2 finding(s)
  ranged     2 finding(s)
  pinned     0 finding(s)
  hashes in the pinned file?      False

PYPROJECT VERSUS REQUIREMENTS
  httpx: pyproject says ==0.28.1, requirements says ==0.28.0
  idna: in requirements, not declared in pyproject (transitive?)

DOCKERFILE
  base image uses :latest; the build is not reproducible
  `COPY . .` copies everything, including tests and secrets
  source is copied before dependencies are installed; every code change reinstalls
  pip cache is kept in the image; add --no-cache-dir
  no USER: the container runs as root
  no HEALTHCHECK: an orchestrator cannot tell a hung process from a live one
  the fixed Dockerfile has 0 findings

LAYER CACHE, TWO LAYOUTS
  scenario                        naive hits  layered hits
  first build (nothing cached)             0             0
  only src/app.py changed                  0             2
  only pyproject.toml changed              0             0

19/19 environment checks passed
```

**Two defects found while writing it, both about models lying:**

1. **"No tag at all" matched tagged images.** The regex was `^FROM\s+\S+$`, and `\S+` happily
   matches `python:3.12-slim` — so the *fixed* Dockerfile was flagged. The check had to look for
   the absence of `:` or `@` in the image token, not for a bare word. A regex that describes the
   wrong shape passes everything it should fail.
2. **A `"*"` sentinel broke the cache model.** I used `changed = {"*"}` to mean "everything
   changed", but the layered steps declared specific inputs, so `*` matched nothing: the cold build
   reported 4 hits, and a source edit also reported 4. The model now uses logical names
   (`manifest`, `source`) and intersection. The general lesson: **a sentinel value inside a model
   is a second language, and the model will speak it inconsistently.**

---

# 27. ANTI-PATTERNS

| Anti-pattern | Cost | Fix |
|---|---|---|
| `pip install -r` with ranges in CI | yesterday's green build fails today | install from the lock |
| no lock file | transitive versions drift silently | `uv lock`, `pip-compile` |
| pins in a library's `pyproject` | fights every consumer's resolver | ranges in libraries, pins in apps |
| hashes skipped | a compromised index installs fine | `--require-hashes` |
| `pip freeze` as the lock | includes your machine's junk | generate from the declared deps |
| `COPY . .` first | every edit reinstalls everything | manifest → install → source |
| `FROM python` / `:latest` | the base moves under you | tag the minor, digest the release |
| running as root | container escape becomes host escape | `USER app` after `chown` |
| shell-form `CMD` | SIGTERM never reaches your code | exec form, `python -m` |
| no `.dockerignore` | `.git` and `.env` baked into the image | a six-line file |
| the image IS the dev env | toolchain in production | multi-stage, or two files |

---

# 28. CHEAT SHEET

```bash
python -m venv .venv && .venv/bin/python -m pip install -e .
uv venv && uv sync --frozen            # lock-driven, fast, CI-safe
pip install --require-hashes -r requirements.lock
python -m pip freeze                   # only for a throwaway, never a lock
```

```dockerfile
FROM python:3.12-slim AS builder
WORKDIR /app
COPY pyproject.toml requirements.lock ./
RUN pip install --no-cache-dir --prefix=/install -r requirements.lock

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /install /usr/local
COPY src ./src
RUN useradd --create-user app && chown -R app /app
USER app
EXPOSE 8080
HEALTHCHECK CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/health')"
CMD ["python", "-m", "src.app"]
```

```text
rarely-changing layers first: manifest, install, then source
ranges in pyproject, exact pins plus hashes in the lock
CI installs from the lock and fails if it is stale
tag the interpreter in three places, and make them agree
exec-form CMD, so SIGTERM reaches your handler
```

---

# 29. EXERCISES

1. **Prove isolation.** Create a venv, install one package into it, and show that the system
   interpreter cannot import it. Then show the reverse.
2. **Pin a project.** Take an unpinned requirements file, lock it with hashes, and record what
   changed in the tree.
3. **Break the lock deliberately.** Edit one transitive version in the lock, run the install, and
   read the error. Then restore it.
4. **Time two Dockerfiles.** Build both the naive and the layered version twice, changing one
   source file in between. Record the wall-clock difference.
5. **Shrink an image.** Convert a single-stage build to multi-stage and measure the size before
   and after.
6. **Find an undeclared input.** List everything in your build that is not pinned: time, locale,
   network data, base image digest. Pin what you can, record the rest.

---

# 30. ASSESSMENT

1. What does a venv isolate, and what does it definitely not isolate?
2. Why is `requests>=2.0` not reproducible, even on the day it installs cleanly?
3. What does `--require-hashes` protect against that `==` does not?
4. Why is a direct-dependency-only requirements file not a lock?
5. Which two drifts does the pyproject/requirements check find, and why check both directions?
6. Why does `COPY . .` before `pip install` cost you the install layer every time?
7. When does layering *not* help, and why is that acceptable?
8. What are the three wins of a multi-stage build?
9. Why must `CMD` be the exec form for graceful shutdown to work?
10. Name four inputs that remain undeclared even after pinning everything.

---

# 31. WHAT COMES NEXT

Day 24 — **Task automation: Makefile and hooks.**
You now have a reproducible environment and a script discipline. Tomorrow makes them convenient
enough to be used: `make test lint run`, self-documenting targets, `.PHONY`, and git hooks that
run the same commands locally that CI runs remotely — so the gate (Day 18) is not the first place
a mistake is discovered.

---

# 32. REVISION NOTES + CHECKLIST

## The Rules in Ten Lines

```text
reproducible = declared inputs, not a working laptop
a venv isolates packages; use its interpreter by path, not by activation
ranges in pyproject, exact pins plus hashes in the lock
a direct-only requirements file is not a lock: transitive deps count
CI installs from the lock, and fails when it is stale
Docker layers cache on order: rare changes first, frequent changes last
COPY . . before install costs you the install every build
multi-stage: no toolchain in production, smaller and safer
USER after chown; exec-form CMD so SIGTERM arrives
anything undeclared is an input you did not know you had
```

## The Two Questions Before a Build Ships

1. If a colleague clones this today, will they get the same bytes I have?
2. Which layer of this image would I have to rebuild to change one line of code?

## Checklist

- [ ] A lock file exists, is committed, and contains transitive pins with hashes.
- [ ] CI installs with `--frozen`/`--require-hashes`, never from ranges.
- [ ] pyproject and the lock agree, and a check enforces it.
- [ ] The Dockerfile copies the manifest before the source.
- [ ] The base image is tagged, and release builds pin a digest.
- [ ] The final stage is multi-stage and contains no build toolchain.
- [ ] `USER` is set after `chown`, and the app writes only where it should.
- [ ] `CMD` is exec-form, with `python -m`.
- [ ] `HEALTHCHECK` exists.
- [ ] `.dockerignore` excludes `.git`, `.venv`, caches and `.env`.
- [ ] `requires-python`, CI and the image tag agree.
- [ ] `python lesson_23.py` exits 0 on my machine.
- [ ] `ruff check` and every earlier lesson script still pass.

---

<div align="center">

# SAME INPUTS. SAME BYTES. A MACHINE YOU DO NOT OWN.

### Day 23 — Reproducible Environments

*Anything you did not declare is an input you did not know you had.*

</div>
