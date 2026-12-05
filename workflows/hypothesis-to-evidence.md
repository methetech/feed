# Hypothesis to evidence

**Family:** Workflow
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Use this workflow to diagnose bugs, regressions, and system failures systematically — looping back cleanly when a hypothesis is falsified instead of patching blindly.

## Flow

```text
CAPTURE_SYMPTOM -> FORM_COMPETING_HYPOTHESES -> DISCRIMINATING_CHECK -> EVALUATE_EVIDENCE
                               ^                                               |
                               +--------- (falsified / inconclusive) ----------+
                                                                               |
                                                             (confirmed cause) v
                                            MINIMAL_FIX -> VERIFY_FULL_RECOVERY
```

## 1. CAPTURE_SYMPTOM

Record the exact observable failure signature, target version/environment, recent changes, and protected invariants. Classify the failure category (`connectivity`, `permission`, `conflict`, `schema`, `stale state`, `implementation defect`) before retrying anything.

## 2. FORM_COMPETING_HYPOTHESES

List at least two plausible explanations (unless the root cause is already directly proven by a deterministic trace). Explicitly separate:

- independent co-occurring faults;
- shared common-cause root dependencies;
- proven causal cascades.

## 3. DISCRIMINATING_CHECK

Choose the smallest bounded, read-only (or explicitly authorized) observation or experiment where competing hypotheses predict **different** results. Note any probe side effects and respect permission limits.

## 4. EVALUATE_EVIDENCE

Compare observed output against predictions:

- **Falsified:** Record what the failed hypothesis rules out (negative knowledge) and loop back with updated hypotheses.
- **Inconclusive:** Note measurement resolution or confounders and refine the check rather than guessing.
- **Confirmed:** Proceed to minimal fix while keeping any unexplained residuals visible.

## 5. MINIMAL_FIX

Apply the smallest coherent root-cause fix without suppressing errors, weakening tests, or altering unrelated files.

## 6. VERIFY_FULL_RECOVERY

Verify more than "symptom disappeared":

- failing trigger now passes;
- negative and boundary cases still fail closed;
- protected pre-existing invariants did not regress;
- downstream stale state is reconciled and any temporary workaround (recovery debt) is removed or explicitly tracked.

## Stop conditions

Stop and report the current evidence state when discriminating requires unauthorized production access, destructive probes, or an unavailable dependency.
