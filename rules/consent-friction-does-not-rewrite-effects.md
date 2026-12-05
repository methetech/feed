# Consent friction does not rewrite effects

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Approval modes, confirmation prompts, UI friction, trusted-user presets, and similar consent policy may change **when additional approval is required**. They must not change the factual description of what a capability can do.

**Effect metadata describes behavior. Consent policy decides whether that behavior may proceed. Keep those facts separate.**

## Classify effects from behavior

Properties such as read-only versus mutating, destructive versus non-destructive, local versus external, replay-safe versus non-replay-safe, and idempotent versus non-idempotent should be derived from the operation's real behavior and contract.

Do not compute those properties from the currently selected approval mode.

A low-friction mode cannot make a write become read-only. A strict mode cannot make a read become a write. Presentation policy and behavioral semantics answer different questions.

## Friction may narrow permission, never falsify metadata

A consent policy may legitimately:

- require confirmation for a capability that is otherwise read-only;
- require stronger approval for destructive or externally visible effects;
- deny an effect in a particular session or target;
- require re-approval when preconditions change;
- reduce prompts for effects already covered by an explicit policy grant.

Those choices must not be implemented by lying about the capability's effect classification.

If a client, agent, or policy engine consumes effect annotations, it should see truthful metadata independent of how much UI friction is configured.

## Replay semantics are factual too

Prompt frequency does not determine whether an operation is safe to retry.

Changing from strict approval to a low-friction mode must not convert a non-idempotent operation into an idempotent one, enable blind replay after an unknown outcome, or erase the need for reconciliation.

Likewise, asking for confirmation every time does not make an unsafe replay safe.

## Availability is not approval

Enabling a tool, showing it in a catalog, connecting its runtime, or reducing confirmation friction can make a capability easier to reach. None of those changes proves authority for a specific target and effect.

Target-owning policy, current preconditions, and any required downstream authority still apply at the effect boundary.

## Bind consent to the reviewed effect

When consent is required, bind it to the operation and state the user or policy actually reviewed.

If meaningful effect semantics, target identity, arguments, or target preconditions change after approval, do not reuse the old approval merely because the new request would otherwise qualify for the same UI friction tier.

The reusable invariant is that **consent follows the effect contract; the effect contract does not mutate to fit the consent experience.**

## Preserve truthful previews and diagnostics

Static previews, descriptors, policy explanations, and diagnostics may help a caller understand an operation before invoking it. Their effect descriptions should match the runtime contract.

Do not present a softened preview in low-friction mode or an exaggerated effect class in strict mode merely to manipulate confirmation behavior.

If observed runtime behavior conflicts with declared metadata, treat the mismatch as a contract defect and fail closed where the metadata is security-relevant.

## Review test

For any capability with configurable approval friction, verify:

1. Does the same operation keep the same factual effect class across approval modes?
2. Does replay/idempotency metadata remain stable across approval modes?
3. Can stricter policy add a consent requirement without changing effect metadata?
4. Can lower-friction policy remove a prompt without manufacturing target authority?
5. Does changed target state invalidate approval when the reviewed precondition no longer holds?
6. Do previews, descriptors, and runtime behavior agree about material effects?

If changing a UI or approval preset changes the answer to “what does this operation actually do?”, policy and semantics have been improperly coupled.

## Non-goals

This rule does not prescribe a particular approval UI, prompt frequency, risk score, product tier, policy table, tool annotation format, or internal execution-policy implementation.

The public practice is limited to preserving truthful effect and replay semantics while consent policy independently decides whether the effect may proceed.
