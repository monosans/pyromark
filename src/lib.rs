//! The Rust side of `pyromark`: Markdown parsing and HTML rendering with
//! `pulldown-cmark`, exposed to Python as the `pyromark._pyromark` module.

mod class_api;
mod common;
mod convert;
mod function_api;
mod highlight;
mod lazy_api;
use pyo3::prelude::*;

// musl's malloc is slow, and mimalloc makes the musl wheels faster. On glibc,
// macOS and Windows the system allocator is as fast and needs less memory.
#[cfg(target_env = "musl")]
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
