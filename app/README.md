# The product

The code of 〈project title〉. In CPSC 490 this folder was `prototype/`: copy
your prototype in here (QUICKSTART step 4) and build the product on it. Every
sprint review runs from this folder.

The example that ships here implements the login slice behind story
[#3](../../../issues/3) and task [#5](../../../issues/5). It is deliberately
tiny. **Replace it with yours** and keep the shape: small modules, a test per
acceptance criterion, and run instructions below that work on a machine that
has never seen your project.

## How to run

```bash
cd app
python login.py                 # smoke run: prints a truncated session token
```

## How to test and lint

```bash
cd app
pip install pytest ruff         # once
python -m pytest tests -q       # 4 tests
ruff check .                    # the linter
```

CI runs exactly these on every pull request (job **Build, test and lint**, a
required check). If you use Node instead of Python, put a `package.json` here
with `build`, `test` and `lint` scripts and CI runs those instead. For any
other stack, replace that job's steps in `.github/workflows/ci.yml` and keep
its name ([`docs/ai-on-github.md`](../docs/ai-on-github.md), layer 1).

## Status

| Sprint | Increment |
|---|---|
| CPSC 490 | 〈what the prototype proved〉 |
| Sprint 1 | 〈what you added〉 |
| Sprint 2 | 〈what you added〉 |
| Sprint 3 | 〈what you added〉 |
| Sprint 4 | 〈what you added〉 |
