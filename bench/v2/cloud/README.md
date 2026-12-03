# Running the benchmarks on a rented machine

GitHub-hosted runners are too small for these benchmarks, so the manual workflow
[`bench.yml`](../../../.github/workflows/bench.yml) (**Benchmarks**) rents a Hetzner Cloud
server for the length of one run:

1. `approve`: waits for a maintainer's approval (the `benchmark` environment). Nothing is
   rented before that.
2. `provision` (GitHub-hosted): asks GitHub for a runner registration token and creates the
   server through the Hetzner API, with [`setup-runner.sh`](setup-runner.sh) as its user data.
   The script installs Docker, Java, Python and Rust and registers the server as an
   **ephemeral** runner with a label unique to the run (`bench-<run id>`): it takes this one
   job only. `await-runner` then waits up to 30 minutes for that runner to come online.
3. `bench` (on the new server): checks out TripleTrail at the input `core_ref` (a tag, a branch,
   or a full or short commit id, which `approve` resolves to the full id before any server is
   rented, so a ref that does not exist costs nothing) into `core/`,
   builds it, downloads or generates the data, runs every engine in turn (dropping each store
   after its run) and uploads the results as an artifact.
4. `teardown` (GitHub-hosted): deletes the server, always, also when the run failed or was
   cancelled. It looks the server up by the run label, so it also finds a server whose
   creation step failed halfway, and then deletes the run's extra volume, if there is one.
5. `collect` (GitHub-hosted): pushes the results to a `bench-results/<run id>` branch and opens
   a pull request for it. Merging it publishes the results on the dashboard.

Only the server is billed, by the hour (a CCX43, 16 dedicated vCPU / 64 GB / 360 GB, costs
roughly €0.15–0.20 an hour; the `full` profile takes 8 to 12 hours).

## Why this is safe in a public repository

- The workflow runs only by hand (`workflow_dispatch`), which needs write access, and then
  only after approval in the `benchmark` environment. No workflow here runs on pull requests.
- The rented server is an ephemeral runner with a label unique to the run, and it is deleted
  by `teardown`.
- Settings → Actions → General → "Fork pull request workflows from outside collaborators":
  **Require approval for all outside collaborators**, so no outside code runs without a look.

## One-time setup

1. Hetzner: Cloud Console → project → **Security → API tokens → Generate API token**,
   permission **Read & Write**.
2. GitHub: a fine-grained personal access token for this repository only, with the repository
   permission **Administration: Read and write** (to issue runner registration tokens; the
   workflow's own token cannot).
3. Settings → Secrets and variables → Actions → **New repository secret**: `HCLOUD_TOKEN`
   (step 1) and `RUNNER_ADMIN_TOKEN` (step 2).
4. Settings → Environments → **New environment** `benchmark` → Required reviewers: yourself.
5. Settings → Actions → General → Workflow permissions: **Read and write**, and **Allow GitHub
   Actions to create and approve pull requests** (for the results pull request).
6. Settings → Pages → Source: **GitHub Actions** (the dashboard, `pages.yml`).

## Each run

Actions → **Benchmarks** → Run workflow. The defaults (suite `all`, dataset `full`, engines
`default`, machine `ccx43`, core `main`) run every job of
[`../profiles/full.txt`](../profiles/full.txt) (benchmark v2 small / large / OSM Norway,
Geographica 2, BSBM 1M and 10M, Sparqloscope on BSBM and RINF, Trainmarks) on one server, one
after the other, through [`../bench.sh`](../bench.sh). Dataset `dashboard` adds the scale
benchmark (OSM Benelux and Europe, about 4 hours more, with a 600 GB volume). One job on its
own: e.g. suite `sparqloscope`, dataset `dblp`. Set `core_ref` to a release tag (such as
`v0.1.0`) to measure a release.

All results of a run come back in **one commit**: the result folders of every job, a run
manifest `bench/v2/results/runs/<run id>.json` (TripleTrail commit, harness commit, machine,
status and time of each job, link to the run) and the index `bench/v2/results/runs/README.md`.
A job whose inputs or tools are missing is skipped with the reason in the manifest; a failed job
does not stop the others, but the run is marked failed.

After each job, `bench.sh` also pushes the results so far to the branch
`bench-partial/<run id>`. If the server is lost before the run's artifact is uploaded, the
results pull request is made from that branch instead, so the jobs that finished are kept.
The pushes use the job's token, which expires after 24 hours: on a longer run they stop then,
with a warning. The checkout's own commit is not moved, so each job still records the
harness commit the run measured.
A profile line can leave engines out of its job with `SHACL_SKIP=<engine>`, as
[`../profiles/shacl.txt`](../profiles/shacl.txt) does for GraphDB on all of RINF; the SHACL report
shows such an engine as skipped, with the reason.

Before a full run that will be published, check the engine versions: the defaults are pinned
(see the top-level README, "Engine versions"). Bump one only on purpose, in its engine script
(and, for QLever, in `env.py` too), and rerun every engine's results that the new version
changes. After the run, check that each results folder's `env.json` names an image digest for
every engine that ran.

### Diagnostic runs

A run made to look into one problem (a few queries, one engine, a server option to test) is a
**diagnostic run** and is never published: tick the input `diagnostic`, or give its profile a
line of its own `# diagnostic`, as
[`../profiles/landuse-340-confirm.txt`](../profiles/landuse-340-confirm.txt) does. Its pull
request then holds only `bench/v2/diagnostics/<run id>/`: the run's files with their paths
under `results/` (its manifest and log under `runs/`) and a `README.md` naming the run. It
changes nothing under `bench/v2/results/`, so the dashboard, `summary.json`, the provenance and
the suite reports stay as the last published run left them; the collect job fails rather than
push a diagnostic run that would change them (tripletrail-bench#156). Without the marker, a run
of a few queries writes over the published results of its dataset.

### Inputs that cannot be generated

[`../data/fetch_inputs.sh`](../data/fetch_inputs.sh) downloads them once per server:

- `norway-rail-landuse-admin.osm.pbf` (OSM as of 2026-11-05, 96 MB; © OpenStreetMap
  contributors, ODbL): an asset of the release **`bench-data`** of this repository (or of
  `BENCH_DATA_REPO`, a repository variable; set the secret `BENCH_DATA_TOKEN` if that one is
  private). Without it the OSM Norway job is skipped.
- The six Geographica 2 datasets, from https://geographica2.di.uoa.gr/ with pinned SHA-256
  sums. They carry no licence of their own, so they are never copied here. If one changes
  upstream, the Geographica job is skipped with a warning. The query lists are in
  [`../geographica/queries`](../geographica/queries) (Apache-2.0).

To look at a running server, add an SSH key to the Hetzner project (Security → SSH keys) and
`ssh root@<ip>`. If a run ever leaves a server behind, delete it in the Cloud Console: servers
and volumes created by the workflow carry the label `purpose=tripletrail-bench`.

## By hand, without the workflow

Create a CCX43 with Ubuntu 24.04, SSH in, run the apt line of `setup-runner.sh`, clone this
repository and TripleTrail into its `core/` folder, build (`cd core && cargo build --release -p
tripletrail-server`) and run e.g. `bench/v2/bench.sh all full`. Delete the server afterwards: a
stopped server is still billed.
