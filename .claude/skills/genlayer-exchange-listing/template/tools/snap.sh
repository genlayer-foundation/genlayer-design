#!/bin/bash
# tools/snap.sh <theme> <exchange> <outdir> <times> [tile]  — snapshot with variable defaults swapped in
set -e
cd "$(dirname "$0")/.."
cp index.html /tmp/index.bak.html
sed -i '' -E "s/(\"id\":\"theme\"[^}]*\"default\":\")[a-z]+/\1$1/; s/(\"id\":\"exchange\"[^}]*\"default\":\")[a-z]+/\1$2/" index.html
[ -n "$5" ] && sed -i '' -E "s/(\"id\":\"tile\"[^}]*\"default\":\")[a-z]+/\1$5/" index.html
npx hyperframes snapshot . --at "$4" --no-end --describe false -o "$3" >/dev/null 2>&1 || true
cp /tmp/index.bak.html index.html
