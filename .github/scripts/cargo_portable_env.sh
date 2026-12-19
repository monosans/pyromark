#!/usr/bin/env bash
# Prints the environment cargo-portable gives plain cargo for CARGO_PORTABLE_TARGET:
# the C compiler, archiver and linker of the target. maturin's manylinux
# containers have no cargo-portable, so it's fetched there first, as the GNU
# build, which bundles Clang and runs on glibc 2.17. The PATH it would extend
# only serves Autotools builds, which there are none of.
set -euo pipefail
if ! command -v cargo-portable > /dev/null; then
  asset="cargo-portable-$(uname -m)-unknown-linux-gnu.tar.xz"
  url="https://github.com/messense/cargo-portable/releases/download/v${CARGO_PORTABLE_VERSION}/${asset}"
  cd /tmp
  curl --proto '=https' --tlsv1.2 -fsSL --retry 5 -O "${url}" -O "${url}.sha256"
  [[ "$(sha256sum "${asset}" | cut -d ' ' -f 1)" == "$(cut -d ' ' -f 1 "${asset}.sha256")" ]]
  tar -xJf "${asset}" -C /usr/local/bin --strip-components 1 "${asset%.tar.xz}/cargo-portable"
  cd - > /dev/null
fi
cargo portable env --target "${CARGO_PORTABLE_TARGET}" | grep -v '^export PATH='
