# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 56526bdf8a93aab573ff3b96244c4f054c662f81
- Reused lab files, tests and examples: .git/, .github/, .github/workflows, calculator.py, check.sh, Dockerfile, exam.uraz, keep-demo.log, math_exam.py, README.md, REQUIREMENTS.txt, requirements-dev.txt, run.sh, test_calculator.py, .env, .gitignore
- Feature branch and PR: [Features, https://github.com/Th3Kurtz/calculator/tree/Features and saved PR file in evidence/]
- Self-review: [what you checked in the diff and the outcome]

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R5, test_batch_calculator
- Expected result and actual failure: expected output of 12, instead "NotImplementedError" because function had not been written yet
- Before/fix commits: aa7fdf242e7397a021a43cce918c2b29c9b79dba, 810f8a93b69ea6ba5c964eb5ed2e99b1edd3eb4c
- Failing/passing local runs: evidence/local-before.txt, evidence/local-after.txt
- Failing/passing CI runs: evidence/ci-before.txt & evidence/ci-before.png, evidence/ci-after.txt & evidence/ci-after.png
- CI diagnosis: evidence/ci-before.txt
- Cause and implementation fix: An error was caused because the function process_calculation was not yet written so i wrote it

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
- Prerequisites and hook installation: [commands or README reference]
- Blocked commit attempt: [short transcript, base commit and working-tree state]
- Permitted commit after the fix: [short transcript and resulting hash]
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
