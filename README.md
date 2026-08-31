# ci-guardian-sandbox

A throwaway public repo used only as the live target for the `ci-guardian`
pipeline (`Day10/ci-guardian` in the main project repo). It exists so that
Phases 3-5 of that project — headless Claude PR review, CI-failure triage,
and a GitHub-Actions-triggered loop — have a real repo to open PRs against,
comment on, and read Actions logs from.

Nothing in here is a real product. It's intentionally small:

- `src/sandboxapp/utils/http.py` — a `get_with_retry()` wrapper.
- `src/sandboxapp/weather.py`, `pricing.py`, `status.py` — each calls
  `requests.get(...)` directly instead of using the wrapper. This is the
  seed for Phase 5's mechanical change ("replace every `requests.get(...)`
  call with the retrying wrapper in `utils/http.py`").
- `.github/workflows/ci.yml` — a plain pytest CI workflow. Phase 4 hangs a
  `workflow_run` trigger off this one so a failing run here is what
  `triage_ci_failure.sh` reacts to.

Expect this repo to accumulate throwaway branches, draft PRs, and the
occasional deliberately-broken commit. That's the point.

_Phase 4 demo: this trivial PR was opened to prove ci-guardian.yml fires review_pr.sh automatically via GitHub Actions, with no one running anything by hand._
