#!/usr/bin/env bash
# Prints the environment cargo-portable gives plain cargo for CARGO_PORTABLE_TARGET:
# the C compiler, archiver and linker of the target. It runs the cargo-portable
# that install_cargo_portable.sh put in target/cargo-portable-bin. The PATH it
# would extend only serves Autotools builds, which there are none of.
set -euo pipefail
PATH="${PWD}/target/cargo-portable-bin:${PATH}" cargo portable env --target "${CARGO_PORTABLE_TARGET}" | grep -v '^export PATH='
