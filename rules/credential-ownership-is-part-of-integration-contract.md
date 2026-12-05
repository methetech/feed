# Credential ownership is part of the integration contract

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

An integration is not fully described by a provider name and endpoint. Its credential owner, execution plane, consent boundary, and data path are part of the contract.

Do not treat user-supplied credentials, service-managed credentials, and an already-authenticated local session as interchangeable ways to reach the same provider.

## Classify the access mode first

Before implementing or publishing an adapter, identify which security model it uses.

Common classes include:

- **user-supplied / BYOK** — the user provides a credential for the intended integration;
- **managed** — a trusted service owns or brokers the credential on the user's behalf;
- **local session** — work uses a session that already exists on the user's device or local application surface.

A product may support more than one mode for the same provider. Each mode still needs its own explicit boundary.

## Record the responsibility matrix

For each mode, state:

- where execution happens;
- who owns the credential;
- where the credential may be stored;
- which component may read or use it;
- how consent is established;
- what user/content data crosses the boundary;
- how revocation or disconnect works;
- whether the mode requires network, filesystem, browser, or local-process authority;
- which public contract is shared with callers;
- which implementation remains private or local.

If these differ between modes, do not hide the difference behind one ambiguous connection flag.

## Never silently migrate credential authority

A fallback must not silently change the credential owner or trust boundary.

For example, failure of a user-supplied credential should not automatically authorize a managed credential, and failure of a managed API path should not silently take over a user's local authenticated session.

A mode transition requires the consent and policy appropriate to the destination mode.

## Keep managed secrets out of distributed clients

When a trusted service owns managed credentials or commercially sensitive provider logic, keep them on the trusted side of the distribution boundary. A client should receive only the public interface and the minimum local code needed for its declared responsibility.

Do not rely on repository privacy, import conventions, environment variables, or obfuscation to protect a secret that is bundled into a client artifact.

## Local sessions remain local authority

Possession of a local browser or application session does not make that session a cloud credential. Do not upload, replay, or repurpose local session material outside its declared boundary without explicit consent and a reviewed security design.

## Inventory is not authority

A catalog can describe that a provider/product/surface exists and which mode it supports. Catalog presence must not import private implementations, grant credentials, select a provider automatically, or authorize an effect.

## Completion test

Before calling an integration connection-ready, a reviewer should be able to identify the access mode, execution plane, credential owner, storage/reader boundary, consent path, data crossing, revocation behavior, and authority required for effects.

If the answer changes depending on whether the integration is BYOK, managed, or local-session, those modes need separate contracts.
