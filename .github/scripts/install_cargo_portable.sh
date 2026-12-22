#!/usr/bin/env bash
# Installs cargo-portable CARGO_PORTABLE_VERSION into target/cargo-portable-bin,
# where maturin's containers see it too. It's the GNU build, which bundles Clang
# and runs on glibc 2.17. The archive must carry a build provenance attestation
# from messense/cargo-portable's release workflow at that version's tag: the
# release's own .sha256 would pass for an archive replaced along with it.
set -euo pipefail
asset="cargo-portable-$(uname -m)-unknown-linux-gnu.tar.xz"
gh release download "v${CARGO_PORTABLE_VERSION}" --repo messense/cargo-portable --pattern "${asset}" --dir "${RUNNER_TEMP}"
gh attestation verify "${RUNNER_TEMP}/${asset}" --repo messense/cargo-portable --deny-self-hosted-runners \
  --cert-identity "https://github.com/messense/cargo-portable/.github/workflows/release.yml@refs/tags/v${CARGO_PORTABLE_VERSION}"
mkdir -p target/cargo-portable-bin
tar -xJf "${RUNNER_TEMP}/${asset}" -C target/cargo-portable-bin --strip-components 1 "${asset%.tar.xz}/cargo-portable"
