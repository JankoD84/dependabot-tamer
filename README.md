# dependabot-tamer

[![Sponsor on GitHub](https://img.shields.io/badge/Sponsor%20on%20GitHub-ea4aaa?style=flat-square&logo=githubsponsors&logoColor=white)](https://github.com/sponsors/JankoD84)

**Ten dependency updates should be one pull request, not ten.** dependabot-tamer is a CLI that scans your repo's manifests across every ecosystem and directory and writes (or audits) a `dependabot.yml` that groups updates sanely instead of flooding the team with one PR per package.

```bash
python3 dependabot_tamer.py .                       # print the config
python3 dependabot_tamer.py . --write --automerge   # write it + an auto-merge workflow
python3 dependabot_tamer.py . --check               # audit the config you already have
```

What you get, per ecosystem and for every directory with a manifest (monorepos included):

| Setting | Why |
|---|---|
| one group for **minor + patch** | one PR, one CI run, one review per ecosystem per week |
| **majors** stay separate | they usually need code changes and a real review |
| **security updates** grouped, no cooldown | fast where it matters |
| **weekly**, fixed day and time | updates arrive before your planning, not mid-sprint |
| **cooldown** 3 days (majors 14) | let brand-new releases settle — protects against compromised packages |
| PR limit 5, labels, commit prefix | readable history |

`--automerge` adds a workflow that auto-merges grouped minor/patch PRs once your **required checks pass**. Turn on "Allow auto-merge" and required status checks first, and pin the actions to SHAs.

`--check` reports: ecosystems or directories not covered, daily schedules, missing groups, missing cooldown.

Detects npm, pip, uv, Docker, GitHub Actions, Go, Cargo, Composer, Bundler, Maven, Gradle, NuGet, Terraform. Python 3.10+, standard library (PyYAML for `--check`). MIT License.

## About

Built by **Ján Ďuriš**, QA Automation Engineer (Playwright, Python, CI/CD). Part of a small set of open tools for release quality: [release-ready](https://github.com/JankoD84/release-ready) · [gates-doctor](https://github.com/JankoD84/gates-doctor) · [flaky-playwright-lab](https://github.com/JankoD84/flaky-playwright-lab) · [oncall-rota](https://github.com/JankoD84/oncall-rota) · [expiry-radar](https://github.com/JankoD84/expiry-radar) · [dependabot-tamer](https://github.com/JankoD84/dependabot-tamer)

Flaky tests, slow CI or releases nobody trusts? Find me on [Upwork](https://www.upwork.com/freelancers/~0198692795e824559b) or [LinkedIn](https://www.linkedin.com/in/jduris).

## Support this project

If this project saves you time or helps improve your engineering workflows, consider supporting its continued development.

Your sponsorship helps fund:

- Open-source project maintenance and improvements.
- Documentation, testing, and reliability.
- Development infrastructure and equipment.
- New features and independent technical research.

Both monthly and one-time sponsorships are available.

[Become a GitHub Sponsor](https://github.com/sponsors/JankoD84) · [Learn more about my sponsorship campaign](https://janduris.vercel.app/sponsors)

Financial sponsorship is entirely optional. Bug reports, feedback, contributions, and sharing the project are also valuable ways to support this work.

Thank you for supporting independent open-source development.
