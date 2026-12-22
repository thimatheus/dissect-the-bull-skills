#!/usr/bin/env python3
"""Deterministic checks for this repository. Standard library only.

  python3 scripts/validate-skills.py          check
  python3 scripts/validate-skills.py --fix    first copy the protocol block into every SKILL.md
"""
import filecmp
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
NAMES = [p.name for p in SKILLS]
BLOCK = re.compile(r"<!-- bull:protocol:start -->.*?<!-- bull:protocol:end -->", re.S)
SECTIONS = ["## Inputs", "## Process", "## Outputs", "## Typical cuts", "## Protections",
            "## Signs of excess", "## Before and after", "## Exit criterion"]
MAX_LINES, MAX_BYTES = 300, 20_000  # house limits, stricter than the format's 500 lines
MAX_DESC, MAX_DESC_TOTAL = 600, 6_000  # Codex shares a limited catalog budget across all skills
SECRETS = {
    "private key": r"BEGIN [A-Z ]*PRIVATE KEY",
    "AWS key": r"AKIA[0-9A-Z]{16}",
    "API token": r"\b(sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9-]{10,})",
    "email address": r"[A-Za-z0-9._%+-]+@(?!example\.)[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
}
errors = []


def fail(path, message):
    errors.append(f"{path.relative_to(ROOT)}: {message}")


def repo_files():
    skip = {".git", "node_modules", "__pycache__"}
    return [p for p in ROOT.rglob("*") if p.is_file() and not skip & set(p.relative_to(ROOT).parts)]


def check_skills(fix):
    protocol = BLOCK.search((ROOT / "skills/dissect-the-bull/references/protocol.md").read_text("utf-8")).group(0)
    seen, total = {}, 0
    for skill in SKILLS:
        path = skill / "SKILL.md"
        if not path.is_file():
            fail(skill, "missing SKILL.md")
            continue
        text = path.read_text("utf-8")
        if fix:
            text = BLOCK.sub(lambda _: protocol, text)
            path.write_text(text, "utf-8", newline="\n")
        match = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not match:
            fail(path, "frontmatter must start on line 1")
            continue
        meta = dict(line.split(": ", 1) for line in match.group(1).splitlines() if ": " in line)
        if set(meta) != {"name", "description", "license"}:
            fail(path, f"frontmatter fields must be name, description, license; got {sorted(meta)}")
        name, desc = meta.get("name", ""), meta.get("description", "")
        if name != skill.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            fail(path, f"invalid name or differs from folder: {name!r}")
        if not (desc.startswith('"') and desc.endswith('"') and '"' not in desc[1:-1] and "\\" not in desc):
            fail(path, "description must be one double-quoted line without inner quotes or backslashes")
        desc = desc.strip('"')
        total += len(desc)
        if not 0 < len(desc) <= MAX_DESC:
            fail(path, f"description has {len(desc)} characters, limit {MAX_DESC}")
        for marker in ("PT:", "Not for"):
            if marker not in desc:
                fail(path, f"description lacks {marker!r}")
        if desc in seen:
            fail(path, f"same description as {seen[desc]}")
        seen[desc] = name
        found = BLOCK.search(text)
        if not found or found.group(0) != protocol:
            fail(path, "protocol block differs from references/protocol.md (run --fix)")
        for section in SECTIONS:
            if f"\n{section}\n" not in text:
                fail(path, f"missing section {section!r}")
    if total > MAX_DESC_TOTAL:
        errors.append(f"descriptions add up to {total} characters, limit {MAX_DESC_TOTAL}")


def check_files():
    for path in repo_files():
        try:
            text = path.read_text("utf-8")
        except UnicodeDecodeError:
            fail(path, "not a UTF-8 text file")
            continue
        if len(text.splitlines()) > MAX_LINES or len(text.encode()) > MAX_BYTES:
            fail(path, f"over {MAX_LINES} lines or {MAX_BYTES} bytes")
        for label, pattern in SECRETS.items():
            if path.name != "validate-skills.py" and re.search(pattern, text):
                fail(path, f"possible {label}")
        if path.suffix == ".md":
            prose = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
            for link in re.findall(r"\]\(([^)\s]+)\)", prose):
                target = link.split("#")[0]
                if target and not re.match(r"[a-z]+:", target) and not (path.parent / target).exists():
                    fail(path, f"broken link: {link}")


def check_readmes():
    for name in ("README.md", "README.pt-BR.md"):
        path = ROOT / name
        listed = re.findall(r"^\| `([a-z-]+)` \|", path.read_text("utf-8"), re.M)
        if sorted(listed) != NAMES:
            fail(path, f"skill table must list exactly {NAMES}; got {sorted(listed)}")


def same_tree(a, b, ignore=".installed-by-dissect-the-bull"):
    c = filecmp.dircmp(a, b, ignore=[ignore])
    if c.left_only or c.right_only or c.funny_files:
        return False
    _, bad, err = filecmp.cmpfiles(a, b, c.common_files, shallow=False)
    return not bad and not err and all(same_tree(a / d, b / d) for d in c.common_dirs)


def check_installer(label, command, project_args, uninstall):
    with tempfile.TemporaryDirectory() as tmp:
        project = pathlib.Path(tmp) / "my project"
        project.mkdir()
        (project / "BULL.md").write_text("keep me\n", "utf-8")
        args = command + project_args(str(project))

        def run(extra=()):
            return subprocess.run(args + list(extra), capture_output=True, text=True)

        for attempt in (1, 2):
            result = run()
            if result.returncode:
                errors.append(f"{label}: run {attempt} failed: {result.stderr.strip()}")
                return
        for folder in (".claude", ".agents"):
            installed = project / folder / "skills"
            if sorted(p.name for p in installed.iterdir()) != NAMES:
                errors.append(f"{label}: wrong skill list in {folder}")
            elif not all(same_tree(ROOT / "skills" / n, installed / n) for n in NAMES):
                errors.append(f"{label}: {folder} differs from source")
        foreign = project / ".claude" / "skills" / "bull-ux"
        shutil.rmtree(foreign)
        foreign.mkdir()
        (foreign / "SKILL.md").write_text("someone else's\n", "utf-8")
        if run().returncode == 0:
            errors.append(f"{label}: overwrote a skill it did not install")
        if run([uninstall]).returncode:
            errors.append(f"{label}: uninstall failed")
        left = sorted(str(p.relative_to(project)) for p in project.rglob("SKILL.md"))
        if left != [str(foreign.relative_to(project) / "SKILL.md")]:
            errors.append(f"{label}: uninstall left or removed the wrong files: {left}")
        if (project / "BULL.md").read_text("utf-8") != "keep me\n":
            errors.append(f"{label}: BULL.md was changed")


def check_installers():
    ran = []
    if sys.platform != "win32":
        check_installer("install.sh", ["sh", str(ROOT / "install/install.sh")],
                        lambda d: ["--scope", "project", "--dir", d], "--uninstall")
        ran.append("install.sh")
    for shell in ("pwsh", "powershell"):
        if shutil.which(shell):
            check_installer(f"install.ps1 ({shell})",
                            [shell, "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(ROOT / "install/install.ps1")],
                            lambda d: ["-Scope", "project", "-Dir", d], "-Uninstall")
            ran.append(f"install.ps1 ({shell})")
    return ran


check_skills("--fix" in sys.argv)
check_files()
check_readmes()
ran = check_installers()
print(f"{len(SKILLS)} skills; installers tested: {', '.join(ran) or 'none'}")
if len(SKILLS) != 10:
    errors.append(f"expected 10 skills, found {len(SKILLS)}")
print("\n".join(f"FAIL {e}" for e in errors) or "OK")
sys.exit(1 if errors else 0)
