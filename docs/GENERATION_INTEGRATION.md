# OSTF 5.4 — Generation and portable music integration

**Normative amendments to Generative Music and Generation Exchange · 2026-11-26**

Current schemas: [Generative Music 1.1](../schema/ostf-generative-music-1.1.schema.json) and [Generation Exchange 1.1](../schema/ostf-generation-exchange-1.1.schema.json). The complete adopted 1.0 normative bodies are in [COMPLETE_MANUAL.md](COMPLETE_MANUAL.md#baseline-5-3). This document specifies every 1.1 amendment; all unamended 1.0 requirements remain applicable.

## 1. Existing generation remains the foundation

Generative Music 1.0 already defines immutable requests, coherent engine offers, required/preferred outputs, operations, editing contracts, conditions, observations, candidate assessment and explicit adoption. Generation Exchange 1.0 already defines exact request bytes, immutable full-project artifacts, idempotency, ordered states, cancellation and candidate publication. 5.4 does not claim these concepts as new.

Generative Music 1.1 retains the existing record shapes while binding the current Score 5.4/Production 0.7 pair and explicitly supporting native Musical Expression and Portable DSP data. The same source ownership, waveform editability, polyphonic limitations, stale-base protection and atomic adoption requirements continue. A recipe capable of generating sound is not itself a supplied playable audio result.

## 2. Exact version amendments

| Item | Current rule |
|---|---|
| Generative root | `profile:"OSTF-Generative-Music"`, `profileVersion:"1.1.0"` |
| Root Score reference | Production 0.7 `$defs/score`, exact `formatVersion:"5.4.0"` |
| Generation Exchange root | `protocol:"OSTF-Generation-Exchange"`, `protocolVersion:"1.1.0"` |
| Exchange shared records | Reference Generative Music 1.1 Request/EngineCapability/Candidate definitions |
| Manifest generation descriptor | Role `generation`, family `OSTF-Generative-Music`, version `1.1.0` for Score 5.4 |
| Writable Request base, Candidate output, active context | Score 5.4, with current native companion versions |
| Earlier Context snapshots | Score 5.2 or 5.3 may be retained for conditioning/history; explicitly migrate before using as a writable current base |

Older profile 1.0 records are not relabeled in place. Conversion reconciles bound document bytes, context resources, capability versions, request identity and dependent references. Preserve the original archive and history if their exact original assertions matter.

## 3. New structured outputs and conditioning

`OutputKind` and `ConditioningKind` additionally permit `expression` and `portable-dsp`.

- `expression` output is actual data in the native Musical Expression companion. A prompt saying “emotional” is not a substitute for the requested scoped vocabulary/lanes or interpretation data.
- `portable-dsp` output is actual graph data in the native Portable DSP companion, with necessary source/coefficient dependencies and any required Production device selection. A proprietary plugin name or unbound parameter list is not a portable graph.
- Conditioning of these kinds points to exact bound-context data or immutable resources with an explicit declared interpretation. Unavailable or unsupported conditions remain visible.

Both new output kinds count as symbolic/structured results in the existing output-mode rules. `audio` requires audio and cannot simultaneously require symbolic outputs; optional symbolic outputs remain allowed. `symbolic` requires at least one supported symbolic kind, including the new kinds, and cannot require audio. `hybrid` requires audio, a symbolic kind and an actual alignment output. The existing required/preferred distinction remains unchanged.

A graph-only symbolic request does not need fabricated MIDI notes or a dummy WAV. A user asking for finished audio still requires actual selected audio assets. A graph plus source samples does not automatically satisfy that audio requirement until the requested materialization exists.

Candidate outputs continue to name their requirement IDs, actual native selections and coverage. Returning a graph for a requirement to return finished audio is unmet. Returning a general intent label for required note-aligned expressive control is unmet or unknown. Required unsupported, unknown or not-applicable conditions cannot be silently downgraded to preferences.

## 4. Companion selections and musical identities

`PointerSelection.document` now accepts `expression` and `dsp` in addition to `score` and `production`. Each name resolves the single native companion inside the named immutable Context. A missing companion is an unresolved selection, not an empty replacement document.

JSON Pointers retain their role as locations inside exact pinned documents. They do not become Common EntityRefs or stable musical identities. Native Expression/DSP local IDs use their own registries; Common domains remain unchanged. Whole-project selection includes all current musical owners in the snapshot.

Selection-list union/intersection rules, finite performance-plan/Visit scoping and source/audio coordinate distinctions remain inherited. The addition of a DSP graph does not change a note's source-local or source-global clock. An Expression lane in a Visit does not by itself materialize occurrence-specific audio; the inherited supported selection/Take/Comp mechanism still does that.

## 5. Complete musical context and freshness

A history-free 5.4 context contains the actual Score, optional Production, active native Expression and Portable DSP companions, and every genuine musical dependency. Exact inner document hashes and binding agreement remain required. Native generation and reproducibility companions, generation/efficient-exchange messages and history-only dependencies are omitted from this musical projection. The parent full project keeps those histories.

The active Context must describe the same active music as the parent project. Comparison includes exact Score/Production bytes, the presence and exact bytes of active Expression/DSP, their family/version/identity and resolved resources. A context with the same Score and Production but an older Expression lane or DSP graph is not the same musical base.

Renaming or reordering transport storage is not a musical edit when all logical owners and resolved musical bytes remain the same. A new ZIP compression result may therefore have a different immutable resource digest while expressing the same musical state. The new archive must still retain its own correct digest; archive identity and musical-state equivalence are separate comparisons.

Appending independent generation/reproduction history does not make a Request base stale. Editing the actual bytes of a native Expression document does, including reports embedded in that musical companion. General observation history should therefore use the separate Reproducibility profile when it is not part of the musical interpretation document.

An unknown document required to interpret current music cannot simply be dropped to obtain a convenient closure. Preserve it through its inherited owner where the semantics are understood, or report that a complete supported musical snapshot cannot be produced. External/unavailable music dependencies are not silently represented as a closed usable context.

## 6. Interpretation and actual editing

Expression lanes describe declared intent scales and scope. An interpretation can propose concrete controls, but it does not silently rewrite Core MIDI events, phrasing directions, lyric/Voice owners or Production automation. Required concrete constraints and protected user edits retain priority. Ambiguous conflicts remain unresolved until an explicit interpretation/adoption decision resolves them.

Portable DSP supplies public processing definitions and parameter mappings. Native/portable device selection is explicit in Production 0.7. A graph is not a claim that an unrelated native plugin renders identically. Existing public Audio Model pitch/time edit operations retain their 5.2 semantics; the new DSP graph does not retroactively make a mixed recording independently editable by note.

Engine resynthesis still requires the actual identified engine/state/capabilities. A portable synthesizer graph can satisfy only the operations its implementation and supplied representations support. An oscillator or sampler definition alone does not establish arbitrary lyric replacement, independent source separation or perceptually identical voice continuation.

## 7. Alignment and hybrid results

Alignment is actual native relationship data appropriate to the requested granularity. Existing Musical Model, Notation, lyrics/phoneme and Audio Model mappings retain their ownership and meanings. A native DSP relationship between a graph and a retained render can establish only its explicitly declared graph/output relationship; it does not establish note, syllable, phoneme or frame alignment beyond the data actually supplied.

For a hybrid graph/audio result, an engine may provide a coarse graph-to-result relationship at graph/project granularity using the native DSP result descriptors and exact audio references. If the request demands note- or phoneme-level correspondence, those native mappings must additionally exist and satisfy the declared target universe. A broad render association cannot be relabeled as complete fine-grained alignment.

Preserved output, an alignment, an interpretation proposal and a usable independent acoustic component remain different facts. Coverage must not shrink to the easy/detected subset before claiming completeness.

## 8. Evidence and reproducibility integration

Existing `ReproducibilityRequest.mode` values remain `stored-output`, `same-engine-best-effort` and `same-engine-deterministic`. No new universal determinism promise is attached to a seed. An engine can provide Reproducibility 1.0 artifacts to describe exact environment, recipe, dependencies and observations in greater detail.

Reproducibility claims do not replace required Generative Music assessments. A provider declaration, a fixture's expected result and an executed measurement remain distinct. A real observation may support the corresponding assessment only for its exact targets, criteria and conditions. An absent/unrun observation cannot be described as a measured pass.

Both profiles may bind the same independent evidence artifact, with their existing resource descriptors. Avoid reciprocal digest cycles involving enclosing documents. Reproducibility's contextual generation IDs can link records without making a report require its own hash. No report grants extra write authority or makes a stale candidate current.

## 9. Efficient transfer is separate from generation jobs

Generation Exchange 1.1 retains the same ten operations: capabilitiesRequest, capabilitiesResponse, submit, submission, statusRequest, jobState, cancel, cancellation, candidate and diagnostic. Exact Request UTF-8 bytes, object-view agreement, candidate-count semantics, sequence ordering, idempotency scope and terminal-state rules are unchanged.

Efficient Exchange can retrieve immutable blobs and avoid retransmitting unchanged resources. It does not replace the generation job state machine or authorize result adoption. An efficiently transported fragment is still not a complete generation input project unless the necessary native closure is reconstructed and identified.

Generation Exchange `requestProject` and `resultProject` bind exact full OSTFP archive bytes. Equivalent member inventories or a newly repacked ZIP do not automatically have the same archive SHA-256. Transfer the original archive as a blob, or use an exact byte-reassembly recipe and obtain its specified final bytes. Do not substitute a merely equivalent musical snapshot for the bound full artifact.

The request artifact contains the frozen Request, selected capability/offer and resource/context closure. The result artifact contains the actual Candidate and complete candidate output/context closure. Their native history-free context resources remain separate from these full artifacts.

## 10. Adoption and unsupported receivers

An adopted 5.4 candidate publishes the actual Score, Production, selected device renderer, Expression/DSP documents, assets, relevant concrete audio selection and generation history as one coherent host transaction. References resolve against the committed state. Later user edits cannot be silently overwritten. A rejected candidate remains preserved without altering active music.

A receiver can preserve optional unfamiliar companions and play an available selected render according to the existing rules. It must report unsupported requested editing, interpretation, graph rendering or regeneration instead of pretending that parsing the profile establishes those capabilities. Required semantics may block the claimed operation even when bytes can be retained.

Plugin Context mutation allowlists and Distributed authority remain unchanged. Host policy may already authorize automatic adoption; the specification does not impose a new interactive approval prompt. It does require the same integrity, closure, freshness and scope rules for automated and interactive use.
