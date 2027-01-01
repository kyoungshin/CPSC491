---
applyTo: "app/**/test*/**,app/**/*test*"
---
<!-- An example of path-specific instructions: Copilot applies this file only
     to the paths in `applyTo`. Keep it, change it, or add more files like it
     (one per area: API, database, UI). See docs/ai-on-github.md, layer 2. -->

- A test checks one behavior and its name says which.
- Every test of a success case has a partner for the failure case (bad input,
  missing permission, empty result).
- A test never depends on another test's data, on the clock, or on the network.
- Do not delete or skip a failing test. Fix the code, or explain in the pull
  request why the test was wrong.
