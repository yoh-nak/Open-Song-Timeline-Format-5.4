# OSTF Implementation Profile 1.0

**Normative · OSTF 5.4.0 · 2026-11-26**

Schema: [ostf-implementation-profile-1.0.schema.json](../schema/ostf-implementation-profile-1.0.schema.json).

## 1. Purpose and boundary

An Implementation Profile describes what one identified implementation can do with particular OSTF document versions. A chord viewer can implement a small reader without implementing a DAW, audio analysis, singing synthesis or a remote generation service. Support is declared for individual actions and coherent combinations of modules. There is no mandatory ladder from Basic through Generative.

This document does not certify a program. A declaration, an expected example, a recorded observation and the current availability of a dependency are different facts. A reader that recognizes an audio-edit instruction does not necessarily execute it. A generator that creates a playable mix does not necessarily provide independently editable notes. Those distinctions already exist in the inherited Audio Model and Generative Music contracts and remain normative.

The new profile supplements existing declarations. It does not replace Core requirements, Track Directions, Musical Expression interpretation, Generative Music `EngineCapability`/`EngineOffer`, or a host's authorization policy. No claim grants file access, plugin-loading permission or mutation authority.

## 2. Document identity and fields

The root has `profile:"OSTF-Implementation-Profile"`, `profileVersion:"1.0.0"`, a document-local `id`, `implementation`, `claims`, `offers`, and `dependencies`. `extensions` is optional. It is a standalone JSON document or an OSTFP manifest `supplement`; it is not a new active musical owner.

| Field | Normative meaning |
|---|---|
| `implementation` | Stable implementation identifier, display name and exact version; optional vendor/build information. A name is not authenticated identity. |
| `claims[]` | Individually identified assertions for one module, exact family versions, actions and scope. |
| `offers[]` | Explicit combinations that the identified implementation supports together. |
| `dependencies[]` | Identified engines, models, plugins, resources, environments or permissions needed by claims/offers, with present availability. |
| `extensions` | Inherited optional extension mechanism; unknown required semantics must not be considered supported. |

Claim, offer and dependency IDs are unique within their respective collections. All local references resolve in this exact document. A capability snapshot referenced by a transaction is immutable: a change of implementation version, availability, scope, limits or evidence produces new document bytes and a new digest. A caller must not retarget a bound artifact URI to the latest file and keep using an earlier claim.

## 3. Actions are independent

The exact public actions are the following. A claim lists only actions that it asserts. Neither the module name nor an omitted action implies support.

| Action | Minimum obligation within the declared scope |
|---|---|
| `read` | Parse the supported version and correctly interpret the selected module's data, units, references, applicability and unknown-required-feature conditions. It does not imply playback or mutation. |
| `preserve` | Retain supported and unsupported material needed for faithful later use, including identifiers, resource bytes and opaque data. Untouched exact-byte documents retain their bytes; an explicitly rewritten document must rebind affected hashes. Preservation is not interpretation. |
| `write` | Create a structurally and semantically coherent new document/project within the declared scope, with actual resolvable dependencies and exact version identifiers. It does not promise faithful conversion from every input. |
| `edit` | Apply an authorized change to existing supported content while preserving material outside scope and maintaining references, resource identity and applicable history. No unnoticed loss of unsupported data is allowed. |
| `render` | Produce the module's defined materialized result using the exact supported interpretation/processor and available dependencies. Reading a plan or preserving a render is insufficient. Output kind and processor limits must be explicit. |
| `generate` | Fulfil a Generative Music request under one concrete frozen engine offer and report actual results, limitations and assessments. A generic Implementation Profile cannot replace that engine offer. |
| `convert` | Perform a declared conversion direction and report loss, unsupported structures and changed representation. A preserved source attachment does not make an otherwise lossy conversion lossless. |
| `exchange` | Implement the corresponding exchange protocol's message and state obligations, including bounded data transfer, failure handling and authorization boundaries. It does not by itself authorize edits. |

`render` is meaningful for actual audio/production/portable-DSP realization and for an explicitly named notation presentation implementation. No standardized audio rendering algorithm is implied by Basic or MIDI alone. An abstract expression interpreter may advertise a bounded rendering interpretation with the exact mapping/processor identified; it cannot advertise universally correct emotional realization. `generate` requires Generative Music support. The protocol actions of `generative` and `efficient-exchange` refer to their different protocols and are not interchangeable.

A complete `preserve` claim cannot silently drop a field merely because the implementation does not interpret it. A complete `edit` claim implies the ability to preserve material outside its edit scope, even if preservation is also listed as a separate externally useful action. A reader that intentionally keeps only a supported subset must identify that behavior as bounded extraction/conversion; it must not claim preservation of the original project.

## 4. Seven primary workflow modules

`moduleVersion:"1.0.0"` identifies this module-contract revision. It is independent of the versions of the contained document families. The following table defines the current minimum semantic subject matter. Each module/action is assessed separately.

| Module | Minimum subject matter for complete reading/preservation | Additional action obligations |
|---|---|---|
| `basic` | Core 5.4 headers, PPQ, song metadata, source timeline sections and tempo/meter/key changes, harmony, stable IDs and resource ownership; unsupported other content remains visible as unsupported and preservable. | Writing produces a valid Core with all required collections. Editing preserves unrelated tracks, lyrics, profiles and resources. No melody or audio generation is implied. |
| `midi` | Basic time/identity rules plus Core tracks, clips, notes, sound slots, MIDI channel/port and supported MIDI expression data, including the inherited CC/PC/bend/pressure and event-order rules. | Editing/convert must respect clip-local versus source-global positions, event identity and explicit mapping/loss. Musical event realization does not select or reproduce a sound engine automatically. |
| `notation` | The current Musical Model and Notation structures, rational notation clocks, voices, written/sounding relationships and their mappings to Core; applicable Interchange provenance and loss records. | Writing/editing maintains notation relationships. Conversion states its direction, such as MusicXML import/export, and actual supported constructs. Rendering names a notation layout implementation; no universal engraving identity is implied. |
| `vocal` | Canonical Core lyrics, lyric units and alignments, Voices/phonetic information in their existing owners, and Special Tracks lyric/vocal/chorus references. | Editing keeps shared lyrics/Voices and dependent alignments coherent. Reading or exporting this data is not a claim to synthesize singing. Actual sung output requires generation/render capabilities and dependencies. |
| `audio` | Production audio-source descriptors, decoded-frame metadata, audio regions, and the complete Audio Model representation/edit-plan semantics in scope. | Rendering or editing must identify which audio operations and domains are executable. Note labels, F0 curves or note alignments do not establish source isolation. Unsupported operations remain preserved and disclosed. |
| `production` | Production channels, device slots, routes, sends, automation, sidechains, Takes/Comps and selection rules; active material and inactive alternatives are distinguished. | Rendering needs actual processors/assets and supported timing. Portable DSP is separately declared. Editing must avoid duplicate playback and preserve exact Score/Production bindings. |
| `generative` | Generative Music 1.1 contexts, resources, requests, offers, candidates, coverage, assessments, editability and adoption records. | Generation binds an actual `EngineCapability` and one `EngineOffer`; exchange implements Generation Exchange 1.1; adoption/editing also requires host authority and all affected music-module capabilities. |

These are workflow groupings, not alternative file formats. A native `.ostf` still has the required Core collections even when a Basic writer leaves tracks or lyric collections empty. A notation or audio reader may open a package with a minimal Core without claiming a MIDI editor. A generative client can create requests and receive candidates without claiming a local model or adopting those candidates.

## 5. Five orthogonal extension modules

| Module | Complete module/action contract |
|---|---|
| `expression` | Musical Expression 1.0 data, vocabulary identity, curve units/clock, scope, conflict rules and declared interpretation. An interpreter may be bounded to certain vocabularies or mappings and must say so. |
| `portable-dsp` | Portable DSP 1.0 graph, node, port, state, parameter, time, latency, fallback and numerical semantics. A renderer supporting only part of the mandatory primitive repertoire has bounded scope and lists that repertoire. |
| `reproducibility` | Reproducibility 1.0 artifacts, claims, conditions and observations, including the distinction between expected and actually observed results. Recording these objects does not establish a reproduction claim. |
| `lite` | OSTF Lite 1.0 syntax and its exact expansion/collapse rules. `lite.expand` and `lite.collapse` are feature identifiers for conversion directions. Supporting only expansion is a bounded convert claim. |
| `efficient-exchange` | Efficient Exchange 1.0 inventories, resource chunks, fragments, byte recipes and staged transaction states. Reading a fragment or caching resources does not imply committing music changes. |

Optional features may be listed in `featureIds`. Defined identifiers from the applicable normative profile retain their original meaning. A private identifier must use a collision-resistant implementer namespace and must not be interpreted as a native feature merely because it resembles one. An unrecognized requested feature remains unsupported/unknown until an explicit adapter interprets it.

## 6. Family/version declaration

Every claim lists exact supported family versions in `families`. No wildcard, semantic-version range or `latest` alias is an exact supported version. A claim for a 5.4 writable project must name Core `OSTF` version `5.4.0`; other actual document families use the versions required by the current package combination.

The standard capability-family names for embedded profiles are `OSTF-Musical-Model`, `OSTF-Notation`, `OSTF-Interchange`, `OSTF-Audio-Model` and `OSTF-Special-Tracks`, each with profile version `1.0.0`. These capability names do not insert a `profile` discriminator into an embedded object. Shared Common 1.0 definitions are structural dependencies, not an additional native document that every file must contain.

Current standalone/companion names include `OSTF-Production-Session` (`0.7.0`), `OSTF-Distributed-Session-0.7` (`0.7`), `OSTF-Plugin-Context` (`1.4.0`), `OSTFP` (`1.4.0`), `OSTF-Generative-Music` (`1.1.0`), `OSTF-Generation-Exchange` (`1.1.0`), and the six new 1.0 families identified in the current specification. The Lite family's capability name is `OSTF-Lite`.

A claim need only name the families relevant to its actions. Nevertheless, it cannot claim complete native package editing while omitting support for a required active companion whose semantics affect that edit. An implementation may preserve such a companion byte-for-byte and offer a smaller authorized edit that cannot affect it; otherwise it must reject or report the unsupported requirement. Claims for older versions are permitted but must name those exact versions and use their own contracts, not retroactively impose the 5.4 meaning.

## 7. Complete scope, bounded scope and limits

`scope:"complete"` means the entire declared module/action contract for the listed family versions, subject to explicit resource bounds and dependencies. It never means every OSTF module. `scope:"bounded"` requires at least one limitation explaining the missing subject matter, operations, vocabulary, domain or conversion direction. A bounded implementation must not present itself as an unqualified complete implementation of that module/action.

Numeric limits include project/asset sizes, JSON depth, track/node/frame/job counts and chunk size. Supported sample-rate and channel-count lists are explicit sets. An omitted limit means that no portable limit assertion has been made; it does not promise infinite capacity. A receiver may impose stricter operational quotas and must return a clear limit failure rather than truncate silently.

Byte limits count unencoded original bytes unless a protocol specifically states otherwise. Frame limits count multichannel sample frames. A list of channel counts does not change the mono/stereo constraints of native Production. Internal DSP channels remain governed by Portable DSP. A frame limit is not a duration promise until the relevant sample rate is known.

Limits do not permit inconsistent combinations. An engine's supported sample rates, language set, editable output domains and maximum duration must be satisfied together under one actual offer. A consumer must not take a rate from one offer and an editing method from a different offer to invent a third capability.

## 8. Dependencies and coherent offers

Each dependency has an ID, kind, identifier and `availability` of `available`, `unavailable` or `unknown`; exact version or artifact identity may be supplied. A stored availability value describes the captured capability snapshot. The receiving environment must determine current availability before execution. An unavailable model can leave a stored waveform playable while resynthesis is unavailable.

An offer references the claims and dependencies jointly supported. Its optional limits further constrain the referenced claims; they cannot silently relax a claim or contradict it. Repeated dimensions use the stricter compatible limit or intersection. An empty intersection makes the offer unusable for that combination. Claims not referenced by an offer must not be combined through inference.

`generationOffers[]` references exact Generative Music document bytes, an `engineCapabilityId` and `offerId`. When executing generation, the actual capability object, offer and their dependencies must be resolved and frozen in the Generative Music request context according to that profile. The Implementation Profile is an index to that authority, not a replacement engine model. An offer listing `generate` without a resolvable concrete generation offer is insufficient to execute a generation request.

Capability availability, authenticated user authority and copyright/license information are separate. `kind:"permission"` reports a needed permission but neither the stored identifier nor `available` grants it. An existing host policy may authorize execution or automatic adoption without a new prompt. This profile introduces no mandatory interactive approval step.

## 9. Evidence and truthful reporting

`basis` has three exact values:

- `self-declared`: the implementer asserts the claim. This is not a measurement or certification.
- `authored-fixture`: the record illustrates the format. It is not evidence of a running implementation.
- `reported-observation`: at least one evidence reference identifies a real observation/report supporting the assertion. Support remains limited to the observed conditions and cases.

Each evidence reference binds an artifact's exact SHA-256, byte length and media type, with an optional locator, plus `recordType` and local `recordId`. Reproducibility `claim` and `observation` records keep their distinct meanings. An external report may use its own documented record namespace; its interpretation must be explicit. A reference to a claim alone cannot establish a reported observation. An authored expected fixture cannot be relabeled as a measured result by placing its ID in an evidence list.

The receiver resolves the report under its normal access policy, confirms the bound bytes and reads the referenced record. It must not infer trust from an implementation's display name, URL or a bare evidence identifier. Unknown, inaccessible, stale, contradictory or out-of-scope evidence cannot silently establish success. One successful observation does not justify universal input coverage, perfect source separation or bit-identical processing on every machine.

This separation allows useful unverified declarations and expected examples without confusing them with measured interoperability. Publication of a specification or a schema is not evidence that any provider implements the contract.

## 10. Negotiation procedure

For a concrete operation, the consumer:

1. Identifies the required document versions, actions, music modules, required feature meanings and resource bounds from the actual operation.
2. Resolves one immutable Implementation Profile and chooses one coherent offer.
3. Confirms that every required action/module/version combination is supported within the offer's declared scope and limits; unknown support remains unknown.
4. Resolves necessary generation offers, DSP primitives, vocabularies, state, assets and other dependencies without granting implicit execution permission.
5. Applies the host's existing authority policy and records the actual selected capabilities when the relevant transaction/generation protocol requires it.
6. Returns explicit unsupported/unknown/unavailable diagnostics when the combination is not supported. It does not silently weaken a required condition.

The process may be local and synchronous or implemented by an existing capability exchange. This profile specifies the declaration and matching semantics, not a mandatory remote discovery service or central registry.

## 11. Small implementation examples

A Basic read-only chord application may list only `basic` with `read` and `preserve`, Core 5.4, and one matching offer. It need not implement synthesis, Production, Generative Music or Portable DSP. When asked to change a track that it cannot interpret, it reports the unsupported operation instead of rewriting the complete file through its reduced model.

A portable effect renderer may list `audio`, `production` and `portable-dsp` rendering capabilities with explicit primitive and sample-rate bounds. It need not generate lyrics. A generation client may support `generative` read/write/exchange and retain result artifacts while leaving adoption to a host. A vocal editor may edit lyrics and phoneme mappings yet require a different declared engine to resynthesize audio.

The complete [07-implementation-profile.json](../examples/07-implementation-profile.json) is an authored Basic-reader declaration, not a verified SDK implementation.

## 12. Publication scope

The current release contains the written schema, module contracts and examples. It does not ship certified SDKs or a public capability registry. [SDK_CONTRACT.md](SDK_CONTRACT.md) defines the language-neutral interface expected of implementations; [EFFICIENT_EXCHANGE.md](EFFICIENT_EXCHANGE.md) defines the independent transfer/transaction protocol. No implementation validation or runtime verification was performed for this publication at the publisher's instruction.
