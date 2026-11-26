# OSTF 5.4.0 — Publication report

**Status: ready for publication as the written specification, under the publisher's instruction to omit verification.**

Date: **2026-11-26**. Release tag: **`v5.4.0`**. Theme: **Portable Music & Interoperability**. Verification status: **not performed**. GitHub commit/tag/Release publication: **not performed by this preparation task**.

## 1. Completed deliverable

This distribution contains the current normative specification, exact-version JSON Schemas, complete structural reference, full integrated normative manual, Japanese implementation manual, authored native files and complete bounded protocol examples. README, changes, release text, licenses, file inventory and byte digests accompany it.

| Material | Publication inventory |
|---|---:|
| Outer repository files | 89 |
| Total schema files | 44 |
| Schemas preserved unchanged from 5.3 | 31 |
| Newly authored versioned schemas | 13 |
| Current schemas covered by the full reference | 19 |
| Named definitions, including inherited/nested declarations | 544 |
| Property declarations, including inherited/conditional repetitions | 3,443 |
| Documented schema nodes | 6,387 |
| Current normative source chapters in the integrated manual | 12 |
| Japanese manual sections | 30 |
| Current physical example files | 13 |
| Portable DSP primitive kinds described | 15 |
| Efficient Exchange operations / complete example envelopes | 13 / 29 |
| Generation Exchange 1.1 operations / complete example envelopes | 10 / 24 |

The definition/property/node numbers are structural documentation counts. Repeated declarations do not represent independent musical capabilities, tested applications or acoustic quality. [SCHEMA_COVERAGE.json](SCHEMA_COVERAGE.json) records the exact source declarations and reference anchors.

The 89-file inventory counts the files placed in a GitHub repository when this release ZIP is extracted. Each native OSTFP and the preserved historical ZIP is one repository file. Their internal assets, native documents, snapshots and earlier archives are packaged records, not additional repository upload entries. [FILE_INDEX.md](../FILE_INDEX.md) lists every outer file.

## 2. Six new optional schema families

| Family | Concrete contract supplied |
|---|---|
| Musical Expression 1.0 | Scoped vocabularies, declared units/scales, curves, conflict policy and explicit numeric interpretation proposals |
| Portable DSP 1.0 | Fifteen processing primitives, typed graphs, parameter mapping, sample clock, state/reset, note inputs, ordering and latency/tail semantics |
| Reproducibility 1.0 | Exact artifacts, environments, process provenance, seven independent scoped claims and honest observations |
| Implementation Profile 1.0 | Seven primary workflow modules plus five extensions, independent actions, bounded/complete support and coherent offers |
| OSTF Lite 1.0 | A small input form with exact Core expansion, deterministic IDs/time, explicit defaults and collapse loss reporting |
| Efficient Exchange 1.0 | Bounded resource/chunk/fragment reads, immutable byte inventories, delta recipes, staging and atomic exact-base commit |

The module set is optional and composable. A Basic reader is not required to implement the new DSP or generation machinery. The SDK contract defines common responsibilities and API concepts for JavaScript/Python/C++/Rust implementers; it does not claim to ship four implemented SDKs.

## 3. Current families and retained semantics

The current primary bindings are Score **5.4.0**, Production **0.7.0**, Distributed **0.7**, Manifest **1.4.0**, Plugin Context **1.4.0**, Generative Music **1.1.0** and Generation Exchange **1.1.0**. Common and the five original native 5.2 profile schemas retain their existing 1.0 meanings.

Core musical fields, MIDI, notation, lyrics/Voices, Special Tracks, Audio Model, Takes/Comps and existing authority rules remain inherited. Production gains explicit native/portable device selection. Generation gains Expression/DSP selectors, conditioning and structured output kinds, with those active companions included in exact musical-state closure and freshness.

The exact previous [5.3 archive](../inherited/OSTF_5.3.0_GitHub_Release.zip) and all 31 baseline schema files were copied unchanged. Earlier nested source releases and samples remain inside that archive. The integrated manual includes all twelve current normative chapters and the complete adopted 5.3 manual, including its 5.2 and earlier bodies. Source identities are in [BASELINE_PROVENANCE.json](BASELINE_PROVENANCE.json).

## 4. Practical boundaries of portability

Public DSP operations specify processing meaning and conditions, not universal equality with every vendor plugin. A retained native state, a public graph, a selected audio render, a numerical match and byte reproduction are different facts. Explicit renderer selection and concrete fallback selection prevent accidental double processing/playback.

Expression values declare intended scales and mappings; they are not universal measurements of human feeling. Lite provides a precisely bounded input subset; collapsing richer music or project metadata requires an explicit loss report. Efficient transfer reuses bytes without merging musical identities, and fragments do not impersonate complete projects.

A generated graph is not a completed audio render. A mixed recording with note labels is not proven independently editable. Reproducibility claims require stated conditions and distinguish declarations from actual observations. The profile records the foundation for truthful implementations; it does not supply a model, source-separation algorithm, singing synthesizer or DSP runtime.

## 5. Authored examples and expected outcomes

The current set contains 13 physical examples. It includes Lite source and authored expansion, Expression proposals/conflicts, every DSP primitive, retained-audio fallback, collapse losses, a minimal implementation claim, efficient transfer scenarios, reproduction claims with not-run observations, a complete Expression/DSP generation context, exact-byte submission and a separately published candidate with no adoption receipt.

Efficient Exchange contributes 29 complete envelopes across 5 scenarios, covering all 13 operations. Generation Exchange 1.1 contributes 24 complete envelopes across 5 scenarios, covering all 10 operations. Alternative terminal paths are separate scenarios, not contradictory transitions in a single completed job.

Fixture waveforms, coefficients, original Request bytes, inventories, exact artifact lengths and digests are actual authored bytes. Expected Lite expansion, numeric proposals, comparison outcomes, processing plans and job traces are not executed results. Reproducibility fixture Observations explicitly say `not-run`. Candidate fixtures are explicitly authored and do not claim a deployed AI generated their contents. [EXAMPLES_GUIDE.md](EXAMPLES_GUIDE.md) explains each boundary; [EXAMPLE_CATALOG.json](EXAMPLE_CATALOG.json) gives the exact inventory.

## 6. Verification policy

At the publisher's explicit instruction, **no 5.4 validation or test phase was performed**. No JSON Schema validator, unit/integration suite, converter, expression interpreter, DSP processor, plugin, AI/singing engine, exchange service or interoperability trial was run.

Normal specification reading/editing, JSON serialization, original fixture authoring, documentation/reference assembly, actual byte hashing and ZIP packaging are production steps. They are not labeled as validation passes. The reference generator resolves its own documentation links while writing the reference; it does not validate example projects or prove implementation semantics.

Historical reports in preserved archives remain scoped to their original versions. They do not establish verification of 5.4. No new mandatory validation gate is imposed on this publisher-authorized written release. The package does not assert runtime, acoustic, security or cross-implementation certification.

## 7. Publication and license material

Extract the release ZIP into the intended repository root, retaining paths. Use tag **`v5.4.0`** and [RELEASE_NOTES.md](../RELEASE_NOTES.md) for the release text, description and suggested commit message. This task has prepared publication files and has not posted a GitHub commit, tag or Release.

Publisher-controlled specification/schema/original example material is CC0 1.0. Original documentation-generation tools are MIT. The original license texts are preserved; [LICENSE-POLICY.md](../LICENSE-POLICY.md) and [NOTICE.md](../NOTICE.md) state the applicable scopes.
