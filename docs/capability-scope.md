# ResilientDeliveryMesh Capability Scope

**Status: proposed capabilities only — none are implemented or verified. Product readiness remains DEFERRED.**

## Candidate capability register

| Capability area | Candidate scope | Evidence required before implementation |
|---|---|---|
| Network/application-path telemetry | Collect only approved, minimized context such as ISP, coarse location, device/app version, network condition, and selected journey outcome. | Lawful basis, meaningful consent, privacy review, precision limits, data minimization, tenant isolation, retention/deletion, and permissioned fixtures. |
| Deep-link and redirect observation | Identify selected deep-link/redirect attempts and their outcomes across an explicitly defined journey. | Named design partner, validated first journey, event semantics, coverage limits, baseline, and independent validation. |
| Failure detection and classification | Classify candidate failure modes using observable evidence without claiming root cause when evidence is insufficient. | Representative failure samples, false-positive/negative analysis, reproducibility, confidence/abstention rules, and security review. |
| Controlled fallback evaluation | Evaluate whether a customer-approved fallback policy is safe for a narrowly selected journey. | Explicit idempotency, anti-loop protections, state preservation, fail-open/fail-closed behavior, rollback, human override, and independent payment/security review. |
| Outcome measurement | Compare journey success, latency, and other approved outcomes before and after a controlled change. | Baseline, attribution method, sample size, measurement window, adverse-impact thresholds, and customer approval. |

## Explicit exclusions

The current concept does not include or authorize:

- A global CDN, network operator, or general-purpose edge network.
- A general-purpose reverse proxy or replacement for Cloudflare, Envoy, NGINX, or customer-owned routing infrastructure.
- Payment processing, payment authorization, settlement, or ownership of payment state.
- Automatic retries of non-idempotent payment or checkout operations.
- Durable file/data transfer, resumability, integrity verification, offline queues, transfer retries, or idempotent file delivery.
- Unconsented or production telemetry collection.
- Production traffic routing, live payment-path proxying, or deployment.
- A particular SDK, library, proxy, edge component, hosted service, or architecture.

The boundary with existing reliable file/data transfer capabilities is a required non-overlap gate, not a feature comparison that has already been completed.

## Safety invariants for future review

No fallback or traffic-affecting behavior may be considered ready until all relevant items are specified, independently reviewed, and tested:

1. Request and transaction idempotency semantics, including what can and cannot be retried.
2. Protection against redirect/fallback loops and repeated side effects.
3. Preservation and reconciliation of application/payment state.
4. Explicit fail-open or fail-closed behavior for each selected journey.
5. Deterministic rollback and a verified stop mechanism.
6. Audit trail, operator visibility, human override, and incident ownership.
7. Customer-approved security, privacy, and payment-flow review.

These are not implemented controls or a claim that the product is safe.

## Data minimization boundary

Any future telemetry proposal must justify each field and its precision. Approximate location must not become precise location by default. Personal identifiers, credentials, payment data, full URLs containing secrets, and unrelated browsing activity are out of scope unless a separately approved lawful and privacy-reviewed purpose is established.

No real user or payment data belongs in this public repository. Use synthetic fixtures only until a controlled data process is approved.

## Product and implementation decisions still OPEN

- First user journey and target customer.
- Product category and product form.
- Telemetry source, lawful basis, consent UX, and retention.
- Deployment topology and trust boundaries.
- Relationship to customer CDN/proxy/identity/payment systems.
- Fallback policy ownership and operator responsibilities.
- Baselines, acceptance thresholds, and evaluation methodology.
- Distribution, support, pricing, and product naming clearance.

## Go/no-go rule

The product remains **NO-GO for implementation and production use** until the readiness evidence is complete and an accountable owner records an explicit decision. Documentation, repository CI, or a proposed capability list does not satisfy these gates.
