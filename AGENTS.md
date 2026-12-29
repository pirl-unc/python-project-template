# Working on a project from this template

Use a feature branch and bump `example_package/version.py` in every PR, including
documentation changes. Before merging, run `./deploy.sh --build-only` in a local
virtual environment and check the version and CI. In a renamed project run
`./deploy.sh --publish` from the clean merged commit and verify both artifacts.
See [README.md](README.md) for setup and renaming.

File a reproducible defect with the repository that owns it. Link the issue from
the downstream PR and prioritize the shared fix that unblocks other projects.

## Planning and lesson history

Keep a routine fix, its reproducer and verification in the issue or PR. Before changing
a public contract, migrating data, coordinating dependent PRs or handing work off,
add an issue-titled section to `tasks/todo.md`. Record the owner, goal, dependencies,
approach, acceptance tests and next step. Update the last verified step as work proceeds.
Link the final PR and evidence. Revise the plan if an assumption fails.

Search `tasks/lessons.md` by component and symptom before starting. Create the file
on the first durable correction or recurring failure. Append a dated entry headed
`YYYY-MM-DD · component · symptom` with the cause, scope, new practice and a link
to the test, issue or run that supports it. Keep one-off choices in their PR.
Link a reversal both ways with “supersedes” and “superseded by” and preserve the
old reasoning. Use `git log -p -- tasks/lessons.md` to trace changes. Promote an
explicit standing preference or repeated lesson into this guide or a regression test.

## Writing for scientists

Write public names, help and examples for computational biologists and immunologists.
Use established terms and spell out unfamiliar abbreviations on first use. Prefer
`binding_affinity_nm` to `score` for an affinity in nanomolar units. Name the quantity,
unit and denominator. Avoid terse local abbreviations and analogies borrowed from physics.
Check scientific claims against the original paper, specification or curated record.
Cite the exact table, accession or version and explain any conflicting evidence.

Keep reusable behavior in small public Python functions with NumPy-style docstrings.
Let the CLI parse arguments and call the same API with the same defaults. Reuse
existing library functions. Use module loggers, give actionable errors for invalid
inputs and test observable behavior with plain pytest functions, small realistic
fixtures and a regression case for each bug.

## Local checks

Run one heavy suite at a time on a laptop. Use the serial `./test.sh` by default
and check memory and active workers before adding parallelism.

## Experiments and benchmarks

1. Search `experiments/experiment_log.md` by question and dataset. Read the linked
   baseline and latest failed or negative run. Check whether inputs, split, metric
   and compute budget match. Record what makes a repeat useful.
2. For a new comparison, create `experiments/YYYY-MM-DD_HHMM_agent_slug/README.md`
   before launch. State the question, baseline run ID, one change, primary metric,
   success threshold, budget and stop condition. Keep routine test output in the PR.
3. Save the command, commit, dependencies, hardware and seeds. Use a readable
   `manifest.tsv` with one row per input, including source, release, checksum, split,
   filters, counts and units. Smoke-test on a small subset, then run the control
   and candidate with matched inputs and resources.
4. Save artifact links, costs, failures and per-run results. Compare paired changes
   and variation, flag confounders and say what would change the conclusion. Prepend
   one entry per family to the log, creating it as needed. Include date, question,
   baseline, result with units, decision, next test and a link to the README.
