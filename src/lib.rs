//! The Rust side of `pyromark`: Markdown parsing and HTML rendering with
//! `pulldown-cmark`, exposed to Python as the `pyromark._pyromark` module.

mod class_api;
mod common;
mod convert;
mod function_api;
mod highlight;
mod lazy_api;
use pyo3::prelude::*;

// mimalloc renders faster than musl's, macOS's and Windows' allocators, for a
// few MiB more memory. glibc's malloc is a little faster and needs a third less
// memory. On ARM64 Windows mimalloc renders large documents slower.
#[cfg(any(target_env = "musl", target_os = "macos", all(windows, not(target_arch = "aarch64"))))]
#[global_allocator]
static GLOBAL: mimalloc::MiMalloc = mimalloc::MiMalloc;

#[pymodule]
mod _pyromark {
    #[pymodule_export]
    #[expect(nonstandard_style, reason = "Python looks the version up as __version__")]
    const __version__: &str = env!("CARGO_PKG_VERSION");

    #[pymodule_export]
    use {
        crate::class_api::Markdown,
        crate::function_api::{events, events_with_range, html, reference_definitions, write_html},
    };
}
