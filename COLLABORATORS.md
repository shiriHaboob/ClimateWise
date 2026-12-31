# Who does what

The private tracker maps the four letters to people. It holds progress and private evidence. The repository stores the code, its tests and the task definitions.

| Area | Owner | Hand-off |
|---|---|---|
| [A · Data and infrastructure](PERSON1.md) | A | Share IDs and coordinates with B and C. Keep CI and delivery running. Give B and D the released revision and link privately. |
| [B · Activities](PERSON2.md) | B | Provide fixed daily plans and reusable candidate lists to C, with missing activities explicit. Create the complete deck and the narrated demo. Give A the video link. |
| [C · Ranking and weather](PERSON3.md) | C | Build the independent engine and give A and D a single callable returning costs, ranked results, explanations and backups. Reproduce selected results. |
| [D · Product](PERSON4.md) | D | Use C’s ranked results. Provide the app and dependencies to A. Own charts, notebook, user feedback, clarity and link checks. |

See [team milestones](docs/milestones.md) and [what to do if inputs are late](docs/HANDOFF.md).

## Decisions and ownership

- **Changing a shared field** — tell each consumer on the PR, publish an example and keep both versions working until migration. Use a small separate PR if needed.
- **Merging code** — the author owns the checks and may merge. A maintains the workflow. No standing approval from A or D is needed.
- **Releasing a version** — A owns technical delivery, permissions, deployment and rollback. D owns app behavior, user acceptance checks, bug reports and retesting. The app is released at planned checkpoints, not on every merge.
- **Course work** — each contributor writes and tests their part, records AI use privately and presents. By Jan 19 each member gives B verified results, sources, talking points and charts. B writes and designs all slides and records the required video. By Jan 19, everyone writes and revises their own part directly in [REPORT.md](REPORT.md), including results and references. A checks consistency and links and submits one PDF. C checks reproducibility. On Jan 22 all four meet on Zoom to rehearse the complete pitch and demo and agree on any corrections. Follow the [submission checklist](docs/release.md).
