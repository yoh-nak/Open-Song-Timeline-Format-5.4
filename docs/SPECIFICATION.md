# OSTF 5.4.0 — Portable Music & Interoperability

**Official written specification · 2026-11-26 · Release tag `v5.4.0`**

## 1. Purpose and authority

OSTF 5.4 extends the open music-project format with explicit expressive interpretation, public DSP graphs, scoped reproduction/evidence records, a small song-authoring form, modular implementation declarations and efficient data exchange. It builds on the existing Core, notation, lyrics/Voice, audio, production, Take/Comp and editable-generation contracts. Its goal is to let a simple application implement a useful subset while richer applications exchange precise musical data and processing conditions.

The exact versioned schemas govern structure. The current normative documents govern semantics, including units, dependency closure, identity, interpretation, processing, authority and state transitions that JSON Schema alone does not express. All unchanged 5.3 requirements remain normative in the [complete integrated manual](COMPLETE_MANUAL.md#baseline-5-3). Current amendments override only their identified subjects. Examples illustrate the contracts and do not replace normative rules.

This is a completed written-specification release under the publisher's instruction to omit verification. It does not itself execute a model, render audio, establish perceptual equivalence, certify an implementation or distribute working SDKs for every language.

## 2. Exact current family set

| Family | Current identification | Change |
|---|---|---|
| Score | `format:"OSTF"`, `version:"5.4.0"` | Current discriminator; existing Core musical owners retained |
| Production | `profile:"OSTF-Production-Session"`, `profileVersion:"0.7.0"` | Current Score binding and explicit native/portable device selection |
| Distributed | `profile:"OSTF-Distributed-Session-0.7"` | Current Score binding; inherited authority/state rules |
| OSTFP manifest | `packageFormat:"OSTFP"`, `packageVersion:"1.4.0"` | Current family combinations and optional new companion/resource roles |
| Plugin Context | `protocol:"OSTF-Plugin-Context"`, `protocolVersion:"1.4.0"` | Adds current Score support; inherited mutation allowlists retained |
| Generative Music | `profile:"OSTF-Generative-Music"`, `profileVersion:"1.1.0"` | Current contexts, Expression/DSP selections, outputs and conditioning |
| Generation Exchange | `protocol:"OSTF-Generation-Exchange"`, `protocolVersion:"1.1.0"` | Current shared generation records and unchanged ten-operation job contract |
| Musical Model, Notation, Interchange, Audio Model, Special Tracks | Existing profile version `1.0.0` | Unchanged native profile schemas |
| Common primitives | Existing Common 1.0 schema | Unchanged identities, references and primitives |
| Musical Expression | `profile:"OSTF-Musical-Expression"`, `profileVersion:"1.0.0"` | New optional native companion |
| Portable DSP | `profile:"OSTF-Portable-DSP"`, `profileVersion:"1.0.0"` | New optional native companion |
| Reproducibility | `profile:"OSTF-Reproducibility"`, `profileVersion:"1.0.0"` | New optional native companion |
| OSTF Lite | `format:"OSTF-Lite"`, `version:"1.0.0"` | New simplified input with exact Core expansion |
| Implementation Profile | `profile:"OSTF-Implementation-Profile"`, `profileVersion:"1.0.0"` | New independent capability/module declaration |
| Efficient Exchange | `protocol:"OSTF-Efficient-Exchange"`, `protocolVersion:"1.0.0"` | New bounded transfer and staged-change protocol |

The current structural reference covers **19 schemas**. The distribution retains all **31 baseline schemas** and adds **13 versioned schemas**, for **44 schema files** in total. A schema identifier URL identifies a resource; this release does not assert that every identifier URL is hosted.

The full active Score remains `.ostf`, and the native project remains `.ostfp`. All new native companions are optional. A minimal current Score need not contain a DSP graph, expression curve, evidence report, generation request or fabricated musical analysis. Lite is a distinct simplified source, not an alternative interpretation of an active native Score.

## 3. Canonical owners and optional companions

| Owner | Information that remains authoritative |
|---|---|
| Core Score and inherited native profiles | Musical timeline, harmony, notes/MIDI, notation, lyrics, Voices, phonetic/structural relationships, Track Directions and Special Tracks |
| Production and Audio Model | Actual audio assets, decoded-frame metadata, regions, acoustic objects/edit plans, mixer/routes/devices, automation and selected Takes/Comps |
| Musical Expression companion | Declared expressive vocabularies/scales, scoped curves, explicit interpretation plans and their traces |
| Portable DSP companion | Public processing graphs, primitive definitions, parameter mappings, reset conditions and declared retained-result alternatives |
| Generative Music companion | Frozen requests/contexts/capabilities, candidate results, assessments, editability requirements and adoption history |
| Reproducibility companion | Exact artifacts, environment/processing conditions, independent claims and actual or unrun observations |
| Implementation Profile | Implementation/module/action/version declarations, coherent offers, bounds and evidence references |
| Efficient Exchange | Transfer inventory, chunks/fragments and proposed/applied transaction records |

Manifest 1.4 recognizes native roles `expression`, `dsp`, `reproducibility` and current `generation`, with at most one active document of each role. New native Expression/DSP/Reproducibility documents require Score 5.4. A companion pins the exact current Score bytes; use of Production referents also pins the actual Production bytes. New resource bindings are `expressionResource`, `dspResource` and `reproducibilityResource`.

Implementation Profile, Lite and Efficient Exchange are standalone documents or recognized `supplement` documents. They do not become active Score owners. Existing Core `generation` metadata remains unchanged and is not repurposed as any of these companions.

Common `EntityRef` domains remain `core`, `model`, `notation`, `production` and `audio`. New companion-local IDs resolve in their own named registries. JSON Pointers identify locations in exact bound documents; they do not grant mutation authority or become persistent musical IDs.

## 4. Musical expression and interpretation

Musical Expression declares dimensions such as desired energy, tension, density or onset displacement with an exact vocabulary/version, definition, scale and unit. Relative intent is a contextual request; physical targets are requested values in declared units. Neither is automatically a measurement of emotion, loudness, perceptual success or actual performance.

Curves have explicit targets, clocks, applicability and interpolation. Existing Core phrasing, `vocalFreedom`, vocal expression curves, strict musical constraints and protected content retain their meaning. An abstract lane does not override them merely by being more recent or appearing later in an array.

Interpretation plans specify supported scalar mappings into proposed note, vocal or Production controls. Conflict policies, priorities, weights, rounding and out-of-domain behavior are explicit. Unresolved required conflicts remain unresolved; the implementation must not choose a convenient value silently. The result of interpretation is a proposal/trace until a host adopts a concrete authorized musical change.

The native companion participates in musical-state identity. Editing its bytes, including an embedded interpretation trace, changes that state. General observation history that should not modify the intent document belongs in Reproducibility. Exact vocabulary, timing, conflict and mapping rules are in [MUSICAL_EXPRESSION.md](MUSICAL_EXPRESSION.md).

## 5. Portable DSP and concrete renderer selection

Portable DSP defines fifteen public primitives: constant, gain, mix, matrix, biquad, delay, compressor, limiter, FIR, saturator, oscillator, sample player, envelope, audio multiplication and control multiplication. Their typed connections, input/output widths, scheduling, causal feedback, parameters, reset/replay, voice realization, compensation/tails and numerical model have concrete rules. Unsupported algorithms and resource limits remain explicit.

Samples and impulse responses use actual Production `audioSource` assets. Coefficients, state/evidence descriptions and other nonaudio data use the DSP resource registry; they do not create another playback source registry. Instrument graphs consume an explicitly realized note-event stream and do not silently invent a complete interpretation of arbitrary MIDI, tuning, sustain, articulation or voice behavior.

Production 0.7 devices may carry `portableDspGraphId` and `rendererSelection`. With a portable alternative present, the selected renderer is explicit. `native` requires a native plugin; `portable` requires the graph. A portable-only slot is supported without a fictitious plugin identifier. Only the selected renderer processes the slot. Native parameter names do not establish equivalence to portable graph parameters.

Retained audio can preserve a specific playable result through existing region/Take/Comp selection. A graph's alternative descriptor does not select, render or replay that audio, and a selected replacement must not double-play its covered source/processing chain. Native, portable and retained-audio alternatives can have different editing or acoustic properties. The profile defines its public algorithms, not the private internals of every commercial plugin. See [PORTABLE_DSP.md](PORTABLE_DSP.md).

## 6. Reproduction, evidence and uncertainty

Reproducibility separates preserved output, bit reproduction, numerical equivalence, semantic equivalence, perceptual evaluation, edit capability and constraint satisfaction. They are independent claims, not a single quality ladder. A file can preserve output exactly while its producing engine is unavailable; a generator can support lyric replacement without reproducing an earlier waveform byte-for-byte.

Claims bind exact artifacts and applicable selectors, conditions, process/environment records, method, scope and limitations. Native comparisons include stored byte equality, parsed JSON-value equality and explicitly bounded PCM error measures. An identified method or human protocol has its own exact definition and evidence. A seed/model name alone does not establish a cross-engine random sequence or identical output.

Actual observations distinguish `met`, `unmet`, `unknown` and `not-run`. An `authored-fixture` observation must be `not-run`; it may record an expected outcome but cannot carry a fabricated measurement or observed timestamp. A process recipe is distinct from an execution record. A successful parse, an authored graph or a stored comparison instruction is not a measured reproduction result.

Native DSP equations improve portability of processing meaning while actual numerical/byte claims still depend on identified conditions, elementary functions, decoding, accumulation and output encoding. Proprietary code, weights, licenses and unavailable state are not supplied by naming them. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

## 7. Small authoring and modular implementations

OSTF Lite expresses a constrained song subset: title, global tempo/meter/key, ordered full-bar sections, whole-bar chord patterns, one optional pitched track and optional untimed lyric text. It expands into ordinary Core 5.4 with exact field/omission/default/ID/timing rules and PPQ 960. Deterministic logical expansion does not prescribe one JSON serializer's byte representation.

Lite does not infer chord voicings, accompaniment, lyric alignment, a sound engine or an audio render. Unsupported timing and richer full-project data are not rounded or silently discarded. Strict collapse rejects unrepresentable content; a requested lossy projection reports the affected source data and preserves original identity where applicable. The complete rules are in [OSTF_LITE.md](OSTF_LITE.md).

Implementation Profile defines seven workflow modules and five orthogonal extension modules. Read, preserve, write, edit, render, generate, convert and exchange are independent actions. An implementation can support Basic reading without an audio engine or generation service. Bounded support, exact versions, dependencies and limits remain visible, and a coherent offer describes supported combinations.

Declarations and observed evidence remain distinct. Existing Generative Music engine offers are referenced rather than replaced by a second engine model. [IMPLEMENTATION_PROFILES.md](IMPLEMENTATION_PROFILES.md) and [SDK_CONTRACT.md](SDK_CONTRACT.md) define the module and language-neutral integration contracts. This specification does not claim to ship working SDK binaries in four languages.

## 8. Efficient exchange and scoped changes

Efficient Exchange identifies complete native member inventories, caches exact immutable blobs, transfers bounded chunks and supplies explicitly selected JSON fragments with coverage/omissions. A selected fragment is not a complete native project. Context supplied to an AI does not expand the write scope of its later proposal.

Byte-copy/literal recipes can assemble changed resources without resending unchanged content. They do not execute code or apply arbitrary patches to live mutable data. A proposal binds complete base/result musical snapshots, exact document/asset changes and allowed/protected subtrees. The host stages actual bytes and the complete result, then handles a separate commit under current authority and freshness.

The thirteen operations define monotonic transaction state, idempotency, missing resources, discard/commit races, stale-base rejection and unknown-outcome recovery. A ready staged proposal does not reserve the live base. A repeated accepted commit is not applied twice, and an unknown outcome must not trigger an automatic new-key duplicate.

Content-addressed reuse is storage reuse, not merging of entity IDs. Different assets/takes can intentionally use equal bytes. A reconstructed equivalent member inventory also does not reproduce a previously bound full ZIP hash. Generation Exchange's exact `requestProject`/`resultProject` archive identities require original ZIP bytes or exact byte reassembly. Details are in [EFFICIENT_EXCHANGE.md](EFFICIENT_EXCHANGE.md).

## 9. Generation integration and complete musical state

Generative Music 1.1 adds `expression` and `portable-dsp` to output/conditioning kinds and adds native `expression`/`dsp` pointer-document selections. Both new output kinds count as structured/symbolic results. A symbolic request can therefore ask for an actual graph or expression document without dummy MIDI notes or audio. An audio requirement still needs actual audio, and a hybrid request still needs audio, a symbolic result and its requested alignment.

A graph-to-render association only establishes its declared coarse relationship. It does not supply note/phoneme alignment or independent acoustic components unless those actual mappings/representations also exist. Existing required/preferred constraints, coverage, editability evidence and public-DSP versus engine-resynthesis distinctions remain unchanged. Arbitrary mixed recordings do not become perfectly separated by the existence of a graph or aligned notes.

History-free 5.4 contexts include actual Score, Production, active Expression/DSP and all genuine musical dependencies. They omit native generation/reproducibility/exchange history and history-only dependencies; the full parent retains that history. Writable bases, current candidate outputs and active generation contexts use 5.4. Older 5.2/5.3 contexts remain conditioning/history until explicitly migrated.

Base freshness compares all active musical owners and resolved dependency identity, not only the Score hash. Changing Expression/DSP changes the base. Appending independent parent generation/reproduction history or repacking equivalent container storage alone does not. Missing required semantics cannot be dropped merely to call a snapshot complete.

Generation Exchange 1.1 retains its ten job operations and original exact-request-byte, candidate-count, terminal-state, cancellation and adoption rules. Efficient transfer is an independent means of moving resources. [GENERATION_INTEGRATION.md](GENERATION_INTEGRATION.md) states every current amendment.

## 10. Host authority, adoption and compatibility

Parsing a document, receiving a resource, interpreting a lane, staging a graph or publishing a candidate does not itself authorize playback, plugin/model execution, network access or mutation. The host's existing policy may authorize automated operations; this release introduces no mandatory additional confirmation dialog. The same scope, closure, freshness and native reference rules apply to both automatic and interactive actions.

An adopted musical change publishes Score, Production, active Expression/DSP, assets, concrete selection and required owner/history updates coherently. Later user changes are preserved or reconciled explicitly under a new base. Plugin Context mutation allowlists and Distributed performance authority remain unchanged. A quality override cannot fabricate an unavailable capability or bypass structural/base integrity.

Upgrade/backward export is explicit. Old readers are not assumed to understand new family discriminators or native companions. A portable-only selected device needs an actual representable alternative/render or a reported inability to export faithful processing. Opaque preservation is distinct from native interpretation. Earlier lyrics/Voice/Special Tracks conversion rules remain inherited, without claiming that all 5.4 data is representable in 4.x.

The exact 5.3 distribution and its 31 schemas are retained unchanged. [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md) defines concrete combinations and conversion obligations. [CONFORMANCE.md](CONFORMANCE.md) defines truthful feature/readiness claims.

## 11. Normative document map

The twelve current normative sources are this specification, [Musical Expression](MUSICAL_EXPRESSION.md), [Portable DSP](PORTABLE_DSP.md), [Reproducibility](REPRODUCIBILITY.md), [OSTF Lite](OSTF_LITE.md), [Implementation Profile](IMPLEMENTATION_PROFILES.md), [Efficient Exchange](EFFICIENT_EXCHANGE.md), [SDK contract](SDK_CONTRACT.md), [Generation integration](GENERATION_INTEGRATION.md), [Package and migration](PACKAGE_AND_MIGRATION.md), [Conformance](CONFORMANCE.md), and [References](REFERENCES.md).

The [complete manual](COMPLETE_MANUAL.md) assembles current and adopted normative texts. The [Japanese manual](COMPLETE_MANUAL.ja.md), [full structural reference](PARAMETER_REFERENCE.md), [example guide](EXAMPLES_GUIDE.md) and machine-readable coverage/catalog provide complementary reading paths. Structural counts document declarations and conditional repetitions; they do not measure musical quality or application compatibility.

## 12. Publication boundary

The publisher authorizes release of this written specification without validation or testing. No schema validator, test suite, converter, generation model, singing engine, native plugin, DSP renderer, service or interoperability trial was run for this release. Examples and their expected observations/states are authored fixtures; real file hashes and byte lengths are packaging data, not executed behavior or measured quality evidence.

The distribution is assembled within the requested 100-file outer repository convention. Native OSTFP files and the exact historical ZIP are each one repository file; their internal members remain packaged data. [RELEASE_REPORT.md](RELEASE_REPORT.md) and [FILE_INDEX.md](../FILE_INDEX.md) give the final inventory and scope. Generating this package does not itself create a GitHub commit, tag or Release.
