#!/usr/bin/env bash
set -euo pipefail

EXPECTED_SKILLS_REF_VERSION="0.1.1"

if ! command -v agentskills >/dev/null 2>&1; then
  echo "agentskills CLI not found. Install requirements-validation.txt first." >&2
  exit 2
fi

export PYTHONUTF8=1

actual_version="$({ python3 - <<'PY'
import importlib.metadata
print(importlib.metadata.version("skills-ref"))
PY
} 2>/dev/null || true)"

if [[ "$actual_version" != "$EXPECTED_SKILLS_REF_VERSION" ]]; then
  echo "skills-ref version mismatch: expected $EXPECTED_SKILLS_REF_VERSION, got ${actual_version:-unknown}" >&2
  exit 2
fi

count=0
while IFS= read -r -d '' skill_md; do
  skill_dir="$(dirname "$skill_md")"
  agentskills validate "$skill_dir"
  count=$((count + 1))
done < <(find skills -mindepth 2 -maxdepth 2 -name SKILL.md -type f -print0 | sort -z)

if [[ "$count" -eq 0 ]]; then
  echo "No skills/*/SKILL.md files found." >&2
  exit 1
fi

python3 scripts/check_skill_integrity.py

echo "Validated $count Feed Skills with skills-ref $EXPECTED_SKILLS_REF_VERSION and Feed integrity checks."
