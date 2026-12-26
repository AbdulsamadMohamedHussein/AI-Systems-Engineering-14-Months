"""
DAY 23 — REPRODUCIBLE ENVIRONMENTS: VENV, UV, DOCKER
Four questions, four measurements. No Docker daemon required — the part that
matters is the layer cache, and that is modelled exactly.

    venv      a real virtual environment, created and probed with its own
              interpreter, to show what isolation actually isolates
    pinning   three requirements files, linted for reproducibility
    drift     pyproject dependencies versus requirements.txt, both ways
    docker    a Dockerfile linter, plus a layer-cache simulation that shows
              why `COPY . .` before `pip install` costs you every rebuild

Usage
    python lesson_23.py

Exit code
    0  every environment property behaved as documented
    1  a measurement disagreed with the lesson
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path


# ---------------------------------------------------------------------------
# Part 1: a real virtual environment
# ---------------------------------------------------------------------------
def venv_python(root: Path) -> Path:
    return root / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def probe(interpreter: Path, expression: str) -> str:
    done = subprocess.run(
        [str(interpreter), "-c", expression], capture_output=True, text=True, timeout=120, check=False
    )
    return done.stdout.strip() if done.returncode == 0 else f"ERROR: {done.stderr.strip()}"


# ---------------------------------------------------------------------------
# Part 2: pinning
# ---------------------------------------------------------------------------
REQUIREMENT_FORMS = {
    "unpinned": "requests\nhttpx\n",
    "ranged": "requests>=2.0\nhttpx~=0.27\n",
    "pinned": "requests==2.32.3\nhttpx==0.28.1\ncertifi==2024.12.14\n",
}

NAME = re.compile(r"^\s*([A-Za-z0-9._-]+)\s*(==|>=|<=|~=|!=|>|<)?\s*([^\s;#]*)")


def pinning_findings(text: str) -> list[str]:
    findings: list[str] = []
    for number, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if not stripped or stripped.startswith(("#", "-")):
            continue
        match = NAME.match(line)
        if not match:
            continue
        name, operator, version = match.groups()
        if operator is None:
            findings.append(f"line {number}: {name} is unpinned; any version may install")
        elif operator in (">=", ">", "~="):
            findings.append(f"line {number}: {name}{operator}{version} allows a newer version later")
        elif operator == "==" and "*" in version:
            findings.append(f"line {number}: {name}=={version} is a wildcard, not a pin")
    return findings


def has_hashes(text: str) -> bool:
    return "--hash=sha256:" in text


# ---------------------------------------------------------------------------
# Part 3: pyproject versus requirements
# ---------------------------------------------------------------------------
PYPROJECT = """
[project]
name = "study-tracker"
version = "1.0.0"
requires-python = ">=3.10"
dependencies = [
    "requests==2.32.3",
    "httpx==0.28.1",
    "certifi==2024.12.14",
]
"""


def pyproject_dependencies(text: str) -> dict[str, str]:
    """A deliberately small parser: the `dependencies = [...]` array only."""
    block = re.search(r"^dependencies\s*=\s*\[(.*?)\]", text, re.S | re.M)
    if not block:
        return {}
    found: dict[str, str] = {}
    for entry in re.findall(r'"([^"]+)"', block.group(1)):
        match = NAME.match(entry)
        if match:
            name, operator, version = match.groups()
            found[name.lower()] = f"{operator or ''}{version}"
    return found


def requirements(text: str) -> dict[str, str]:
    found: dict[str, str] = {}
    for line in text.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        match = NAME.match(line)
        if match:
            name, operator, version = match.groups()
            found[name.lower()] = f"{operator or ''}{version}"
    return found


def drift(pyproject: str, requirements_text: str) -> list[str]:
    findings: list[str] = []
    declared = pyproject_dependencies(pyproject)
    locked = requirements(requirements_text)
    for name, spec in declared.items():
        if name not in locked:
            findings.append(f"{name}: in pyproject, missing from requirements")
        elif locked[name] != spec:
            findings.append(f"{name}: pyproject says {spec}, requirements says {locked[name]}")
    for name in locked:
        if name not in declared:
            findings.append(f"{name}: in requirements, not declared in pyproject (transitive?)")
    return findings


# ---------------------------------------------------------------------------
# Part 4: the Dockerfile linter and the layer cache
# ---------------------------------------------------------------------------
BAD_DOCKERFILE = """FROM python:latest
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
"""

GOOD_DOCKERFILE = """FROM python:3.12-slim AS builder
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
"""


def docker_findings(text: str) -> list[str]:
    findings: list[str] = []
    upper = text.upper()
    if not re.search(r"^FROM\s+\S+\s+AS\s+\S+", text, re.M | re.I):
        findings.append("single stage: build tools ship to production")
    if re.search(r"^FROM\s+\S+:latest", text, re.M | re.I):
        findings.append("base image uses :latest; the build is not reproducible")
    for token in re.findall(r"^FROM\s+(\S+)", text, re.M | re.I):
        if ":" not in token and "@" not in token:
            findings.append("base image has no tag at all")
    if "COPY . ." in text or "ADD . ." in text:
        findings.append("`COPY . .` copies everything, including tests and secrets")
    copy_index = upper.find("COPY . .")
    install_index = upper.find("PIP INSTALL")
    if copy_index != -1 and install_index != -1 and copy_index < install_index:
        findings.append("source is copied before dependencies are installed; every code change reinstalls")
    if "PIP INSTALL" in upper and "--NO-CACHE-DIR" not in upper:
        findings.append("pip cache is kept in the image; add --no-cache-dir")
    if "USER " not in upper:
        findings.append("no USER: the container runs as root")
    if "HEALTHCHECK" not in upper:
        findings.append("no HEALTHCHECK: an orchestrator cannot tell a hung process from a live one")
    if ".DOCKERIGNORE" not in text and "ADD ." in upper:
        findings.append("ADD without .dockerignore copies the build context blindly")
    return findings


@dataclass(frozen=True)
class Step:
    label: str
    inputs: frozenset[str]


STEPS_NAIVE = [
    Step("COPY . .", frozenset({"manifest", "source"})),
    Step("RUN pip install", frozenset({"manifest", "source"})),
    Step("CMD", frozenset({"manifest", "source"})),
]

STEPS_LAYERED = [
    Step("COPY pyproject + lock", frozenset({"manifest"})),
    Step("RUN pip install", frozenset({"manifest"})),
    Step("COPY src", frozenset({"source"})),
    Step("CMD", frozenset({"source"})),
]


def cache_hits(steps: list[Step], changed: set[str]) -> list[bool]:
    """A layer hits only if its inputs are unchanged AND every layer below hit."""
    hits: list[bool] = []
    chain_intact = True
    for step in steps:
        touched = bool(step.inputs & changed)
        if not chain_intact or touched:
            hits.append(False)
            chain_intact = False
        else:
            hits.append(True)
    return hits


def main() -> int:
    docker = shutil.which("docker")
    print(f"HOST: {os.name}  (python {sys.version.split()[0]})")
    print(f"DOCKER: {docker or 'not installed (the cache model below does not need it)'}\n")

    with tempfile.TemporaryDirectory() as folder:
        root = Path(folder)

        # ---- part 1: a real venv -----------------------------------------
        print("VIRTUAL ENVIRONMENT\n")
        venv_root = root / ".venv"
        created = subprocess.run(
            [sys.executable, "-m", "venv", str(venv_root)],
            capture_output=True,
            text=True,
            timeout=300,
            check=False,
        )
        interpreter = venv_python(venv_root)
        print(f"  python -m venv .venv            exit {created.returncode}")
        print(f"  interpreter                     {interpreter.relative_to(root)}")
        print(f"  pyvenv.cfg present              {(venv_root / 'pyvenv.cfg').exists()}")

        inside = probe(interpreter, "import sys; print(sys.prefix)")
        outside = probe(Path(sys.executable), "import sys; print(sys.prefix)")
        site_inside = probe(interpreter, "import site; print(site.getsitepackages()[0])")
        print(f"  sys.prefix outside              {outside}")
        print(f"  sys.prefix inside               {inside}")
        print(f"  site-packages inside            {site_inside}")
        print(f"  isolated site-packages          {'.venv' in site_inside}")

        third_party = probe(interpreter, "import pytest") if shutil.which("pytest") else "no pytest installed"
        print(f"  a system package visible?       {'no' if third_party.startswith('ERROR') else third_party}")

        # ---- part 2: pinning ---------------------------------------------
        print("\nPINNING\n")
        pin_results = {label: pinning_findings(text) for label, text in REQUIREMENT_FORMS.items()}
        for label, findings in pin_results.items():
            print(f"  {label:<10} {len(findings)} finding(s)")
            for finding in findings:
                print(f"      {finding}")
        print(f"\n  hashes in the pinned file?      {has_hashes(REQUIREMENT_FORMS['pinned'])}")

        # ---- part 3: drift -----------------------------------------------
        print("\nPYPROJECT VERSUS REQUIREMENTS\n")
        (root / "pyproject.toml").write_text(PYPROJECT, encoding="utf-8")
        (root / "requirements.lock").write_text(
            "requests==2.32.3\nhttpx==0.28.0\ncertifi==2024.12.14\nidna==3.10\n",
            encoding="utf-8",
        )
        findings = drift(PYPROJECT, (root / "requirements.lock").read_text(encoding="utf-8"))
        for finding in findings:
            print(f"  {finding}")
        print(f"  total drift findings: {len(findings)}")

        # ---- part 4: docker ----------------------------------------------
        print("\nDOCKERFILE\n")
        bad = docker_findings(BAD_DOCKERFILE)
        good = docker_findings(GOOD_DOCKERFILE)
        for finding in bad:
            print(f"  {finding}")
        print(f"\n  the fixed Dockerfile has {len(good)} findings")

        print("\nLAYER CACHE, TWO LAYOUTS\n")
        scenarios = [
            ("first build (nothing cached)", {"manifest", "source"}),
            ("only src/app.py changed", {"source"}),
            ("only pyproject.toml changed", {"manifest"}),
        ]
        print(f"  {'scenario':<30}{'naive hits':>12}{'layered hits':>14}")
        cache_table: list[tuple[str, int, int]] = []
        for label, changed in scenarios:
            naive = sum(1 for hit in cache_hits(STEPS_NAIVE, changed) if hit)
            layered = sum(1 for hit in cache_hits(STEPS_LAYERED, changed) if hit)
            cache_table.append((label, naive, layered))
            print(f"  {label:<30}{naive:>12}{layered:>14}")
        print(f"\n  naive: {len(STEPS_NAIVE)} steps, layered: {len(STEPS_LAYERED)} steps")
        print("  a source edit costs the layered build 0 reinstalls; the naive build reinstalls everything")

        checks = [
            ("the venv was created", created.returncode == 0 and interpreter.exists()),
            ("pyvenv.cfg exists", (venv_root / "pyvenv.cfg").exists()),
            ("the venv has its own sys.prefix", inside != outside and inside.endswith(".venv")),
            ("the venv has its own site-packages", ".venv" in site_inside),
            ("the unpinned file is rejected", len(pin_results["unpinned"]) == 2),
            ("the ranged file is rejected", len(pin_results["ranged"]) == 2),
            ("the pinned file is clean", pin_results["pinned"] == []),
            ("the pinned file has no hashes yet", not has_hashes(REQUIREMENT_FORMS["pinned"])),
            ("drift is detected in both directions", len(findings) == 2),
            ("the version mismatch is named", any("0.28.0" in finding for finding in findings)),
            ("the transitive dependency is named", any("idna" in finding for finding in findings)),
            ("the bad Dockerfile is rejected", len(bad) >= 6),
            ("the latest tag is named", any("latest" in finding for finding in bad)),
            ("running as root is named", any("root" in finding for finding in bad)),
            ("the fixed Dockerfile is clean", good == []),
            ("a first build is all misses", cache_table[0][1] == 0 and cache_table[0][2] == 0),
            ("a source edit invalidates the naive build", cache_table[1][1] == 0),
            ("a source edit keeps the layered install", cache_table[1][2] == 2),
            ("a manifest edit invalidates the layered install", cache_table[2][2] == 0),
        ]

        print("\n" + "-" * 66)
        for label, ok in checks:
            print(f"{'PASS' if ok else 'FAIL'}   {label}")
        passed = sum(1 for _, ok in checks if ok)
        print(f"{passed}/{len(checks)} environment checks passed")
        print("-" * 66)

    if passed == len(checks):
        print("Reproducible means: same inputs, same bytes, on a machine you do not own.")
        return 0

    print("An environment claim disagreed with this lesson.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
