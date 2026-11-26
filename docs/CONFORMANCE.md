# OSTF 5.4 conformance and truthful capability claims

**Normative · OSTF 5.4.0 · 2026-11-26**

Conformance describes an implementation's actual behavior for exact document versions, actions and supported scope. Publication of this specification does not certify a program, establish acoustic quality or demonstrate that an engine ran. A small, accurately declared reader is a valid implementation target; full DAW, synthesis and generation support is not a universal prerequisite.

This document coordinates [Implementation Profile](IMPLEMENTATION_PROFILES.md), [Portable DSP](PORTABLE_DSP.md), [Musical Expression](MUSICAL_EXPRESSION.md), [Reproducibility](REPRODUCIBILITY.md), [OSTF Lite](OSTF_LITE.md), [Efficient Exchange](EFFICIENT_EXCHANGE.md) and the [language-neutral SDK contract](SDK_CONTRACT.md). The exact versioned schemas define structure. Their profile texts define semantic obligations that JSON Schema alone cannot express. Unchanged earlier contracts remain in the [integrated manual](COMPLETE_MANUAL.md).

## 1. Exact family and version scope

An implementation MUST identify the exact family/version combinations it supports. A claim for `5.4.0` does not mean every older or later version is accepted. A wildcard, version range or `latest` locator is not an exact immutable family/version claim. A recognized older document retains its own semantics rather than silently acquiring the current rules.

| Current family or schema group | Version | Native role or placement |
|---|---|---|
| `OSTF` Score | `5.4.0` | Active Score in `.ostf` or `.ostfp` |
| `OSTF-Production-Session` | `0.7.0` | Optional `productionSession` document, bound to exact Score bytes |
| `OSTF-Distributed-Session-0.7` | `0.7` | Optional `distributedSession` document; inherited authority/state rules |
| `OSTF-Plugin-Context` | `1.4.0` | Plugin protocol; inherited supported mutation paths |
| `OSTFP` manifest | `1.4.0` | Container manifest selecting native documents and exact resources |
| `OSTF-Generative-Music` | `1.1.0` | Optional `generation` companion |
| `OSTF-Generation-Exchange` | `1.1.0` | Generation protocol; serialized messages can be supplements |
| `OSTF-Musical-Expression` | `1.0.0` | Optional `expression` companion |
| `OSTF-Portable-DSP` | `1.0.0` | Optional `dsp` companion |
| `OSTF-Reproducibility` | `1.0.0` | Optional `reproducibility` companion |
| `OSTF-Implementation-Profile` | `1.0.0` | Standalone declaration or supplement |
| `OSTF-Lite` | `1.0.0` | Standalone simplified input; an attached source remains a supplement |
| `OSTF-Efficient-Exchange` | `1.0.0` | Independent transfer/transaction protocol or supplement |
| Common primitives | Existing `1.0` schema | Shared structural definitions, not a mandatory native document |
| Musical Model, Notation, Interchange, Audio Model, Special Tracks | Existing `1.0.0` profiles | Their established Score/Production owners |

The capability-family names for the five inherited embedded profiles are `OSTF-Musical-Model`, `OSTF-Notation`, `OSTF-Interchange`, `OSTF-Audio-Model` and `OSTF-Special-Tracks`. These declaration names do not add a new discriminator property to an embedded object.

Manifest 1.4 preserves explicitly listed older family combinations and adds the current one. It does not permit a writer to mix an arbitrary Score version with a similarly named companion. Native Expression, DSP and Reproducibility companions use the current 5.4 combination. Generative Music 1.0 remains the inherited 5.3 combination; native 5.4 uses 1.1. Each declared family/version, actual discriminator, document hash and resource binding must agree according to [Package and migration](PACKAGE_AND_MIGRATION.md).

A producer MUST NOT relabel a 5.4 graph, generation record or expression document as an older native family to evade an unsupported-version condition. Explicit backward export may preserve bytes opaquely and report loss, but opaque preservation does not grant native interpretation. Existing lower-version lyric, Voice and Special Tracks conversion rules remain applicable.

## 2. Actions are independent capabilities

The Implementation Profile's exact action vocabulary is `read`, `preserve`, `write`, `edit`, `render`, `generate`, `convert` and `exchange`. A claim includes only the actions it supports. One action does not automatically imply every other action.

| Action | Conformance obligation within the claimed scope |
|---|---|
| `read` | Interpret supported fields, units, clocks, references, ownership and requirements correctly. Recognition of a field name alone is insufficient. |
| `preserve` | Retain the data and dependency identity needed for later faithful use, including uninterpreted material. Distinguish original bytes from rewritten documents and rebind changed byte hashes. |
| `write` | Create coherent native documents with actual identifiers, exact versions, valid relationships and available required resource closure. It does not claim lossless import from arbitrary inputs. |
| `edit` | Perform an authorized scoped change while preserving unrelated content and reconciling affected relationships, hashes, history and selection. Unnoticed loss of unsupported data is prohibited. |
| `render` | Actually materialize the declared result using a supported interpretation and available processors/assets. Parsing a plan or retaining an earlier WAV is not execution of that plan. |
| `generate` | Execute a supported frozen generation request under its actual engine capability/offer and report its concrete outputs, assessments and limitations. |
| `convert` | Perform a declared direction between representations and report approximation, omission, opaque retention and actual loss. |
| `exchange` | Implement the selected protocol's message, state, byte-binding and recovery obligations. It does not itself grant project-write authority. |

Rendering must identify its output meaning. A notation presentation renderer is not automatically an audio renderer. A MIDI reader does not automatically identify or reproduce an instrument. An expression interpreter does not supply a universally correct emotional performance. Audio/MIDI/lyric alignment does not establish an independently editable acoustic component.

An editor's preservation obligation applies to material outside its authorized change even if it does not separately advertise preservation as a user-facing feature. A program that extracts a supported subset and discards the rest is a bounded converter/extractor, not a faithful project-preservation implementation. Such a result may be useful when explicitly requested and labeled.

## 3. Seven workflow bundles and five extension modules

Implementation modules are orthogonal workflow contracts with `moduleVersion:"1.0.0"`. This is the module-contract version, independent of the document-family versions listed in the same claim. The seven principal workflows are:

| Module | Primary subject matter |
|---|---|
| `basic` | Core headers, song/timeline/harmony, PPQ, tempo/meter/key, identities and resources |
| `midi` | Core tracks/clips/notes/sound slots, concrete MIDI events, channels and inherited expression/event ordering |
| `notation` | Musical Model and Notation, rational written clocks, staves/voices, written/sounding relationships and applicable Interchange mappings |
| `vocal` | Canonical lyrics, lyric alignment, Voices/phonetics and existing lyric/vocal/chorus Special Tracks |
| `audio` | Production audioSource/regions and Audio Model representations, mappings and edit-plan semantics |
| `production` | Channels, devices, routing, sends, automation, sidechains, Takes/Comps and active selection |
| `generative` | Contexts, generation requests/offers, candidates, editability, assessments, exchange and adoption |

The five extension modules are `expression`, `portable-dsp`, `reproducibility`, `lite` and `efficient-exchange`, with the complete subjects defined in [Implementation Profile](IMPLEMENTATION_PROFILES.md). The Implementation Profile itself is the declaration format for these modules; it is not an additional mandatory musical layer or a thirteenth capability tier.

The modules are **not an ordinal ladder**. A chord tool may support Basic reading/preservation, a vocal tool may edit lyrics without synthesizing singing, and a generation client may author requests while another host adopts results. Shared parsing, clocks and dependency rules still apply wherever needed. A minimal native Score retains its required collections; a simple application does not invent a competing incomplete Core format by omitting mandatory collections.

`scope:"complete"` means the complete declared module/action contract for the listed versions, under explicit resource bounds and necessary dependencies. It never means all OSTF functionality. `scope:"bounded"` states meaningful limitations, including unsupported operations, constructs, domains, languages, primitive variants, conversion directions or vocabulary interpretations. A renderer that supports only some DSP primitives has bounded DSP rendering scope, even if it preserves every graph.

Feature identifiers keep their defining profile's meaning. Private identifiers need a collision-resistant namespace. Unknown identifiers are not supported merely because their spelling resembles a known feature. Existing Audio Model, Generative Music, Interchange and Special Tracks feature vocabularies continue to apply.

## 4. Coherent offers, dependencies and generation capabilities

An Implementation Profile binds one exact implementation/version to identified claims, dependencies and coherent `offers[]`. One offer identifies a combination that can actually be used together. A consumer MUST NOT combine sample rates, node support, editing actions or model dependencies from incompatible offers to fabricate an undeclared capability.

Numeric limits, supported sets and dependencies remain part of the combination. A narrower offer cannot silently broaden a referenced claim. An omitted limit is unspecified, not infinite capacity. Native mono/stereo restrictions remain in force even if a generic capability declaration can describe other channel counts for another supported format. A limit failure is reported rather than handled by silent truncation, resampling, dropped tracks or changed algorithms.

Dependencies distinguish `available`, `unavailable` and `unknown` in the captured declaration. Current execution still requires actual availability in the receiving environment. A plugin, model, state file, vocabulary, decoder, authorization condition or resource may become unavailable independently of the stored declaration. A stored waveform can remain playable while resynthesis is unavailable.

The general Implementation Profile does not duplicate or replace Generative Music's `EngineCapability` and `EngineOffer`. `generationOffers[]` points to actual immutable bytes and exact engine/offer IDs. Executing `generate` resolves that real capability, chooses one coherent native engine offer and freezes it with the request as required by Generative Music/Generation Exchange. A generic claim containing the word `generate` cannot substitute for those records.

Changes to capability version, dependency availability, limits or evidence produce a new snapshot. Existing transactions must not silently retarget their pinned capability to a newer file at the same URI. Declared implementation identity is not authentication or authorization.

## 5. Required conditions and truthful assessment

Every operation determines the versions, actions, features, scope and resources it actually requires. A required but unknown, unsupported, unavailable or missing condition is not satisfied. Unknown required semantics cannot be ignored on the grounds that an implementation preserved their bytes.

A reader may provide bounded inspection of supported content while clearly reporting unsupported required material. It must not label that view a faithful complete rendering or authorized complete edit. A host may offer an explicitly requested simplified projection with loss reporting; it must not silently downgrade the original request.

Generation requirements retain the distinctions among `required` and `preferred`, and among `met`, `unmet`, `unknown` and `not-applicable`. Ordinary requirements-satisfied adoption requires every required item to be explicitly met. Missing, unknown or not-applicable required outcomes do not count as passes. Preferred limitations remain visible when a result is accepted.

An authorized user or host policy may retain/adopt a result with unmet requested artistic qualities, while keeping the actual assessment and override decision. Such an override cannot authenticate different bytes, make an unavailable editor available, enlarge a protected write scope, excuse an incoherent native state or bypass stale-base protection.

There is no universal ordinal editability level. Playability, note/phoneme alignment, source isolation, public DSP operations, engine resynthesis, preserved state, numerical comparison and exact byte reproduction are separate axes with explicit targets and dependencies. A mixture with labels is not automatically independently editable audio; a reproducible waveform is not automatically an editable singing model.

## 6. Musical-state closure and transaction integrity

A complete active musical state comprises the actual Score, optional Production, native Expression/DSP companions where present, their active native descriptor identities and the resource closure they require. It is not identified solely by the Score/Production pair after new native companions are added. Editing expression or DSP can change the relevant base even when Score bytes are unchanged.

Generation 1.1's active context and writable base/output contexts use the current 5.4 combination. Retained older contexts can supply conditioning/history under their own semantics. A history-free musical snapshot includes actual Expression and DSP when present and excludes native generation/reproducibility history, exchange messages and history-only dependencies according to the package rules. This prevents a current report or history object from requiring its own digest.

Appending observations or other excluded history does not by itself change the musical base. Recompressing or reordering a ZIP may change that archive's exact hash without changing the music state. Both identities remain meaningful: an immutable artifact keeps its exact byte identity, while state freshness compares the actual native music documents, descriptors and required dependencies under the projection rules.

A host applying a generation candidate or Efficient Exchange proposal MUST:

1. Resolve the exact bound source/result resources and interpret the complete required native state.
2. Compare its current musical base with the pinned base, including Expression/DSP and dependency closure.
3. Apply existing authorization, write scopes and protected-range/subtree rules.
4. Reconcile IDs, timing, dependent mappings, resource references and actual active selection.
5. Publish Score, Production, affected companions/assets/bindings and the required outcome/history as one coherent state.

If later edits made the base stale, preserve the candidate/proposal and reject the stale application or create an explicitly reconciled new request/proposal. Never overwrite a user's later edit by treating an old pointer or same-spelled ID as current authority. Missing closure cannot be hidden by publishing only the new Score and repairing the rest afterward.

## 7. Expression, DSP and fallback obligations

Existing Core Track Directions, phrasing, vocalFreedom and expression information retain their meanings. Musical Expression 1.0 adds exact vocabulary, curve/clock, scope and interpretation records. Subjective terms are not universal measured quantities. An interpreter resolves its declared mapping and conflicts; it does not silently rewrite canonical notes, lyrics or audio merely by loading an intent curve.

Portable DSP rendering requires actual support for the graph's primitives, sample rate, channel widths, resources, numerical behavior and realized input. A graph's `arithmetic` or reset declaration is a processing contract, not an observed byte-reproduction report. Missing codecs, coefficients, native note realization or a required processor remain missing dependencies. Resource bounds cannot justify silently swapping a different compressor, dropping a feedback edge or truncating an IR.

Production's explicit `rendererSelection` determines native versus portable device processing. A retained render is selected through existing regions/channels/Takes/Comps. A host MUST NOT double-play a source and its replacement, run native and portable alternatives simultaneously as the same selected processor, or process an already retained effect result through the original chain a second time without an authored layering choice.

Fallback capabilities must be stated accurately:

| Available fallback | What can be claimed | What remains separate |
|---|---|---|
| Preserved native plugin/state | Those bytes and identifiers were retained | Plugin availability, execution, portability and acoustic equivalence |
| Supported portable graph | Its actual supported algorithm can be rendered with the declared inputs | Equivalence to a proprietary plugin or a previously recorded result |
| Retained audio | Those stored output bytes can be used under their actual placement/selection | Re-editability, generation state and ability to produce a new requested result |
| Opaque source attachment | Original material remains available to an appropriate reader | Native interpretation by the current reader or lossless conversion into its reduced model |

A fallback may satisfy a playback request while failing a required editing/generation request. An implementation must expose that difference rather than relabel all fallback results as equivalent support.

## 8. Lite, fragments and efficient exchange

OSTF Lite is an explicitly identified simplified input, with deterministic expansion to the current Core. It does not become the active Score merely because it is attached to an OSTFP. A converter follows the exact timing, default and identity rules; it cannot guess chord durations or erase native content while claiming lossless collapse. Collapse records approximation and loss, and preserves the original when the requested workflow calls for it.

Efficient Exchange shares exact inventory/bytes, bounded fragments and staged proposals. It is distinct from Generation Exchange. A fragment declares what it contains and omits; it is not a complete standalone project or proof that omitted dependencies do not exist. A receiver may inspect a fragment while still lacking the closure required for faithful rendering or an edit.

Chunk hashes and lengths bind their exact ranges, and the complete artifact identity remains independently required. A digest is not a download or permission grant. Deduplicating identical stored bytes does not merge musical IDs, lyric ownership, independent takes or distinct source occurrences. A cache hit must preserve actual logical bindings.

Transactions retain exact proposal/base identity, monotonic state and retry semantics. A staged result does not mutate active music. A lost response or cancellation request is not proof that an atomic commit did not happen; recovery follows the protocol's retained outcome/unknown-state rules. A rebase or newly authorized change receives an explicit new proposal rather than silently reusing an old immutable transaction.

## 9. Reproducibility and evidence

Reproducibility distinguishes seven claim kinds: `preserved-result`, `bit-reproduction`, `numerical-equivalence`, `semantic-equivalence`, `perceptual-evaluation`, `edit-capability` and `constraint-satisfaction`. They are independent assertions with explicit subject, criterion, conditions, dependencies and scope. A `supported` assertion by a provider/author is not an executed observation.

An observation has status `met`, `unmet`, `unknown` or `not-run`, and basis `execution`, `independent-evaluation`, `human-decision` or `authored-fixture`. It is interpreted under its actual evidence and environmental conditions. Numerical criteria identify their real metric and tolerance. Perceptual criteria identify their evaluation procedure rather than claiming a universal emotion or similarity score.

**An authored fixture observation MUST have `status:"not-run"`.** Its optional `expectedOutcome` illustrates an expected branch. It has no fabricated measurement, evidence of execution or observation timestamp. Moving that fixture's ID into an implementation evidence list cannot turn it into a measured pass.

Implementation claims separately use `self-declared`, `authored-fixture` or `reported-observation`. The last requires actual relevant evidence; a reference to a declaration alone is insufficient. The consumer must distinguish unavailable, contradictory, stale, untrusted or out-of-scope evidence from a successfully interpreted observation. No display name, URL, model ID or status label establishes trust by itself.

Exact byte preservation and actual reproduction are different: retaining a WAV with its hash does not prove that a recipe can recreate it. Model name plus seed does not establish identical output across engines, builds, codecs or execution environments. An exact reproduced artifact does not automatically establish semantic or perceptual equivalence for a different scope. Reports must preserve these limits.

## 10. Authorization and host integration

Existing host authorization supplies access and mutation authority. Serialized actor names, capability offers, prompt strings, resource URIs, model states, evidence records and plugin identifiers do not grant it. This specification introduces no mandatory new interactive approval flow: an already authorized host policy may automate generation, interpretation, staging and adoption within its actual scope.

Read context is not write authority. A caller asking to inspect surrounding notes or audio does not thereby authorize replacing them. Protected material, explicit write scopes and current-base rules retain precedence over a broad natural-language instruction. The caller cannot use a JSON Pointer, fragment selection or algorithm descriptor to bypass those boundaries.

Plugin Context 1.4 retains its inherited supported mutation paths. New companion modifications and complete-project adoption do not become available through an unrelated old `editProposal` route. Distributed 0.7 retains its authority, revision and performance-commitment rules. Efficient Exchange transports/coordinates a host transaction; it does not replace these authorities.

Loading a package does not automatically execute a model, plugin, DSP module, script or network request. A resource resolver reads only authorized exact resources under declared bounds. Opaque material can be preserved without interpreting its executable format. These data/action boundaries apply consistently to native apps, web clients and future SDK bindings.

## 11. Diagnostics and implementation interfaces

An implementation must retain meaningful distinctions among unsupported format/version/action, unknown required feature, missing dependency, byte disagreement, invalid native relationship, incomplete fragment/closure, incompatible capability combination, resource limit, scope/protection conflict, stale base, retry/idempotency conflict, cancellation race, expired state and unknown outcome. A successful empty result must not hide one of these failures.

Use exact protocol diagnostics when returning Generation Exchange or Efficient Exchange messages. Internal APIs may provide additional safe details, but they must not collapse computation completion, requirement acceptance, successful reproduction and actual adoption into one misleading success flag.

The language-neutral SDK contract defines observable interfaces and error/ownership behavior. A method stub, a schema definition, a documentation generator or an example file is not an implemented reader, converter, renderer or generation engine. Implementations publish their actual subset through coherent claims/offers. This release does not claim to ship completed JavaScript, Python, C++ and Rust music SDKs, a converter suite, a public registry or a certified DSP engine.

## 12. Specification publication without verification

The publisher explicitly requested a written OSTF 5.4 release without validation or tests. The distribution therefore supplies specifications, schemas, manuals, interface contracts, authored examples and publication metadata. It does not assert a passed schema-validation run, executed AI/DSP result, converter test, security evaluation, perceptual study or cross-implementation certification.

Normative obligations in this document describe what a conforming future implementation must do. They do not assert that those procedures were executed during this authoring task, and they do not impose a new verification gate on the publisher-authorized specification release. Ordinary authoring reads, JSON serialization, synthetic source fixtures, documentation assembly, file counts and exact byte digests are production steps, not a replacement passed-test report.

Historical reports retained in the baseline archive keep their original version/date scope. They are not evidence of 5.4 behavior. Release readiness under the requested scope means that the concrete written specification and publication package have been assembled, with capabilities and limitations represented honestly.
