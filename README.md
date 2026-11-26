# Open Song Timeline Format 5.4.0

## Portable Music & Interoperability

**Official written specification · 2026-11-26 · Tag `v5.4.0`**

**OSTF** is an open format for sharing musical structure, harmony, MIDI, notation, lyrics, vocals, audio and production state. OSTF 5.4 adds explicit musical-expression interpretation, public DSP graphs, reproducibility evidence, lightweight song authoring, modular implementation declarations and efficient scoped exchange. It extends the editable-generation contracts introduced in 5.3 while keeping existing musical data in their established owners.

A small chord application can support a limited reading/writing workflow. A richer host can exchange notes, singing requests, actual audio, processing graphs and editing requirements with identified engines. Stored output, interpretable processing, usable editing and demonstrated reproduction remain separate capabilities.

### Start here

- [日本語マニュアル](docs/COMPLETE_MANUAL.ja.md)
- [Complete integrated normative manual](docs/COMPLETE_MANUAL.md)
- [Complete parameter and constraint reference](docs/PARAMETER_REFERENCE.md)
- [Authored examples and workflows](docs/EXAMPLES_GUIDE.md)
- [Publication report](docs/RELEASE_REPORT.md)
- [Complete file index](FILE_INDEX.md)

## What is new in 5.4

| Area | Defined behavior |
|---|---|
| Musical Expression 1.0 | Versioned intent vocabularies, scoped curves, explicit units, numerical interpretations and conflict reports |
| Portable DSP 1.0 | Fifteen public primitives, typed graphs, causal scheduling, parameter mappings, reset/replay, voice realization and explicit renderer alternatives |
| Reproducibility 1.0 | Exact artifacts/environments/processes, independent claims, native comparison criteria and actual versus unrun observations |
| OSTF Lite 1.0 | A small song form with deterministic Core expansion and explicit strict/loss-reporting collapse |
| Implementation Profile 1.0 | Seven workflow modules plus five independent extension modules; separate read/preserve/write/edit/render/generate/convert/exchange actions |
| Efficient Exchange 1.0 | Complete member inventories, bounded chunks, honest fragments, byte recipes and staged exact-base transactions |
| Generation integration | Expression/DSP output and conditioning, corresponding context selections, and freshness covering all active musical owners |

The new native Expression, DSP and Reproducibility companions are optional. A minimal full Score needs no new data. Lite is a separately identified source that expands into ordinary Core; it never silently replaces the native Score inside an OSTFP.

## A small authoring example

```json
{
  "format": "OSTF-Lite",
  "version": "1.0.0",
  "title": "My Song",
  "tempo": 128,
  "key": "Am",
  "sections": [
    {"name": "Verse", "bars": 8, "chords": ["Am", "F", "C", "G"]},
    {"name": "Chorus", "bars": 8, "chords": ["F", "G", "Am", "Am"]}
  ]
}
```

Lite 1.0 gives this input precise meaning: the omitted meter is 4/4, each chord element occupies one bar, and each four-element pattern repeats twice in its eight-bar section. Expansion uses PPQ 960 and defined identities/omissions. It does not invent chord voicings, audio, accompaniment or lyric alignment. The full [Lite specification](docs/OSTF_LITE.md) also covers one optional melodic track, exact supported rational note positions, untimed lyrics and conversion loss.

## Processing and generation remain explicit

A Portable DSP graph describes its public algorithms; it does not reproduce the internals of every vendor plugin. Production selects one native or portable device representation. A retained render is selected through existing region/Take/Comp rules, without replaying the covered source or effect chain twice.

Generative Music 1.1 can request actual Expression or Portable DSP data as structured outputs or conditioning. Audio generation still works without a MIDI intermediary. A finished-audio requirement needs actual audio bytes, and a hybrid request still needs its requested audio/structured relationship. A graph, pitch label or aligned note alone does not establish independent acoustic editability.

Reproducibility separates byte preservation, process reruns, numerical/semantic agreement, perceptual evaluation and edit/constraint claims. Expected fixtures and self-declarations are not measured passes. A seed or model name is insufficient to promise identical output across implementations.

## Current document families

| Family | Current version |
|---|---|
| Score | 5.4.0 |
| Production | 0.7.0 |
| Distributed | 0.7 |
| OSTFP Manifest | 1.4.0 |
| Plugin Context | 1.4.0 |
| Generative Music / Generation Exchange | 1.1.0 |
| Musical Expression / Portable DSP / Reproducibility | 1.0.0 |
| OSTF Lite / Implementation Profile / Efficient Exchange | 1.0.0 |
| Common and five inherited native profiles | Existing 1.0 schemas |

The full current reference covers **19 schemas**. All **31 schemas from 5.3** remain unchanged; **13 new versioned schemas** bring the distribution to **44 schema files**. Core Track Directions, notation, lyrics/Voices/Special Tracks, public Audio Model operations, Takes/Comps and existing plugin/distributed authority continue under their retained contracts.

## Current normative documents

1. [Specification overview](docs/SPECIFICATION.md)
2. [Musical Expression](docs/MUSICAL_EXPRESSION.md)
3. [Portable DSP](docs/PORTABLE_DSP.md)
4. [Reproducibility](docs/REPRODUCIBILITY.md)
5. [OSTF Lite](docs/OSTF_LITE.md)
6. [Implementation profiles](docs/IMPLEMENTATION_PROFILES.md)
7. [Efficient Exchange](docs/EFFICIENT_EXCHANGE.md)
8. [Language-neutral SDK contract](docs/SDK_CONTRACT.md)
9. [Generation integration and 1.1 amendments](docs/GENERATION_INTEGRATION.md)
10. [Package and migration](docs/PACKAGE_AND_MIGRATION.md)
11. [Conformance and truthful claims](docs/CONFORMANCE.md)
12. [References](docs/REFERENCES.md)

The complete adopted 5.3 manual and earlier normative bodies are incorporated in [COMPLETE_MANUAL.md](docs/COMPLETE_MANUAL.md#baseline-5-3). The exact [5.3 release archive](inherited/OSTF_5.3.0_GitHub_Release.zip) preserves its original examples and history. Historical reports retain their original version scope.

## Examples and publication scope

The current examples cover Lite source/full-Core representation, expressive interpretation, a portable processing plan, explicit retained-audio fallback, conversion loss, a small implementation declaration, efficient transfer/transactions, and reproduction/generation integration. Efficient Exchange has **29 complete illustrative envelopes across five scenarios, covering all 13 operations**. The [example guide](docs/EXAMPLES_GUIDE.md) and catalog state each file's exact scope.

Audio fixtures are original synthetic source/illustrative material. A graph plan is not labeled as a processed output; a retained fallback is not claimed to have been generated by an unexecuted plugin. A Reproducibility fixture remains `not-run`. The SDK document supplies interface responsibilities; it does not ship working JavaScript/Python/C++/Rust SDK implementations.

**Verification was not performed, as requested by the publisher.** No 5.4 schema validator, tests, converter, AI/singing engine, plugin/DSP renderer, service or interoperability trial was run. The written specification, schemas, manuals, authored examples and publication metadata are the deliverables. [RELEASE_REPORT.md](docs/RELEASE_REPORT.md) records the precise boundary.

The distribution follows the requested **100-file outer repository limit**. An `.ostfp` and the exact historical ZIP each count as one repository file; their packaged members are not separate repository upload entries. Final counts are in [FILE_INDEX.md](FILE_INDEX.md).

## Regenerate documentation

The documentation generators use Python's standard library:

```sh
python3 tools/build_reference.py
python3 tools/build_manual.py
```

They write the complete structural reference/coverage inventory and integrated normative manual. They do not execute music engines or validate example/implementation behavior. Refresh publication checksums after changing generated files.

## Publication and licenses

Extract the release ZIP into the intended repository root while preserving `docs`, `schema`, `examples`, `inherited` and `tools`. Use tag **`v5.4.0`** and [RELEASE_NOTES.md](RELEASE_NOTES.md). GitHub upload, commit, tag and Release creation are separate publication actions and are not performed by preparing this package.

Publisher-controlled specification, schemas and original examples: **CC0 1.0**, [LICENSE](LICENSE). Original documentation-generation code: **MIT**, [LICENSE-CODE](LICENSE-CODE). See [LICENSE-POLICY.md](LICENSE-POLICY.md) and [NOTICE.md](NOTICE.md) for inherited and external material.

### Support development

OSTF is an open specification by Yohsuke Nakano. **Support continued development at [Buy Me a Coffee](https://buymeacoffee.com/yohsukenak).**
