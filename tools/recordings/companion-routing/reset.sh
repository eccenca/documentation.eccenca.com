#!/usr/bin/env bash
# Puts back the state at the end of the tutorial "Build a Companion catalog": the catalog Procurement Companion
# with supplier-lookup, procurement-advisor and the skill cheapest-supplier, without the named model and the
# routing agent of this tutorial.
# The catalog graph holds only the catalog itself, not its entries, so the entries cannot be removed with SPARQL:
# the first tutorial resets the catalog and runs its steps 1 to 4 again, without recording.
# Uses cmemc with the connection from the environment (CMEM_BASE_URI, OAUTH_*), see ../README.md.
set -euo pipefail

DIR=$(cd "$(dirname "$0")" && pwd)
node "$DIR/../lib/run.js" companion-catalog --dry --clips 1,2,3,4
