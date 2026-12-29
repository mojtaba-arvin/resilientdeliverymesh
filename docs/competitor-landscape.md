# Adjacent Product and Competitor Landscape

**Research status: preliminary desk research, 2026-12-28.** This is not a complete market map, pricing study, feature benchmark, or proof of a competitive gap. The product boundary remains OPEN and implementation remains DEFERRED.

## Why these comparators matter

The current concept touches application delivery, health-aware routing, failover, retries, and journey reliability. Cloudflare, Envoy, and NGINX are therefore relevant adjacent infrastructure comparators. They are not necessarily direct competitors to a future application-path product; the exact product layer and first use case have not been selected.

## First-party comparison

| Comparator | Documented capabilities relevant to this concept | Implication for discovery |
|---|---|---|
| **Cloudflare Load Balancing** | Health monitors and pool health influence traffic steering. Standard policies include failover and random steering; adaptive routing includes selected zero-downtime failover and cross-pool failover. Dynamic steering can use measured round-trip-time profiles. | A broad claim of network failover, health-aware routing, or adaptive traffic steering would overlap with established edge infrastructure. Discovery must identify a specific application-journey problem and determine whether customers can solve it with existing Cloudflare configuration. |
| **Envoy Proxy** | Supports active health checking, passive health/outlier detection, cluster load balancing, and configurable HTTP retry policies. | A generic proxy, health-check, or retry engine would be a weak and potentially duplicative boundary. Determine whether application context and customer-owned journey outcomes add a distinct, validated requirement. |
| **NGINX / NGINX Plus** | NGINX documents HTTP load-balancing methods such as round-robin, least-connected, and IP-hash, plus passive health checks. NGINX Plus documents additional active health-check and application load-balancing capabilities. | A generic reverse proxy or HTTP load balancer is not a defensible product definition. Compare any proposed fallback behavior with existing NGINX and NGINX Plus capabilities. |

## Candidate differentiation hypothesis — unvalidated

A possible future distinction is an application-path view of deep-link and redirect journeys, connecting approved network/application context to journey outcomes and evaluating customer-owned fallback policies. That could be a policy/measurement layer used with existing infrastructure rather than a replacement proxy or CDN.

This is only a hypothesis. The sources above already document substantial health-aware routing, failover, load-balancing, and retry functionality. No evidence currently establishes that the proposed application-path view is missing from these products, customer analytics, identity/payment providers, or in-house systems.

## Questions that must be answered

1. Which exact first journey fails, for which users, and with what measurable frequency and impact?
2. Which current customer systems already observe or resolve the failure?
3. Is the missing capability observability, diagnosis, policy evaluation, or a controlled fallback—or is the problem already solved by existing infrastructure?
4. Which layer can act without duplicating CDN, proxy, identity, payment, or app behavior?
5. What telemetry is necessary and proportionate, and can it be collected with meaningful consent?
6. What is safe to retry, redirect, or fail over? Which actions must never be replayed automatically?
7. What measurable outcome would justify an additional product and its operating burden?

## Limits of this research

- No hands-on product trial, customer interview, procurement review, pricing comparison, or performance benchmark was performed.
- No feature parity or gap is asserted beyond the first-party documentation linked below.
- No market size, market share, customer count, or commercial advantage is claimed.
- The comparator list is intentionally narrow and must be expanded only after the first customer journey and product layer are established.

## First-party sources

- Cloudflare, [Adaptive routing](https://developers.cloudflare.com/load-balancing/understand-basics/adaptive-routing/) — dynamic conditions, selected zero-downtime failover, and failover across pools.
- Cloudflare, [Standard traffic-steering policies](https://developers.cloudflare.com/load-balancing/understand-basics/traffic-steering/steering-policies/standard-options/) — failover and random steering behavior.
- Cloudflare, [Endpoint and pool health](https://developers.cloudflare.com/load-balancing/understand-basics/health-details/) — health monitors, thresholds, steering, and fallback pools.
- Envoy, [Health checking](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/health_checking.html) — active/passive health checking and outlier detection.
- Envoy, [HTTP router filter](https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/router_filter.html) — route-level retry behavior and retry controls.
- NGINX, [HTTP load balancing](https://nginx.org/en/docs/http/load_balancing.html) — balancing methods and passive health checks.
- NGINX, [HTTP Load Balancing](https://docs.nginx.com/nginx/admin-guide/load-balancer/http-load-balancer/index.html) — NGINX and NGINX Plus capabilities.
