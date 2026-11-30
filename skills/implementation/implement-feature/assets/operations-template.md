# Operational requirements · [story id] · [story title]

What the change needs outside the code. Complete it during intake and check it against
the diff in the full-branch review. Never write secret values: name the secret and its
purpose only.

## How the repository deploys today

[One short paragraph: where it runs, what triggers a deployment, which checks decide
that it worked, and what is installed by hand on the target. Cite the guide.]

## Requirements

| # | Requirement | Applies to | Who | When | How to check |
| --- | --- | --- | --- | --- | --- |
| 1 | [Setting, secret, installed file, migration order, health check, port or job] | [Server or environment] | [User / Administrator / CI] | [Before merge / After merge] | [Command or observable result] |

## Impact on the current deployment

| Behavior that changes | Effect on the existing deployment | Mitigation |
| --- | --- | --- |
| [For example an endpoint now answers 401] | [For example the readiness check fails] | [Change made in this story, or step for the user] |

## Recovery

[What state a failed deployment leaves, what blocks the next deployment, and who may
unblock it. Link the guide; do not copy it.]
