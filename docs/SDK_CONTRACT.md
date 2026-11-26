# OSTF 5.4 language-neutral SDK contract

**Normative interface contract 1.0 · 2026-11-26**

This document defines observable responsibilities for SDKs and adapters around the written OSTF 5.4 formats. It does not claim that JavaScript, Python, C++ or Rust SDK binaries are included or that any implementation was tested. The release's documentation generators are authoring tools, not music engines or a production SDK.

## 1. Small implementations are valid

An SDK may implement one or more modules from [IMPLEMENTATION_PROFILES.md](IMPLEMENTATION_PROFILES.md). It must declare exact supported actions and versions and report unsupported operations without destroying data. A Basic reader need not include a DSP engine, a generation backend, a notation engraver or a network client.

The names below are conceptual entry points. A binding may use idiomatic language names and asynchronous conventions, provided its results and failure semantics are equivalent. An SDK must not claim conformance to an unimplemented action merely because its method exists and returns a placeholder.

## 2. Required data types and ownership

| Conceptual type | Required meaning |
|---|---|
| `ByteSequence` | Immutable original bytes with an explicit length; distinct from decoded text. |
| `JsonValue` | Parsed JSON preserving semantic value, array order and string content, with no duplicate keys/non-finite values accepted. |
| `ArtifactIdentity` | Complete SHA-256 and original byte length, optionally associated with a media type and authorized locator. |
| `ProjectHandle` | An immutable native document/resource view tied to the actual source bytes and version. A mutable editor state is a separate owner. |
| `InventoryHandle` | The exact Efficient Exchange inventory bytes/digest and their parsed value. |
| `ResourceResolver` | A host-supplied, bounded, cancellable reader of authorized exact byte resources. It is not an unrestricted filesystem/network evaluator. |
| `AuthorityContext` | Host-supplied permissions and project-state access. Serialized prompts, actor names and capability declarations cannot create it. |
| `CapabilityOffer` | One exact Implementation Profile offer, plus actual native generation/DSP dependencies when required. |
| `Diagnostic` | Stable code plus explanatory text and safe path/pointer context; use profile-specific codes when a wire protocol already defines them. |
| `Result<T>` | A value with explicit warnings/loss where meaningful, or a failure/unknown outcome. It must not hide truncation in a successful empty value. |

An SDK must not expose a mutable reference to an object that is advertised as a frozen request, capability, context, inventory or candidate. Editing creates a new state/record and records lineage where the native profile requires it. Display names and array offsets do not substitute for stable native IDs.

## 3. Suggested entry points

| Entry point | Inputs | Observable result/obligation |
|---|---|---|
| `openProject` | Actual native bytes, resolver, limits | Parse the exact declared family combination; retain source bytes, identifiers and opaque material. Return a project handle or precise unsupported/missing/invalid diagnostics. No automatic playback or plugin/model execution. |
| `describeCapabilities` | Implementation snapshot | Produce an Implementation Profile with exact action/module/version scope, dependencies, evidence basis and coherent offers. |
| `selectOffer` | Actual required actions/features/versions, profile | Choose one compatible coherent offer or report unsatisfied/unknown requirements. Do not union incompatible offers. |
| `makeInventory` | Immutable project handle, full-project or musical-snapshot selection | Author complete native member metadata and exact bound Inventory bytes. Musical projection uses the current snapshot rules; it does not discard arbitrary unknown required data. |
| `readBlobRange` | Exact blob identity, byte interval, resolver | Return the requested bounded bytes with exact chunk identity, or failure. A known hash alone grants no access. |
| `readFragment` | Pinned inventory, explicit selectors, size/dependency request | Return exact selected JSON values and complete omission/coverage information as an Efficient Exchange Fragment. |
| `makeProposal` | Complete base/result musical snapshots, explicit document/asset scopes, optional byte recipes | Author immutable proposal bytes and references. A fragment-only change cannot be presented as a complete result. This step does not apply edits. |
| `stageProposal` | Propose payload, resolver, authority and capability context | Retain transaction identity, obtain bounded required bytes, reconstruct/check the complete proposed state, report waiting/ready/rejected. Active music stays unchanged. |
| `queryTransaction` | Transaction ID and proposal digest | Return retained monotonic state, or explicit expiry/unknown outcome. Never silently create a new operation. |
| `commitProposal` | Exact Commit, current state access, authority | Recheck current base/closure/scope and apply once atomically, returning the durable outcome. A stale base is rejected or reconciled under a new proposal. |
| `discardProposal` | Exact transaction/proposal identity | Release only uncommitted staging; do not undo an applied result or delete shared live blobs. |
| `expandLite` | Actual OSTF Lite data | Produce the exact deterministic current-Core expansion and specified identity/timing mapping. Unsupported source constructs are explicit errors, not guessed musical data. |
| `collapseToLite` | Native project and declared projection request | Produce the representable Lite projection and the required loss report; preserve the original project as a separate artifact where requested. |
| `interpretExpression` | Bound Expression data, exact vocabulary/mapping, base music | Produce the declared interpretation or proposal with units, resolved scope and conflicts; no hidden rewrite of canonical music. |
| `renderPortableDsp` | Bound graph, precise time/numeric contract, actual inputs/state | Execute only supported primitives with the declared semantics and return the actual result/observation, or unsupported/unavailable. Reading a graph is not rendering. |
| `submitGeneration` | Frozen Generative Music request/capability plus its exact project | Use Generation Exchange's byte binding, job and candidate rules. This is not an alias for an Efficient Exchange commit. |
| `recordObservation` | Actual captured run/measurement and source artifacts | Author Reproducibility observation records with their real conditions/outcome. Expected fixtures remain not-run and cannot be promoted to observations without a real run. |

These entry points do not prescribe internal class names or force every operation into one library. For example, a UI adapter can use `readFragment` and author a request while a separate authorized host owns staging and commit. A remote generator can supply complete candidates while an independent DAW performs adoption.

## 4. Parsing, numeric values and hashes

JSON schema constraints and native semantic constraints both apply. A schema parser alone cannot resolve cross-document references, timing, state freshness, musical meaning or permission. An SDK supporting an edit must implement the corresponding semantic obligations or report that the action is unsupported.

Core integer ticks/frame counts declared within the safe-integer bounds remain exact. A binding must not silently round them through a narrower integer type. Notation rational numbers retain numerator/denominator semantics rather than being replaced with a floating-point approximation during editing. DSP floating-point contracts, control units, sample frames and audio-channel ordering remain governed by Portable DSP and Production, not by a generic JSON number conversion.

Original UTF-8 document bytes and parsed values are distinct. JSON serialization may change whitespace, escaping or member order and therefore the digest. An SDK must not return a newly serialized object under the old byte digest. When deliberately rewriting a native document, it computes the new actual digest and reconciles all affected pins/bindings in one coherent result.

The SDK must not infer a universal canonicalization from sorted object keys or from one language's JSON serializer. Exact BoundInventory/BoundProposal bytes follow Efficient Exchange. Generation Exchange's original Request bytes and complete ProjectArtifact ZIP bytes retain their independent identities. Repacking an equivalent project cannot reuse an old archive hash.

## 5. Language binding guidance

| Binding | Required care |
|---|---|
| JavaScript/TypeScript | Preserve native integer bounds; do not pass large IDs through numeric coercion. Use byte containers for original UTF-8/binary bytes, and explicit asynchronous resource/staging operations. A decoded object is not its source byte representation. |
| Python | Bound arbitrary-precision integers to native schema limits when authoring portable data. Keep `bytes` separate from text and parsed dictionaries. Use explicit errors/results for missing resources and partial coverage rather than a false successful empty list. |
| C++ | Use checked integer conversion and explicit byte spans/ownership. Do not expose borrowed mutable state as an immutable request. Separate real-time DSP from allocation, JSON parsing, file/network I/O and transaction publication. |
| Rust | Use checked typed conversions and owned immutable artifact handles. An enum variant for unknown/unsupported outcomes must remain distinct from successful data. Asynchronous cancellation must not be treated as proof that an external commit did not occur. |

These are binding responsibilities, not tested code examples or claims about a particular runtime library. All bindings must preserve the same external semantics even when their internal storage or exception strategy differs.

## 6. Resource resolver contract

A resolver receives an exact authorized artifact identity and an explicit requested interval. It returns those bytes, a bounded stream of exact ranges, or a precise unavailable/access/limit error. It must not search for a similarly named local file and pretend it is the bound asset. A URI is a possible locator, not an instruction to auto-fetch or execute anything.

The host supplies access policy. A model state, plugin preset, code module, schema URL or prompt string cannot expand it. An SDK may preserve opaque bytes without loading their native executable. A cached object is reusable only when its complete digest/length agree and the caller is permitted to use it. Partial data is staged separately until the complete bound identity is established.

Streaming parsers may handle bounded fragments for inspection. A partial source is not committed as a complete native project. Cancellation stops pending transfer/staging work where possible; it does not erase previously retained user content or certify that a remote terminal operation never occurred. Reconciliation follows the relevant protocol's unknown-outcome rules.

## 7. Editing and atomicity contract

All write entry points distinguish an authored request/proposal from its application. Read context may inform an edit but cannot widen write scope. Protected subtrees and native musical restrictions retain precedence over a broad requested selection. IDs, stable ownership and exact base state must be reconciled before any publication.

An efficient transaction binds base/result musical snapshots. A generation adoption also binds its request, candidate and assessment contract. Portable DSP activation is represented by the explicit Production selection, not by loading a graph beside a live plugin. Expression interpretation does not mutate Core notes unless the host adopts a concrete result. These rules remain consistent across SDK entry points.

A commit implementation must make Score, Production, native Expression/DSP documents, resource/binding changes, active selection and required history updates observable as one coherent state. It must not publish a new Score and later discover that a required hash pin or audio asset is missing. Active playback selection must avoid double-playing a retained source and its selected replacement.

The persisted transaction/outcome record must support safe retries. A client recovering after connection loss queries the exact transaction and reconciles state. If the outcome is unknown, it remains unknown until established; automatically reissuing under a new key can duplicate a change and is not a compliant recovery strategy.

## 8. Conversion and loss reporting

Conversion is a declared direction between exact formats/versions. A converter reports which source elements were represented, approximated, preserved opaquely or lost. The actual native Interchange/Lite conversion contracts determine required report fields. A host must not equate retaining the original file in an attachment with native interpretability of all its content in the destination.

MIDI, notation, audio and lyric/phoneme structures retain their different data owners and clocks. Conversion may create explicit mappings, but a note aligned to a mixed waveform is not automatically an independent audio component. Synthesizing from notes is a rendering/generation action with dependencies, not a mandatory part of reading MIDI. Image/PDF score recognition is an analysis implementation, not a capability supplied by a JSON format alone.

A converter handling unknown required semantics must stop or produce an explicitly bounded/loss-reporting projection under host policy. It must not silently mark the result lossless. A caller can request a simplified preview while retaining the full project; that preview is clearly labeled as a projection.

## 9. Errors and evidence

Use the exact diagnostic vocabulary of the selected wire protocol when returning its messages. Internal SDK errors may provide richer safe details, but they map to meaningful categories: unsupported format/action/capability, missing dependency, byte disagreement, out-of-bounds resource, invalid native relationship, scope conflict, protected change, stale base, idempotency conflict, expiry or unknown outcome.

A successful parse or transaction stage does not establish perceptual quality or reproduction. A successful audio render does not establish that it equals a reference. A stored comparison plan does not establish that a comparison was executed. Reproducibility records identify these differences through distinct claims, expected outcomes and actual observations.

The SDK may expose diagnostics and observations in UI or logs under the user's policy. It must not report an `authored-fixture` example as a measured pass or an unavailable external report as verified evidence. Host authorization and requirement overrides remain explicit; an override cannot alter the actual evidence or bypass native structural/base-integrity requirements.

## 10. Implementation and release declarations

An implementation advertises the subset actually supplied through Implementation Profile claims/offers. Examples, interface documentation and schema files alone are not a functioning SDK. A project may publish a reader before its renderer, or a Lite importer before full interchange support, while remaining honest about its bounded actions.

This OSTF 5.4 distribution authors the interface contracts and examples. It contains no claim that four language SDKs, a converter suite, a public registry, an online playground or a certified DSP engine were executed or delivered. No validator, runtime, conversion, DSP or cross-implementation test was run for this publication under the publisher's requested no-verification scope.
