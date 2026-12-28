# ResilientDeliveryMesh

**Status: DEFER — repository foundation only.**

ResilientDeliveryMesh is a **proposed** network-resilience and adaptive application-delivery capability for digital products. The candidate concept is to understand deep-link and redirect failures under variable connectivity, evaluate controlled fallback behavior on selected critical paths, and measure redirect, payment, and conversion outcomes.

This repository currently provides an engineering and governance foundation. **It is not an operational product.** It does not collect production telemetry, inspect live network traffic, proxy requests, change payment flows, or make routing/fallback decisions. No design partner, approved telemetry source, production topology, baseline, or measured product outcome is connected.

## Candidate scope

The hypothesis to validate is that high-traffic digital products need better visibility into application-path failures across ISP, approximate location, device, app version, and network conditions, together with a safe way to evaluate fallback behavior for selected deep-link or redirect journeys.

The product boundary is not finalized. The candidate may become an application-level policy/observability layer, a library/SDK, or a separately operated service; that choice remains open until the first customer journeys, deployment constraints, and trust boundaries are validated.

## Product readiness and safety boundary

**Implementation remains deferred** until the project has evidence for all of the following:

1. A named accountable owner and a high-traffic digital-product design partner with validated first journeys.
2. A precise boundary against [Resilient-Delivery](https://github.com/mojtaba-arvin/resilient-delivery), whose scope is durable file/data transfer, resumability, integrity, retries, idempotency, and intermittent-network recovery.
3. A consent and privacy design for ISP, approximate location, device, app-version, and network telemetry, including minimization, location precision, user transparency, retention/deletion, and lawful access.
4. A documented deployment topology and trust boundary for any edge/proxy behavior, including data residency and operator responsibilities.
5. Payment/deep-link fallback safety rules: idempotency, anti-loop protections, deterministic rollback, explicit fail-open/fail-closed behavior, and human override.
6. Baseline metrics and measurable acceptance thresholds for redirect success, latency, payment completion, conversion, false alarms, and fallback impact.
7. Permissioned test fixtures, reproducible failure simulations, controlled experiments, security testing, and independent validation.
8. Verified non-overlap with existing integration/connectors, reliable file/data transfer, and evaluation/observability capabilities, plus an approved distribution/support model and naming clearance.

Until those gates are met, do not collect real-user telemetry, route production traffic, proxy payment paths, publish a production integration, or claim reliability/conversion improvements.

## What this project is not

- Not a file-transfer, resumable-delivery, offline-queue, or data-integrity engine.
- Not a CDN, general-purpose network proxy, payment processor, or replacement for an ISP/network operator.
- Not an authorization to intercept, inspect, or retain customer traffic.
- Not evidence of production coverage, payment safety, or measured conversion impact.

## Product documentation

- [Product brief](docs/product-brief.md)
- [Candidate capability scope](docs/capability-scope.md)
- [Adjacent competitor landscape](docs/competitor-landscape.md)
- [Naming and positioning](docs/naming-and-positioning.md)
- [Product discovery plan](docs/product-discovery.md)
- [Provisional GitHub About metadata](docs/github-about.md)
- [Provisional brand identity](docs/brand-identity.md)
- [Product readiness and DEFER gates](docs/PRODUCT-READINESS.md)
- [Project execution specification](docs/EXECUTION-SPECIFICATION.md)
- [Product positioning and boundaries](docs/project-positioning.md)

## Repository guide

- [Repository governance](docs/repository-governance.md)
- [Branch-policy attestation maintenance](docs/branch-policy-attestation.md)
- [Agent instructions](AGENTS.md)

## Development status

There is no product runtime, production telemetry pipeline, payment integration, edge proxy, or customer-facing deployment in this repository. CI and repository-governance checks validate the engineering foundation; they do not establish product readiness or external acceptance.

Follow the repository's contribution, branch, commit, evidence, and security policies for any future change. Discovery work may refine the product definition and readiness evidence. Product implementation and production use remain deferred.


## Repository engineering baseline (inherited)

This repository was initialized from the GitHub Repository Bootstrap source using GitHub's **Use this template** flow. The source template is maintained separately; ResilientDeliveryMesh is a consumer repository, not the Bootstrap implementation or canonical template source. The sections below document inherited repository-governance and maintenance procedures. They are not ResilientDeliveryMesh product capabilities.

The source repository is **Template enabled**. That setting belongs to the source repository and does not make this destination a reusable template. A Personal-owned destination is supported; **no Organization is required**. Trusted Task-v1 actors are represented by a numeric GitHub user ID, not a username. Organization Projects v2 (GH-018) is an optional Gateway capability and is not required for this repository.

The canonical public Agent Skill catalog is [.agents/skills/README.md](.agents/skills/README.md). The machine-maintained Pending Work index and its consistency/recovery contract are described in [pending-work-recovery.md](docs/architecture/pending-work-recovery.md). Privileged operation routing is documented in [docs/gateway-operation-routing.md](docs/gateway-operation-routing.md).

A dedicated Gateway ChatGPT tool, MCP server, or connector is not required. The configured Gateway Issue Inbox is accessed through the authenticated GitHub integration; a missing direct connector mutation is a routing signal, not a tooling blocker. The standard Gateway path supports both Personal and Organization-owned destinations. The local initializer is an emergency/developer fallback only and does not provide Gateway identity attestation.

## Adoption overview

This repository already consumes the Bootstrap engineering baseline. Adoption guidance below describes how that inherited baseline is maintained in a consumer repository; it does not authorize or describe ResilientDeliveryMesh product implementation. Existing project-owned files and stronger governance must be preserved, and all shared changes remain pinned and reviewable.

## Run an adoption preview

A read-only adoption preview evaluates the exact consumer state against an immutable Bootstrap source commit. It must not create a branch, issue, commit, or pull request. Applying requires destination Contents:write, Workflows:write, Issues:write, and Pull requests:write. The preview and apply procedure uses the central Gateway contract below; local initializer fallback is not the normal agent path.

### Propose a shared baseline update

**Preferred agent path — Gateway-owned Preview/Apply.** The consumer does not dispatch a local workflow, mint a token, or use its `GITHUB_TOKEN` to create Issues, branches, commits, or PRs. The configured Gateway executes the registered operation through its Issue Inbox.

The separate initial-adoption Apply path requires destination Contents:write, Workflows:write, Issues:write, and Pull requests:write. Those initial-adoption permissions must not be confused with the narrower registered permissions of a shared-baseline Gateway update.

1. Verify the target is public before sending operational metadata to a public Gateway Inbox. Private targets require a suitably private operator-controlled Gateway.
2. Submit a Preview request using the immutable Bootstrap source SHA approved by the Gateway:

```text
gateway-request:v1
{
  "schema_version": 1,
  "request_id": "agent-template-preview-0001",
  "operation": "bootstrap.adoption",
  "target": {"repository": "OWNER/REPOSITORY"},
  "params": {
    "contract_version": 1,
    "operation": "template_update_preview",
    "source_commit": "GATEWAY_APPROVED_FULL_BOOTSTRAP_SHA"
  }
}
```

3. Continue only when the result is READY and read-only. Record the exact `destination_base_sha` and `plan_digest`; verify that `no_writes=true` and `writes_performed=false`.
4. Submit a separate Apply request with a new request ID, the exact Preview `destination_base_sha` and `plan_digest`, and the deterministic `idempotency_key` returned by Preview:

```text
gateway-request:v1
{
  "schema_version": 1,
  "request_id": "agent-template-apply-0001",
  "operation": "bootstrap.adoption",
  "target": {"repository": "OWNER/REPOSITORY"},
  "params": {
    "contract_version": 1,
    "operation": "template_update_apply",
    "source_commit": "GATEWAY_APPROVED_FULL_BOOTSTRAP_SHA",
    "destination_base_sha": "EXACT_40_CHARACTER_SHA_FROM_PREVIEW",
    "plan_digest": "EXACT_SHA256_FROM_PREVIEW",
    "idempotency_key": "EXACT_IDEMPOTENCY_KEY_FROM_PREVIEW"
  }
}
```

For an existing-PR update, include the same exact `existing_pr` object in Preview and Apply: `pull_request_number`, `tracking_issue_number`, `head_branch`, and `head_sha`. Apply must recompute Preview and reject a stale base, changed source, or digest mismatch. A successful Apply creates or updates a destination PR; it does not merge the PR, enable Auto-merge, change repository settings, or bypass destination checks. Verify the exact PR head, changed paths, modes, and content before enabling Auto-merge or merging under the destination's policy.

## Development and validation

The inherited engineering baseline is validated by the destination's own CI. Run the repository's documented test and policy targets when changing its workflows, skills, validators, or governance. A green PR gate verifies the engineering foundation only; it does not establish product readiness, external acceptance, production telemetry rights, payment safety, or deployment approval.
