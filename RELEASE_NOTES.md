# OSTF 5.4.0 — Portable Music & Interoperability

**Release date: 2026-11-26 · Tag: `v5.4.0` · Official written specification**

OSTF 5.4 makes musical intent, public processing, reproduction conditions and partial data exchange more explicit while keeping a useful small implementation possible. It builds on existing MIDI, notation, lyrics/Voice, audio, production, Take/Comp and editable-generation data.

## Six new specification families

**Musical Expression 1.0.0** describes scoped intent curves with versioned vocabulary, explicit scales/units and declared interpretation into concrete controls. Existing phrasing/vocal directions and protected constraints retain their meaning; an abstract intention is not a universal emotion measurement or an automatic edit.

**Portable DSP 1.0.0** defines fifteen public primitives and their graph, state, timing, parameter, voice and numerical rules. Production explicitly selects native or portable device processing. Retained-audio fallback remains a concrete native selection with honest provenance, not an automatic claim that every alternative sounds identical.

**Reproducibility 1.0.0** records exact artifacts/environments/processes, independent preservation/reproduction/equivalence/edit/constraint claims and separate observations. Native byte/JSON/PCM comparisons have explicit domains. Expected fixtures remain `not-run`; a seed or model name is not a cross-engine bit-reproduction guarantee.

**OSTF Lite 1.0.0** provides a compact song-authoring subset that expands deterministically into full Core 5.4. Section/chord timing, optional melody/lyrics, PPQ, defaults and IDs are defined. Collapse is strict or accompanied by an explicit loss report.

**Implementation Profile 1.0.0** declares exact modules, versions, actions, bounds, dependencies and coherent offers. Basic applications need not implement every advanced feature. Reading, preserving, editing, rendering, generation, conversion and exchange are separate capabilities.

**Efficient Exchange 1.0.0** defines thirteen operations for exact member inventories, bounded chunks, honest read fragments, byte-copy/literal recipes and staged atomic changes. It includes scope/protection, idempotency, stale-base rejection, discard races and uncertain-outcome recovery.

## Updated generation and production integration

Generative Music 1.1 can request or condition on actual Expression and Portable DSP data. Those kinds are structured/symbolic outputs; a graph-only request needs no dummy MIDI or WAV. Required finished audio still needs actual audio, and hybrid requests still need the requested alignment at the stated granularity.

Current musical snapshots/freshness include Expression/DSP as well as Score, Production and real musical dependencies. Parent generation/reproduction history remains separate. Generation Exchange 1.1 retains the existing ten-operation job/candidate/adoption contract. Efficient transfer does not replace a generation job or the exact ZIP identity of a bound request/result artifact.

Production 0.7 introduces explicit portable graph selection without changing channel/device order, audio ownership, Takes/Comps or native playback selection. A native plugin, portable graph and retained render are alternatives with declared capabilities; preservation does not imply arbitrary editing or identical processing.

## Version set and compatibility

- Core **5.4.0**, Production **0.7.0**, Distributed **0.7**, Manifest **1.4.0**, Plugin Context **1.4.0**.
- Generative Music and Generation Exchange **1.1.0**.
- Six new families at **1.0.0**; Common and the five inherited native profile schemas remain unchanged.
- **19 current schemas**, **44 total schema files**, including all **31 unchanged baseline schemas** and **13 new versioned schemas**.
- New native Expression/DSP/Reproducibility companions are optional. Lite remains separate input; native Score/OSTFP meanings remain explicit.
- Backward export creates a separate projection with actual alternatives and preservation/loss reporting. New data is not silently relabeled as native old-format content.
- Common EntityRef namespaces, Plugin Context mutation allowlists and Distributed authority remain unchanged.

## Included material and release scope

The package supplies twelve current normative source documents, complete current structural reference, integrated adopted manual, Japanese manual, authored native/source/protocol examples, source provenance, file inventory, SHA-256 metadata and publication text. The current set contains **13 physical example files**. Efficient Exchange includes **29 full illustrative envelopes across five scenarios**, covering all **13 operations**. Generation Exchange 1.1 includes **24 full illustrative envelopes across five scenarios**, covering all **10 operations**. Final outer-file counts and example inventory are recorded in [FILE_INDEX.md](FILE_INDEX.md), [EXAMPLES_GUIDE.md](docs/EXAMPLES_GUIDE.md) and [RELEASE_REPORT.md](docs/RELEASE_REPORT.md).

The exact [OSTF 5.3 archive](inherited/OSTF_5.3.0_GitHub_Release.zip) is preserved, including earlier history and examples. Historical reports retain their original scope.

**Verification was not performed, as requested by the publisher.** No 5.4 schema validator, tests, converter, AI/singing model, plugin, DSP renderer, service or interoperability trial was run. Synthetic/source fixtures and authored expected states are not measured implementation results. SDK interface contracts are supplied; working SDK binaries for JavaScript, Python, C++ and Rust are not claimed as shipped.

## Suggested GitHub metadata

**Release title**

```text
OSTF 5.4.0 — Portable Music & Interoperability
```

**Commit summary**

```text
Release OSTF 5.4.0 portable music and interoperability specification
```

**Repository description**

> Open Song Timeline Format 5.4: an open music-project standard for MIDI, notation, audio and editable generation, with expressive intent, portable DSP graphs, reproducibility evidence, lightweight song authoring and efficient, scoped data exchange.

**Suggested extended commit description**

```text
Add Musical Expression, Portable DSP, Reproducibility, OSTF Lite,
Implementation Profile and Efficient Exchange specifications.

Update Core/Production/package bindings and Generative Music/Exchange
integration for complete 5.4 musical state, explicit renderer selection,
structured expression/DSP output, scoped changes and truthful evidence.

Include normative specifications, versioned schemas, full reference,
integrated and Japanese manuals, authored examples and release metadata.
Preserve the exact OSTF 5.3 distribution and all baseline schemas.

Publish the written specification under the requested no-verification
scope; no runtime, DSP, generation or interoperability test is claimed.
```

Specification, schemas and original examples: **CC0 1.0**. Original documentation-generation code: **MIT**. GitHub upload, commit, tag and Release creation are not performed by preparing this package.

Support development: [Buy Me a Coffee](https://buymeacoffee.com/yohsukenak).
