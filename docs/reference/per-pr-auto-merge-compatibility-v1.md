# Per-PR Auto-merge Compatibility Contract v1

**Status:** pending post-update qualification. Do not use this contract until the Bootstrap Template Update PR is merged and a fresh GH-022 qualification succeeds against the resulting consumer Gateway pin.

**Scope:** enable Auto-merge on one already validated pull request. This contract does not authorize merging a PR or changing repository settings.

## Why this contract exists

The repository uses the registered Gateway GH-004 `graphql.request` operation for the narrowly scoped GitHub GraphQL mutation `enablePullRequestAutoMerge`. This contract supplements the pinned Gateway Skill only for that exact mutation and only after the post-update consumer pin and target App installation have been independently qualified.

This is not general authorization to use GraphQL mutations. No other GraphQL mutation is covered.

## Exact compatibility evidence

- Configured Gateway repository: `mojtaba-arvin/github-agent-gateway`, repository ID `1485549376`, App ID `6081322`, public visibility.
- Consumer Gateway Skill pin proposed by Bootstrap v1.2.3: `0.8.3`, immutable ref `e2735e19014b2be88633d346fc465056b153a3f2`.
- Deployed Gateway runtime that completed the Bootstrap Template Update Apply: `0.8.4`, immutable SHA `9eb3e355b372d467144cf9bf945a2851193b583b`.
- Registered runtime operation: `graphql.request`, capability GH-004.
- Target: `mojtaba-arvin/resilientdeliverymesh`, repository ID `1511054022`, repository node ID `R_kgDOWhDaxg`.
- The earlier GH-022 qualification was performed against the pre-update consumer pin `0.3.3`. It is not evidence for the proposed `0.8.3` pin. A fresh qualification after the Template Update merge is mandatory.

## Preconditions

Before each request:

1. Verify the configured Gateway repository, immutable deployed SHA, App ID, public visibility, pinned Skill ref/version, and exact target repository identity.
2. After the Template Update PR is merged, run GH-022 for the exact target and resulting consumer pin. Require `GATEWAY_INSTANCE_QUALIFIED` with `metadata:read` and `pull_requests:write`.
3. Read the exact PR from GitHub. Require the exact PR number, node ID, head branch, head SHA, base branch `main`, and state `OPEN`.
4. Independently read repository settings. Require `allow_auto_merge=true` and preserve the target-specific `delete_branch_on_merge=false` value.
5. Require all checks on the exact head SHA to be successful, the PR to be mergeable, no outstanding review requirement, and no merge-queue requirement.
6. Confirm the selected method is supported by repository settings and branch policy. This repository uses `SQUASH` for this PR.
7. Do not proceed if the head SHA changes between preflight and mutation.

## The only authorized GraphQL mutation

Use GH-004 `graphql.request` with the exact target and the following mutation. The Gateway executor requires a `repositoryId` variable matching the target repository's GraphQL node ID; it is passed as the mutation's `clientMutationId`. The unique Gateway `request_id` remains the request-level correlation identifier.

```graphql
mutation EnablePullRequestAutoMerge(
  $repositoryId: String!,
  $pullRequestId: ID!,
  $mergeMethod: PullRequestMergeMethod!,
  $expectedHeadOid: GitObjectID!
) {
  enablePullRequestAutoMerge(input: {
    pullRequestId: $pullRequestId,
    mergeMethod: $mergeMethod,
    expectedHeadOid: $expectedHeadOid,
    clientMutationId: $repositoryId
  }) {
    clientMutationId
    pullRequest {
      id
      number
      state
      autoMergeRequest {
        mergeMethod
        enabledAt
      }
    }
  }
}
```

The request must set:

- `permissions`: `{"metadata":"read","pull_requests":"write"}`
- `variables.repositoryId`: the exact target repository node ID.
- `variables.pullRequestId`: the exact PR node ID read during preflight.
- `variables.mergeMethod`: `SQUASH`.
- `variables.expectedHeadOid`: the exact full lowercase 40-character PR head SHA.

The mutation may only enable Auto-merge on that exact PR. Do not add `mergePullRequest`, `enqueuePullRequest`, `disablePullRequestAutoMerge`, repository settings updates, review changes, or any other mutation.

## Required postconditions

Require all of the following:

1. A terminal `gateway-result:v1` for the exact request ID, with `status=ok`, capability GH-004, operation `graphql.request`, and the exact target repository.
2. The returned PR ID and number match the requested PR, its state remains `OPEN`, and `autoMergeRequest.mergeMethod=SQUASH`.
3. Independent GitHub read-back of the exact PR shows a non-null `auto_merge` object and the same head SHA.
4. Repository metadata confirms that `allow_auto_merge` remains true and `delete_branch_on_merge` remains false; no merge methods, rulesets, branch protections, required checks, review requirements, or merge-queue settings changed.
5. The PR is left for GitHub Auto-merge to merge only after its required checks and protections remain satisfied. Never invoke a direct merge to simulate Auto-merge.

## Failure handling

Missing post-update GH-022 permission, unknown deployed SHA, stale head, missing repository node ID, GraphQL errors, incomplete result, or unavailable independent read-back blocks the operation. Do not fall back to a PAT, direct GraphQL/API call, local CLI, direct merge, or weakened protection. Re-read exact state and create a fresh request only after the cause is understood.

## References

- [Gateway API contract at the verified deployed SHA](https://github.com/mojtaba-arvin/github-agent-gateway/blob/9eb3e355b372d467144cf9bf945a2851193b583b/gateway/api_contract.py)
- [Gateway API executor at the verified deployed SHA](https://github.com/mojtaba-arvin/github-agent-gateway/blob/9eb3e355b372d467144cf9bf945a2851193b583b/gateway/api_executor.py)
- [Pinned Gateway Skill proposed by Bootstrap v1.2.3](https://github.com/mojtaba-arvin/github-agent-gateway/blob/e2735e19014b2be88633d346fc465056b153a3f2/skills/github-agent-gateway/SKILL.md)
- [GitHub GraphQL pull request mutations](https://docs.github.com/en/graphql/reference/pulls#enablepullrequestautomerge)
