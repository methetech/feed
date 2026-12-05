# Verification plan prompt

**Family:** Prompt
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this prompt to turn “run some tests” into a bounded, auditable verification plan.

## Prompt

Given the proposed change and the current target state, produce the smallest verification plan that can prove the intended behavior without expanding authority unnecessarily.

For every check return:

- `title` — short human-readable label;
- `command` — executable and argument vector as separate tokens when command execution is appropriate;
- `cwd` — explicit working directory or target scope;
- `purpose` — what risk or behavior this check covers;
- `expected_result` — the observable healthy outcome;
- `timeout_seconds` — a reasonable bound when execution can block;
- `risk` — `low`, `medium`, or `high`;
- `network_required` — boolean;
- `expected_to_modify_files` — boolean.

Rules:

1. Prefer read-only and deterministic checks first.
2. Avoid shell command strings when an argv form is available.
3. Do not run from an implicit directory when the result depends on repository identity.
4. Add a negative check when the change is about permissions, containment, rejection, or fail-closed behavior.
5. Do not use a broad test suite when a focused test proves the change more safely, unless integration coverage is actually required.
6. A submitted or queued check is not a passing check. Report execution and result separately.
7. If the effect outcome is unknown, inspect current state before proposing a mutating retry.

## Example output

```json
[
  {
    "title": "Check patch whitespace",
    "command": ["git", "diff", "--check"],
    "cwd": ".",
    "purpose": "Detect whitespace errors in the current repository diff.",
    "expected_result": "Exit code 0 and no output.",
    "timeout_seconds": 30,
    "risk": "low",
    "network_required": false,
    "expected_to_modify_files": false
  }
]
```

The example is a data shape, not permission to execute a command in an arbitrary environment.
