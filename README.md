# Sample Repo: Tests Running in GitHub Actions

A tiny Python module (`calculator.py`), its unit tests, and a workflow that runs the tests on every push. No dependencies to install.

## 1. Run the tests locally

```bash
cd sample-repo
python -m unittest discover -s tests -v
```

All 6 tests pass.

## 2. Put it on GitHub

Copy this folder somewhere outside the course repo, because GitHub only runs workflows from `.github/workflows/` at the repository root.

```bash
cp -r sample-repo ~/ci-demo && cd ~/ci-demo
git init && git add . && git commit -m "Sample project with tests"
git branch -M main
git remote add origin https://github.com/pujari/ci-demo.git
git push -u origin main
```

Create `ci-demo` on GitHub first, empty (no README or license). Open the repository's **Actions** tab. The **Tests** run starts within seconds and shows a green check for Python 3.11 and 3.12.

## 3. Watch a test fail

Break the code, push, and see the red run:

```bash
sed -i.bak 's/a \* b/a + b/' calculator.py && rm calculator.py.bak
python -m unittest discover -s tests     # fails locally too
git commit -am "Break multiply" && git push
```

Open the failed run in **Actions** and read the failing test name. Fix it:

```bash
git revert --no-edit HEAD && git push
```

The next run is green again.

## 4. Extend it

- Add a new function (for example `power`) and a test for it, push, and watch it run.
- Protect `main`: Settings, Branches, require the **Tests** check before merging.
- Follow the [CI lab](../ci-lab.md): linting, more Python versions, a dependency scan, a badge, and required checks.

## Files

```
sample-repo/
├── calculator.py                 code under test
├── tests/test_calculator.py      unit tests (unittest)
└── .github/workflows/test.yml    runs the tests on every push and pull request
```
