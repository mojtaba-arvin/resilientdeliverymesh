# Product Discovery Plan

**Status: discovery requirements only.** No product implementation, architecture, deployment, telemetry collection, or payment-path behavior is authorized. All hypotheses remain unvalidated.

## Discovery objective

Determine whether a specific class of high-traffic digital-product journeys has a material deep-link or redirect reliability problem that existing customer infrastructure does not adequately solve—and whether a safe, privacy-preserving product boundary can address it.

The objective is not to validate the repository's existence or the candidate name. It is to obtain evidence for a product go/no-go decision.

## Hypotheses to test

| Hypothesis | Evidence needed | Status |
|---|---|---|
| A defined customer segment experiences recurring deep-link or redirect failures. | Named design partner, observed journey, representative failure evidence, and measured baseline. | OPEN |
| Failure patterns vary meaningfully by network, approximate location, device, app version, or other permitted context. | Permissioned, minimized, representative data and a documented analysis method. | OPEN |
| Existing analytics, CDN/proxy, identity, and payment-provider tools do not fully address the selected problem. | Customer workflow mapping and a documented comparison against the tools already deployed. | OPEN |
| A narrow, customer-approved fallback policy can improve an outcome without creating duplicate side effects or unsafe loops. | Threat model, idempotency/state contract, rollback, controlled test, and independent review. | OPEN |
| The resulting value justifies the privacy, integration, operational, and support burden. | Customer-confirmed outcome, willingness-to-pay evidence, and a cost/benefit model. | OPEN |

## Research sequence

### 1. Select the first customer and journey

- Identify a high-traffic digital-product design partner.
- Name the accountable product owner, buyer, operator, and journey owner.
- Select one specific deep-link or redirect journey, such as sign-in, checkout, or a payment-provider return.
- Record the current workflow, failure symptoms, customer-owned controls, and escalation process.
- Do not generalize from a single customer or journey.

### 2. Establish failure evidence and baseline

- Define the journey start/end events and what counts as success, failure, timeout, or abandonment.
- Determine which existing analytics and infrastructure can provide the evidence.
- Record sampling, missing data, measurement windows, attribution limits, and confidence.
- Establish baseline success, latency, failure distribution, and adverse-impact measures before proposing intervention.
- Use only customer-approved and permissioned data.

### 3. Validate privacy and data rights

- Inventory every proposed telemetry field and justify its necessity.
- Establish lawful basis, meaningful consent/transparency, location precision limits, minimization, access, tenant isolation, retention/deletion, and data residency.
- Exclude credentials, payment secrets, unrelated browsing activity, and unnecessary personal identifiers.
- Confirm whether data may be processed by third parties and under what terms.
- Do not collect real telemetry while these gates remain OPEN.

### 4. Validate the product boundary

- Compare the observed problem with existing CDN, proxy, application analytics, identity, payment, and customer-built capabilities.
- Determine whether the need is observability, diagnosis, policy evaluation, or another category.
- Confirm that the proposed scope does not duplicate durable file/data transfer, resumability, integrity, offline queues, or transfer retries.
- Leave the product form OPEN until evidence supports a choice.

### 5. Validate fallback safety

For any selected journey that could affect checkout or payment, establish:

- Which operations are idempotent and which must never be replayed automatically.
- How duplicate side effects and redirect/fallback loops are prevented.
- How application and payment state are preserved and reconciled.
- Explicit fail-open/fail-closed behavior.
- Deterministic rollback, auditability, operator visibility, and human override.
- Independent security and payment-flow review.

No production traffic or payment-path behavior may be used for discovery experiments without explicit customer approval and completed safety review.

### 6. Define evaluation and commercial evidence

- Agree on success metrics, adverse-impact thresholds, sample sizes, and measurement windows.
- Compare against a documented baseline and customer alternatives.
- Record false positives, false negatives, fallback activation, rollback, and unintended outcomes.
- Establish willingness-to-pay and operating-cost evidence.
- Keep claims limited to what the evidence supports.

## Interview and workshop questions

1. Which deep-link or redirect journey matters most, and why?
2. How often does it fail, how is failure detected, and what is the business/user impact?
3. Which existing analytics, CDN/proxy, identity, or payment-provider controls are used today?
4. Which failures remain unresolved after those controls?
5. What telemetry is already collected, under what consent and retention terms?
6. Which fields are truly necessary to understand the failure?
7. Which fallback actions are safe, and which actions must never be retried?
8. Who owns the decision to activate, disable, or roll back a fallback?
9. What evidence would convince the customer that an intervention helped without increasing risk?
10. What would make the customer decline the product even if it reduced failures?

## Required discovery artifacts

- Named design partner and accountable owners.
- One validated journey map and current-state workflow.
- Permissioned failure evidence and baseline methodology.
- Data inventory, privacy/consent review, and source-rights record.
- Product-boundary and non-overlap assessment.
- Fallback safety and rollback review, if applicable.
- Reproducible evaluation plan with acceptance and adverse-impact thresholds.
- Commercial/distribution hypothesis and customer feedback.
- Explicit go/no-go decision with evidence links.

## Exit criteria

The DEFER decision may be reconsidered only when the required artifacts are inspectable, the product owner and design partner are named, the first journey and product boundary are validated, data use is approved, safety controls are independently reviewed, and measurable acceptance thresholds are agreed.

A completed interview, repository CI run, draft document, or unpermissioned dataset is not sufficient evidence by itself.
