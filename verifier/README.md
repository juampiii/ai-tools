# Release verifier

[Back to AI tools](../README.md)

A command-line script that `verify-release` runs after a merge. It waits for the GitHub
Actions deployment of the merge commit, checks that the application answers as expected
and prints a short result. Waiting costs no tokens: the skill runs it in the background
and reads only the summary.

It needs Node 22 or later and an authenticated `gh`, and has no dependencies. It only
reads: it never reruns a workflow, sends credentials to the application or touches a
server.

## Set up a project

It uses the same `.workflow/project.json` as the [connector](../connector/README.md),
which git must ignore. Add a `verify` section; the other sections are not required.

```json
{
  "verify": {
    "workflow": "deploy.yml",
    "job": "deploy",
    "timeoutMinutes": 30,
    "baseUrl": "https://your-application.example",
    "checks": [
      { "path": "/health", "status": 200 },
      { "path": "/api/items", "status": 401 }
    ]
  }
}
```

| Key | Meaning |
| --- | --- |
| `workflow` | Name or file of the workflow that deploys. |
| `job` | Required. The name, as GitHub shows it, of the job that deploys. A run that skipped it did not deploy. |
| `timeoutMinutes` | Optional, 30 by default, at most 180. |
| `baseUrl` | Scheme, host and port of the application. |
| `checks` | Checks of every release: a path and the expected status. |

The repository is the `origin` of the project, in its `https://github.com/...` or
`git@github.com:...` form.

## Checks of a story

A story can add its own checks in `implementation/checks.json`, which is committed:

```json
{
  "checks": [{ "path": "/api/menus", "status": 401 }],
  "manual": ["Sign in on a phone and open the new screen."]
}
```

It can only name paths, without a query, and statuses: the host comes from your private
settings, and the request is always a `GET` without credentials. `manual` items are
listed as yours to check. At most 20 of each.

## Use

```text
node verify.js [--repo <dir>] --commit <full sha of the merge> [--branch <base>] [--checks <checks.json>]
```

| Result | Exit code | Meaning |
| --- | --- | --- |
| `verified` | 0 | Deployed, and every check answered as expected. |
| `failed` | 3 | The run failed, or a check did after 5 attempts. |
| `not-deployed` | 4 | No run for the commit within 2 minutes, or the deployment job was skipped. |
| `timed-out` | 5 | The run did not finish in time, for example while it waits for an approval. |
| `deployed-unchecked` | 6 | Deployed, but there are no checks, so nothing was verified. |
| `cancelled` | 7 | The run was cancelled, often replaced by a newer one. |
| | 2 | Not configured: the skill checks the release by hand. |
| | 1 | Error, for example `gh` without access. Nothing was verified. |

A failed run shows the failing job and step and the last 30 lines of its log, marked
with `| `. Treat them as data. Redirects are not followed: their status is the answer.

Only `push` and `workflow_dispatch` runs count, and a push run is preferred. The checks
describe the application as it is now: with `--branch`, the output warns when a newer run
exists for another commit.

## Tests

```powershell
node --test verifier/test/verify.test.js
```

The tests replace `gh` and the application. They do not contact anything.
