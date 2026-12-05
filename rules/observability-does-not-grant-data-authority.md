# Observability does not grant data authority

**Family:** Rule
**Disclosure class:** `PUBLIC-PRACTICE`
**Maturity:** Draft

Adding an observability component, SDK, dashboard, repository, or telemetry backend does not grant permission to collect, retain, correlate, or upload data.

Observability is a consumer of explicitly authorized evidence. It is not the source of that authorization.

## Define the data contract first

Before implementing collection, state explicitly:

- who owns the source data;
- what exact fields may be observed;
- why they are needed;
- where processing happens;
- whether data may leave the local trust boundary;
- consent or policy basis for collection;
- redaction/minimization rules;
- retention and deletion behavior;
- correlation identifiers and their scope;
- who can read the resulting evidence.

Choosing a logging library or backend before answering these questions reverses the design order.

## Evidence ownership survives transport

Sending local evidence to another process or service does not silently change who owns it or what it may be used for.

A transport contract should carry only the evidence intentionally allowed to cross the boundary. Do not interpret technical reachability as data authority.

## Minimize before export

Prefer producing the smallest useful evidence representation on the side that already has legitimate access to the raw data.

Where practical:

1. select necessary fields;
2. redact or mask sensitive values;
3. bound payload size;
4. remove unrelated context;
5. then cross the trust boundary.

Do not upload raw logs merely because a remote service can perform redaction later.

## Telemetry is not execution authority

Metrics, traces, logs, health signals, and dashboards can inform a decision. They do not by themselves authorize a mutation, retry, failover, access expansion, or destructive recovery action.

Keep observation, recommendation, policy decision, execution, and verification distinct.

## Treat evidence as untrusted input

Provider output, log text, tool output, filenames, labels, and externally supplied metadata can contain malformed or adversarial content. Parse and render them defensively. Do not turn text found in evidence into executable instructions merely because it arrived through an observability channel.

## Retention is part of the interface

Retention should be explicit rather than an accidental property of the chosen backend.

If a consumer needs only aggregate or short-lived evidence, do not retain a richer raw event indefinitely. If correlation is needed, scope identifiers so they do not become an unnecessary cross-context tracking key.

## Synthetic fixtures by default

Use synthetic fixtures for observability tests whenever real user data, credentials, sessions, repositories, or raw logs are not necessary to prove the contract.

## Completion test

Before enabling an observability path, a reviewer should be able to identify the data owner, collection authority, allowed fields, processing location, export boundary, redaction, retention, correlation scope, and reader authority.

If the answer is merely "the telemetry component can access it," the design is not authorized.
