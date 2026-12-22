#!/bin/sh
# Copies the Dissect the Bull skills from this clone into an agent's skill folder. No network, no credentials.
set -eu

usage() {
  cat <<'USAGE'
Usage: install.sh --scope project|user [--agent claude|agents|all] [--dir PATH] [--skill NAME] [--uninstall]

  --scope     project (inside --dir) or user (your home folder). Required.
  --agent     claude = .claude/skills (Claude Code)
              agents = .agents/skills (Codex, Gemini CLI, Copilot, Cursor)
              all    = both (default)
  --dir       project folder for --scope project (default: current folder)
  --skill     only this skill; repeat for more (default: all)
  --uninstall remove the skills this installer added
USAGE
}
die() { echo "error: $1" >&2; exit 1; }

scope='' agent=all dir=. names='' uninstall=0
while [ $# -gt 0 ]; do
  case $1 in
    --scope) [ $# -ge 2 ] || die "--scope needs a value"; scope=$2; shift 2 ;;
    --agent) [ $# -ge 2 ] || die "--agent needs a value"; agent=$2; shift 2 ;;
    --dir) [ $# -ge 2 ] || die "--dir needs a value"; dir=$2; shift 2 ;;
    --skill) [ $# -ge 2 ] || die "--skill needs a value"; names="$names $2"; shift 2 ;;
    --uninstall) uninstall=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; die "unknown option: $1" ;;
  esac
done

src=$(CDPATH='' cd -- "$(dirname -- "$0")/../skills" && pwd)
marker=.installed-by-dissect-the-bull

case $scope in
  project) [ -d "$dir" ] || die "folder not found: $dir"; base=$dir ;;
  user) base=${HOME:?HOME is not set} ;;
  *) usage >&2; die "choose --scope project or --scope user" ;;
esac
case $agent in
  claude) folders=.claude ;;
  agents) folders=.agents ;;
  all) folders=".claude .agents" ;;
  *) die "--agent must be claude, agents or all" ;;
esac
if [ -z "$names" ]; then
  for d in "$src"/*/; do d=${d%/}; names="$names ${d##*/}"; done
fi
for n in $names; do [ -f "$src/$n/SKILL.md" ] || die "unknown skill: $n"; done

# Check everything before writing anything, so a conflict leaves no half install.
for f in $folders; do
  for n in $names; do
    t="$base/$f/skills/$n"
    if [ -e "$t" ] && [ ! -f "$t/$marker" ]; then
      [ "$uninstall" = 1 ] || die "$t exists and was not installed by this script. Rename or remove it first."
    fi
  done
done

for f in $folders; do
  for n in $names; do
    t="$base/$f/skills/$n"
    if [ "$uninstall" = 1 ]; then
      if [ -f "$t/$marker" ]; then rm -rf "$t"; echo "removed $t"; fi
    else
      mkdir -p "$base/$f/skills"
      rm -rf "$t"
      cp -R "$src/$n" "$t"
      : > "$t/$marker"
      echo "installed $t"
    fi
  done
done
