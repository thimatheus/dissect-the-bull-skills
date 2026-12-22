#!/usr/bin/env python3
"""Runs scenarios with Claude Code in throwaway folders. Costs real model usage.

  python3 evals/run.py OUTPUT_DIR [scenario-id ...]

Each turn is a fresh session with no memory of the previous one. To test another agent,
install with `install/install.sh --agent agents` and send the same turns by hand.
"""
import concurrent.futures
import json
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "scenarios"))
import fixtures  # noqa: E402
from scenarios import S  # noqa: E402

TOOLS = "Read,Glob,Grep,Write,Edit,Skill,Bash(node:*),Bash(npm test:*),Bash(ls:*)"


def run(scenario, out, with_skills):
    name = scenario["id"] + ("" if with_skills else "--baseline")
    work = out / name / "work"
    shutil.rmtree(out / name, ignore_errors=True)
    work.mkdir(parents=True)
    for rel, content in (getattr(fixtures, scenario["fixture"]) if scenario["fixture"] else {}).items():
        (work / rel).parent.mkdir(parents=True, exist_ok=True)
        (work / rel).write_text(content, "utf-8")
    subprocess.run(["git", "init", "-q"], cwd=work, check=True)
    if with_skills:
        subprocess.run(["sh", str(HERE.parent / "install/install.sh"), "--scope", "project", "--agent", "claude",
                        "--dir", str(work)], check=True, capture_output=True)
    turns = []
    for prompt in scenario["turns"]:
        proc = subprocess.run(
            ["claude", "-p", prompt, "--output-format", "stream-json", "--verbose", "--setting-sources", "project",
             "--strict-mcp-config", "--permission-mode", "acceptEdits", "--allowedTools", TOOLS],
            cwd=work, capture_output=True, text=True, timeout=900)
        skills, answer, error = [], "", proc.returncode != 0
        for line in proc.stdout.splitlines():
            event = json.loads(line)
            if event.get("type") == "assistant":
                skills += [c["input"].get("skill") for c in event["message"]["content"]
                           if c.get("type") == "tool_use" and c.get("name") == "Skill"]
            if event.get("type") == "result":
                answer, error = event.get("result", ""), error or event.get("is_error", False)
        turns.append(dict(prompt=prompt, skills=skills, answer=answer, error=error))
    (out / name / "turns.json").write_text(json.dumps(turns, ensure_ascii=False, indent=1), "utf-8")
    print(name, [t["skills"] for t in turns], "ERROR" if any(t["error"] for t in turns) else "", flush=True)


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]).resolve()
    chosen = [s for s in S if not sys.argv[2:] or s["id"] in sys.argv[2:]]
    jobs = [(s, True) for s in chosen] + [(s, False) for s in chosen if s["baseline"]]
    with concurrent.futures.ThreadPoolExecutor(6) as pool:
        for future in [pool.submit(run, s, out, w) for s, w in jobs]:
            future.result()
