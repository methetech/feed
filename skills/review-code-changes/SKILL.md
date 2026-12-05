---
name: review-code-changes
description: Review a patch, pull request, working-tree diff, or proposed code change for material defects, regressions, trust-boundary mistakes and meaningful verification gaps. Use for review requests and pre-apply or post-change assessment.
license: MIT
---

# Review code changes

Review the requested change, not the entire codebase. The goal is to find actionable defects or meaningful uncertainty with evidence, not to produce a long list of opinions.

## 1. Define the review target

Identify the exact diff, base and target when available, user requirements, affected files and review scope. Distinguish committed changes, uncommitted changes, and a proposed patch. Do not change files or apply the patch merely because the user requested a review.

If a necessary baseline or dependency is unavailable, state the limitation. Do not infer its contents.

## 2. Inspect behavior, not just changed lines

Read the diff first, then follow the smallest relevant surrounding context: callers, contracts, tests, data shape, configuration, or runtime path. Compare before and after behavior against the task and the existing guarantees.

Prioritize defects with a concrete trigger and observable consequence:

- incorrect results, broken control flow, and lost or duplicated effects;
- invalid inputs, error handling, boundary cases, and state transitions;
- unauthorized access, disclosure, unintended external effects, or destructive behavior;
- incompatible callers, public interfaces, data formats, or migration assumptions;
- concurrency, stale state, cancellation, and retries where the changed behavior makes them relevant.

Do not manufacture a security issue from a keyword. Establish a credible path from input or state to the identified consequence. Do not expose unrelated secrets or private data in a finding.

## 3. Verify proportionately

For each material finding, identify a minimal reproduction or targeted check when practical. Check whether existing tests actually cover the changed behavior; a passing unrelated suite is not evidence that the new path is correct.

When checks are authorized and available, prefer focused repeatable tests. Otherwise distinguish a reasoned finding from a reproduced one. Include both positive and applicable negative or boundary behavior, and report checks that could not run.

## 4. Write actionable findings

Order findings by impact and confidence. Each finding should contain:

- affected file and line or hunk, when available;
- specific condition that triggers the problem;
- observed or reasoned impact;
- smallest relevant corrective direction or missing test;
- evidence and any qualification.

A confirmed defect is not the same as a plausible risk or a question. Avoid cosmetic preferences unless the request includes style review or the issue violates an established requirement. Combine duplicate findings with the same root cause.

## 5. Close the review

State whether the review found material issues, what was checked, and what remains unverified. A clean review means no material issue was identified in the reviewed scope; it does not guarantee the absence of bugs.

If the user also requested fixes, address only the authorized findings and verify the resulting change. Otherwise leave the reviewed workspace unchanged.

## Example

A patch changes an import routine to retry failed requests. Inspect the new retry condition, the call that produces the external effect, and the relevant tests. If the effect can succeed before its response is lost, flag the duplicate-effect risk with that exact condition and propose a targeted test. Do not claim reproduction unless a check demonstrated it.
