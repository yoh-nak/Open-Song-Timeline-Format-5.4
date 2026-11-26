# OSTF Reproducibility Profile 1.0.0

**Normative · OSTF 5.4.0 · 2026-11-26**

Schema: [ostf-reproducibility-1.0.schema.json](../schema/ostf-reproducibility-1.0.schema.json). Packaging and active-state rules: [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md). Generative integration: [GENERATION_INTEGRATION.md](GENERATION_INTEGRATION.md).

## 1. Purpose and existing owners

This optional companion records exact artifacts, processing conditions, provenance, scoped reproducibility claims and observations. It separates the ability to retain a finished result from the ability to produce another result under stated conditions. Its records do not implement an AI model, reconstruct hidden weights, license a plugin, establish a universally equivalent sound or certify another implementation.

Generative Music already has requested reproducibility modes, immutable contexts, engine offers, editability evidence and assessments. Audio Model already has source objects, processing operations and materialized results. This profile extends their evidence vocabulary; it does not replace those owners or create a second playback asset registry.

The root uses `profile:"OSTF-Reproducibility"`, `profileVersion:"1.0.0"`, `id`, an exact current `score` binding and `resources`. `productionSha256` is present when reports resolve the current Production document. `environments`, `processes`, `claims` and `observations` are optional registries. IDs are unique within their named registry. References are typed by their field and do not add domains to Common EntityRef.

## 2. Independent kinds of claim

| `Claim.kind` | Meaning | What it does not establish |
|---|---|---|
| `preserved-result` | The identified output bytes can be retained/retrieved as specified | Availability of a generator or arbitrary editing |
| `bit-reproduction` | An identified process can reproduce the compared stored byte sequence under stated conditions | Reproduction by another unspecified implementation |
| `numerical-equivalence` | A stated numerical comparison satisfies its threshold over a defined domain | Perceptual identity or universal numerical behavior |
| `semantic-equivalence` | Identified structured values or musical predicates agree under an exact method | Matching audio or lossless preservation of unexamined data |
| `perceptual-evaluation` | A declared evaluation method or human protocol supports the scoped judgment | A universal objective perceptual identity |
| `edit-capability` | A specified edit is asserted for the stated material and dependencies | Other edits, targets or material outside that scope |
| `constraint-satisfaction` | A particular constraint is asserted to hold under its method | Satisfaction of all generation requirements |

These are independent axes. A byte-preserved recording can be impossible to regenerate. A system can permit lyric replacement yet fail a byte-reproduction claim. No ordinal level combines these into an automatic quality ranking.

`assertion` is `supported`, `unsupported` or `unknown`. `basis` is a provider declaration, author declaration or authored fixture. A supported assertion is still a declaration. A consumer MUST distinguish it from an actual observed result, and MUST NOT infer a passed observation from the existence of a Claim.

Each Claim supplies `subject`, `criterion`, `requiredResourceIds`, `conditions`, `scopeDescription` and `limitations`. Empty limitations mean that the author declared none; they do not establish an exhaustive absence of limitations. A changed scope, method, reference, condition or target creates a new claim ID, optionally naming `supersedesId`.

## 3. Exact artifacts and selectors

Every `Resource` has an ID, kind, URI, SHA-256, byte length and media type. The digest is of the original stored bytes. No JSON canonicalization, ZIP normalization, waveform decoding, resampling or metadata stripping is implied. URI text remains a locator rather than execution or network authority. Manifest `reproducibilityResource` bindings resolve package assets without rewriting the original locator.

A Subject selects a resource and optionally one of four explicit selectors:

| Selector | Interpretation |
|---|---|
| `json-pointer` | RFC 6901 location in the exact pinned JSON document |
| `byte-range` | Half-open interval `[offset,offset+length)` in the stored bytes |
| `audio-frames` | Decoded sample-frame interval, with one sample per channel in each frame |
| `local-id` | Exactly one record with an `id` in the array at `collectionPointer` |

An omitted selector means the complete artifact. Missing or duplicate local IDs are unresolved. JSON Pointers do not grant mutation authority and do not remain valid against a different revision merely because the text of the pointer is unchanged.

Selectors must suit the criterion. Byte equality accepts whole resources or byte ranges. JSON-value equality accepts whole JSON values, JSON Pointers or local-ID records. PCM criteria accept whole decoded streams or audio-frame selectors. A byte interval is never silently treated as a frame interval or a JSON substring.

Resources can refer to bytes already described by a Production asset. Such reuse does not assign playback ownership or create a second active source. Non-audio evidence, parameter files and environment records remain non-executable data. A canonical musical owner must retain any bytes actually required for music processing; it must not depend on the presence of the native Reproducibility report.

## 4. Environments and randomness

An Environment identifies software, versions, platform, configuration resources, limitations and, when relevant, numeric and random-stream conditions. Exact executable/configuration artifacts MAY be retained by digest where available. Names and versions alone are not proof that two executables or models are identical.

Numeric conditions can record sample representation, rounding, fused multiply-add behavior, denormals, math library, block size and threading. These are recorded conditions, not a new universal floating-point implementation. Claims about byte reproduction must account for all processing that affects the claimed bytes, including decoding, sample conversion, summation order, elementary functions, state initialization, scheduling and output-container metadata.

A RandomStream records algorithm, algorithm version and consumption rule, with seed and/or initial-state resources. For replay-dependent claims, enough exact stream state MUST be retained to determine the required sequence. An engine-defined seed string in Generative Music is still opaque; it is not silently converted into this profile's random stream and does not define a sequence across unrelated engines.

An environment description does not imply that its implementation, accelerator, private state, model weights or license is currently available. Availability is evaluated by the consumer. A preserved result remains usable under its ordinary playback rules when optional reproduction dependencies are unavailable.

## 5. Processing and provenance graph

`Process` records kind, environment, software ID, input/output resource IDs, limitations and optional parameter/state/random-stream dependencies. `softwareId` resolves within the named Environment. `randomStreamIds` resolve there as well. Process IDs and resource IDs cannot be substituted for one another.

`recordKind` has three distinct meanings:

- `recipe`: a described computation, whether or not it has been performed;
- `execution-record`: an assertion that the identified process actually ran;
- `authored-fixture`: an illustration authored for specification use.

Only a truthful execution record may assert execution. An execution record is still not proof that its result met a quality requirement; that requires the relevant Observation. Recipe output resources can identify prescribed/reference bytes without pretending a processor generated them.

`dependsOnProcessIds` and resource `dependencies` MUST form acyclic graphs. Every reference resolves within the declared registry. Reusing the same immutable input bytes is permitted. A step cannot produce or hash its own enclosing report, and an output artifact cannot recursively require the final digest of the recipe that includes that output digest.

Typical pipelines are generation → analysis → separation → DSP → comparison. The graph records the actual stages that are known; it must not invent hidden internal AI stages. State before and after a process refers to exact artifacts with an identified interpretation. Opaque state remains specific to its implementation. Native Portable DSP 1.0 uses its defined reset/replay policy rather than importing an arbitrary proprietary checkpoint.

## 6. Native comparison criteria

### 6.1 Stored byte equality

`bytes-equal` compares the selected stored bytes exactly, including length. A `preserved-result` claim without a separate reference compares the retrieved artifact with its declared complete length and digest; a selected range requires the containing resource to match before selection. A claim with a reference compares both selected sequences.

Different WAV headers can make stored byte equality fail even when the decoded samples agree. Repacking a project can make its archive bytes differ while its musical state remains unchanged. Neither fact is hidden by this criterion.

### 6.2 Parsed JSON-value equality

`json-value-equal` ignores object-member ordering and insignificant serialization whitespace, retains array order, distinguishes JSON types and compares strings by their exact Unicode scalar sequence. It performs no Unicode normalization, key translation, ID reconciliation, timing quantization or numeric tolerance. JSON has one number type, so `1` and `1.0` denote the same numerical value; `"1"` and `true` do not.

Duplicate member names, non-finite numbers and ill-formed Unicode are rejected for this comparison. If the parser cannot preserve the distinctions required for exact numerical value comparison, the result is unknown or unsupported, not a pass produced by silently rounding both operands to the same binary float.

### 6.3 PCM maximum absolute error

Both operands must have the same declared and actual sampling rate, channel count and compared frame count. Decoding/scaling follows the identified decoder description. All decoded samples must be finite. With normalized sample values `x[f,c]` and `y[f,c]`, this criterion is:

`error = max(abs(x[f,c] - y[f,c]))` over every compared frame and channel.

The criterion is met when `error <= tolerance`. It applies no hidden delay alignment, phase change, gain normalization, weighting, channel permutation, resampling or time stretching. Different rates/channels/lengths make the criterion inapplicable without an explicit prior conversion process; the observation remains unknown/unmet as appropriate and explains the issue.

### 6.4 PCM root mean square error

The same operand conditions apply. For `F` frames and `C` channels:

`error = sqrt(sum((x[f,c]-y[f,c])^2) / (F*C))`.

Frames are visited in ascending order and channels within each frame in ascending channel index. The comparison environment records arithmetic behavior. This criterion is met when `error <= tolerance`. No perceptual weighting or aggregation over only a convenient subset is implied.

For both PCM criteria, use either explicit audio-frame selectors on both operands or a criterion-level `window`; do not combine both. Selector intervals may start at different explicitly declared frames but must have equal length. A criterion window selects the same interval on both complete resources. With neither, compare the complete streams. Omitting hard-to-match frames/channels is not permitted when the Claim's scope includes them.

## 7. Identified and human methods

`identified-method` references an exact method artifact and states result unit, comparison operator and threshold. The artifact MUST define its input interpretation, preprocessing, complete target universe, missing-data behavior, aggregation and version. This is the extension point for musical/semantic predicates, edit-capability evaluation and other numerical measurements. An executable method is not automatically authorized to run.

`human-protocol` binds a protocol artifact and question. A decision under that protocol remains a human evaluation. The observer and evidence identify what actually occurred. It cannot be relabeled as a signal measurement or generalized to an unexamined language, genre, voice, timbre or listener population.

Criteria and report units must agree. A capability comparison requiring note independence cannot be satisfied by a score-to-audio alignment alone. A singing word-replacement claim must identify the actual targets and required resynthesis dependencies, including contextual changes. Existing Generative Music scope, coverage and editability rules remain in force.

## 8. Observations and honest fixtures

An Observation names a Claim and has `status` (`met`, `unmet`, `unknown`, `not-run`), basis and details. Missing reports remain unknown. Native numeric/equality comparisons reported as met/unmet MUST include the matching Measurement and complete comparison-domain information where required.

Executed or independently evaluated met/unmet reports retain `observedAt`, `observer`, evidence resource IDs and the relevant environment. A human-decision report retains its actual protocol and decision evidence. Evidence must support the exact pinned subject/reference and declared method; unrelated successful runs do not establish this Claim.

An `authored-fixture` Observation MUST have status `not-run`. It MUST NOT contain an observed timestamp, actual Measurement or evidence resource list. It may contain `expectedOutcome` to explain what a future execution of the illustrated case should report. This separates a worked example from a purported measured pass.

`supersedesId` retains prior reports instead of overwriting them. Contradictory observations remain inspectable with their conditions. A later environment, model or source revision does not silently retarget an older observation. The newest date alone is not an authority or trust decision.

## 9. Bit reproduction and portability

A bit-reproduction Claim requires a reference, process IDs and environments, and uses stored byte equality. An actual met Observation requires a real rerun under the stated conditions and comparison against the pinned reference. Merely copying a retained output establishes preservation, not rerunning the producing process.

For audio-only equality independent of container metadata, use an explicitly scoped decoded comparison rather than asserting byte reproduction of a different file. A zero PCM tolerance is still a decoded-sample numerical criterion with its own decoder and environment; it does not silently become a claim about encoded-file identity.

Native Portable DSP equations define interpretable operations and reset/scheduling rules. They improve portability of processing meaning. Differences in permitted elementary-function implementations or output encoding can still prevent byte identity. A vendor plugin with matching parameter names is not equivalent to a portable graph without an appropriate scoped comparison.

The specification does not require the distribution of proprietary source code, model weights or private credentials. If required dependencies cannot be supplied or accessed, the reproduction claim remains conditional or unavailable. Retained output and unsupported editing/reproduction are separate facts.

## 10. Integration without hash cycles

The native companion binds the current Score/Production but may retain Claims about independently pinned historical artifacts. Root binding updates do not retarget those Subjects. General reproduction history is excluded from the history-free musical snapshots used by Generative Music and Efficient Exchange.

The parent project may retain this companion, while snapshots contain Score, Production, native Expression/DSP and genuine musical resource closure. A musical processor must reference its needed parameter/state/coefficient data through its musical owner; it must not require the native report document to interpret playback.

`generationLinks` provide contextual request/candidate/requirement/assessment IDs in the single current Generative Music companion. Supplied IDs must resolve and belong to the named parent records. They are not a new Common namespace and do not independently prove acoustic identity.

To share evidence with Generative Music, both profiles MAY reference the same independently immutable evidence file through their own resource bindings. Do not make a Generative Music document hash a Reproducibility document that hashes that same enclosing generation document. Similarly, an Implementation Profile may reference an independent report on an extracted capability assertion; the report must not back-hash its own enclosing evidence-reference cycle.

## 11. Consumption and trust

A consumer distinguishes structural readability, byte availability, scope coverage, declared support, observed status and trust in the observer. It may preserve reports it cannot evaluate. It must not promote an unknown or unrun observation into a successful requirement assessment.

A recorded name, software identity, digest or status label does not authenticate an actor or authorize changes. Existing host policy may automate processing, but the record itself grants no additional authority. External URLs are not fetched automatically. Host resource limits apply to archive expansion, processing graphs, state sizes and evidence payloads.

For a required generation edit or constraint, a usable report can support the relevant actual assessment. It does not bypass immutable-base comparison, protected material, reference integrity or candidate adoption. An explicit quality override still cannot invent an unsupported operation or conceal unmet conditions.

## 12. Publication scope

This release authors the data model, numerical definitions and illustrative records. Per the publisher's instruction, no comparison engine, DSP graph, AI model, converter, schema validator or test suite was executed. The supplied fixture Observations say `not-run`; their expected results are specification illustrations. See [RELEASE_REPORT.md](RELEASE_REPORT.md).
