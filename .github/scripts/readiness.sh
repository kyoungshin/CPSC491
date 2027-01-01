# CPSC 491 - the readiness rule of the "Build, test and lint" check.
#
# Sourced by .github/workflows/ci.yml. `missing "<what>"` reports a build,
# test or lint step the job could not find:
#
#   before ENFORCE_FROM (set in ci.yml)  -> a warning, the check stays green
#   from ENFORCE_FROM on                 -> an error, the check fails
#
# Why: the starter job is allowed to find nothing while your team sets up
# its stack in Sprint 1. After that, a required check that tests nothing is
# a gate that cannot catch anything, so it must not stay green.
#
# Try it:  ENFORCE_FROM=2000-01-01 bash -c 'source .github/scripts/readiness.sh; missing "no tests"'
missing() {
  local today
  today="$(date -u +%F)"
  if [ -n "${ENFORCE_FROM:-}" ] && [[ "$today" < "$ENFORCE_FROM" ]]; then
    echo "::warning::$1 - add it in Sprint 1 (this fails the check from $ENFORCE_FROM)"
  else
    echo "::error::$1 - required since ${ENFORCE_FROM:-the start of the term}: make this job build, test and lint your stack (QUICKSTART step 7)"
    exit 1
  fi
}
