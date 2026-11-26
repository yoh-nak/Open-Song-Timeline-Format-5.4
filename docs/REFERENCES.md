# OSTF 5.4 sources and reference boundaries

## Current normative sources

The current schema set and [SPECIFICATION.md](SPECIFICATION.md), [MUSICAL_EXPRESSION.md](MUSICAL_EXPRESSION.md), [PORTABLE_DSP.md](PORTABLE_DSP.md), [REPRODUCIBILITY.md](REPRODUCIBILITY.md), [IMPLEMENTATION_PROFILES.md](IMPLEMENTATION_PROFILES.md), [OSTF_LITE.md](OSTF_LITE.md), [EFFICIENT_EXCHANGE.md](EFFICIENT_EXCHANGE.md), [SDK_CONTRACT.md](SDK_CONTRACT.md), [GENERATION_INTEGRATION.md](GENERATION_INTEGRATION.md), [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md) and [CONFORMANCE.md](CONFORMANCE.md) define this release.

The exact previous [OSTF 5.3 archive](../inherited/OSTF_5.3.0_GitHub_Release.zip) is the adopted local source for unamended requirements. All 31 of its schema files are included unchanged. [BASELINE_PROVENANCE.json](BASELINE_PROVENANCE.json) identifies the archive and source bytes. [COMPLETE_MANUAL.md](COMPLETE_MANUAL.md) reproduces the complete current and adopted normative text, with historical navigation adapted to preserve version identity.

## External format foundations

These primary documents are identified as format foundations. Current OSTF requirements define their precise application; they do not imply endorsement by the external standards bodies.

| Source | Use in this specification |
|---|---|
| [JSON Schema Draft 2020-12 Core](https://json-schema.org/draft/2020-12/json-schema-core) | Structural schema vocabulary, references and composition |
| [JSON Schema Draft 2020-12 Validation](https://json-schema.org/draft/2020-12/json-schema-validation) | Validation keyword meanings; schema defaults remain annotations |
| [RFC 8259 — JSON](https://www.rfc-editor.org/rfc/rfc8259) | JSON serialization foundation; OSTF adds explicit strict interoperability conditions |
| [RFC 6901 — JSON Pointer](https://www.rfc-editor.org/rfc/rfc6901) | Locations in exact pinned JSON documents, without mutation authority |
| [RFC 4648 — Base Encodings](https://www.rfc-editor.org/rfc/rfc4648) | Standard Base64 representation for exact bound request/inventory/proposal bytes |
| [W3C Audio EQ Cookbook](https://www.w3.org/TR/audio-eq-cookbook/) | Background on biquad coefficient representations; the OSTF DSP primitive consumes explicit normalized coefficients under its own stated processing rules |

No reference to another DAW format or proprietary editor imports that product's algorithm, implementation, license or behavior into OSTF. Plugin identifiers and stored state keep their declared native meaning. Public DSP primitives are fully described by the OSTF processing rules; vendor equivalence needs separately scoped evidence.

## Scope of documentation and authoring

The parameter reference enumerates every node and declaration in the current schemas. This is structural documentation, not a successful implementation test. Examples illustrate native documents, complete bounded messages and deliberately unmet/unsupported/unexecuted cases; they cannot exhaust every permitted musical project.

This release includes documentation-generation scripts and a language-neutral SDK contract. It does not claim to ship JavaScript, Python, C++ and Rust SDK implementations, converters or a working DSP/AI engine. Per the publisher's instruction, no validation or runtime verification was performed. [RELEASE_REPORT.md](RELEASE_REPORT.md) states the exact publication scope.
