# OSTF Musical Expression Profile 1.0.0

**Normative for OSTF 5.4.0.** Schema: [ostf-musical-expression-1.0.schema.json](../schema/ostf-musical-expression-1.0.schema.json). Companion family `OSTF-Musical-Expression`, version `1.0.0`, native manifest role `expression`.

## 1. Purpose and inherited owners

This profile represents scoped musical intentions as named dimensions, explicit scales and time curves. It also describes a bounded, reproducible interpretation of those dimensions into proposed control values. A value such as energy=0.7 is an authored request in a declared context; it is not a universal measurement of emotion, acoustic loudness or successful performance.

OSTF already has Core Track Directions, `phrasing`, `vocalFreedom`, vocal expression curves, performance requirements, finite Performance Plans and generation conditions. Those records remain authoritative in their existing scopes. This companion adds cross-target intent vocabularies, global or Visit-scoped curves, explicit numerical interpretations and conflict reports. It does not move lyrics, notes, voice expression, automation or sound into a second owner.

Reading an Expression document MUST NOT change a Score, play a note, run a plugin, select a take or send a generation request. A host may use declared intentions when preparing a separately authorized edit/generation transaction. Existing authorization may permit automation; the specification does not impose a new interactive approval dialog.

## 2. Root document and exact binding

| Root field | Meaning |
|---|---|
| `profile`, `profileVersion` | Exact family and version above. |
| `id` | Companion-local identity. |
| `score` | Current Production0.7 Score binding: `formatVersion:"5.4.0"` and exact UTF-8 Score SHA-256, with optional inherited document/revision/source metadata. |
| `productionSha256` | Exact Production document bytes, required semantically whenever a target, interpretation or resource meaning resolves through Production. |
| `resources` | Immutable nonaudio vocabulary, calibration, mapping, evidence or other bytes. May be empty. |
| `vocabularies` | Versioned dimension definitions; at least one. |
| `lanes` | Authored scoped curves; at least one. |
| `interpretations` | Optional explicit scalar-mapping plans. Their presence does not execute them. |
| `reports` | Optional interpretation traces against the bound input state. |
| `extensions` | Inherited namespaced extension mechanism. |

IDs are unique within each root collection. A dimension ID is local to its Vocabulary, a Mapping ID to its Interpretation, and evaluation identity to `(reportId,mappingId)`. IDs of different kinds do not merge because they share text. References to existing music use Common1.0 `EntityRef` unchanged; Expression IDs do not create a new Common domain.

A complete native OSTFP has at most one active Expression companion. The manifest binds its bytes, and `expressionResource` bindings resolve its resources to packaged assets. Resources carry exact SHA-256, byte length and media type. Vocabulary.resourceId must identify kind vocabulary, Dimension.calibrationResourceId kind calibration, and report evidenceResourceIds kind evidence. A linked calibration is descriptive data, not executable code. Missing required resources prevent the associated interpretation from being considered supported. Their URIs do not authorize network access.

Expression is part of musical state: Generative Music1.1 snapshots include the active companion and its actual resource closure. Every change to the companion's exact bytes, including its optional interpretation reports, changes that frozen binding and can make an earlier generation base stale. General execution/comparison history should use the separately retained Reproducibility layer to avoid changing an intent document merely to append an audit observation. Reproducibility or generation-history receipts must not be inserted into their own byte digests. Expression reports themselves contain no enclosing-document hash.

## 3. Vocabularies and scale meaning

Each Vocabulary declares `namespace`, exact `version` and one or more inline `dimensions`. A Dimension supplies `id`, `label`, `definition`, `quantity`, `unit`, `minimum`, `maximum`, optional `neutral` and optional `calibrationResourceId`. Minimum is strictly less than maximum; neutral is within that closed interval. Every lane value must lie within its declared dimension interval.

`relative-intent` means an ordered, context-local request. It permits a named interpolation convention without implying physical ratios or equivalence between genres, listeners, cultures or engines. For example, energy0.8 is not twice the psychological energy of0.4. `physical-target` means a desired value in the declared unit, not proof that a waveform has that measured value. Measurements and their methods belong in an evidence/reproducibility record.

The exact namespace/version/dimension triple determines meaning. Different vocabulary IDs naming the same triple must have semantically identical definitions and scales. A consumer must reject conflicting definitions, not select the first one. A `resourceId` may identify the immutable source description, but the required inline definitions remain sufficient to identify the declared scale. Unknown custom meanings may be preserved while reporting `unsupported-vocabulary` for interpretation.

Reserved namespace **`urn:ostf:expression:basic:1`**, version **`1.0.0`**, defines the following numeric dimensions. An inline record may include only the dimensions used, but must retain the quantity, unit, bounds and neutral below. Labels and explanatory wording may be localized without changing meaning. Other `urn:ostf:` namespaces are reserved unless separately standardized.

| Dimension ID | Meaning in the declared musical context | Quantity | Unit | Minimum / maximum | Neutral |
|---|---|---|---|---|---|
| `energy` | Desired musical activity and intensity | relative-intent | normalized | 0 / 1 | 0.5 |
| `tension` | Desired unsettled or expectant character | relative-intent | normalized | 0 / 1 | 0.5 |
| `brightness` | Desired bright tonal character | relative-intent | normalized | 0 / 1 | 0.5 |
| `warmth` | Desired warm tonal character | relative-intent | normalized | 0 / 1 | 0.5 |
| `density` | Desired amount of simultaneous or closely spaced musical activity | relative-intent | normalized | 0 / 1 | 0.5 |
| `complexity` | Desired rhythmic, melodic or textural elaboration | relative-intent | normalized | 0 / 1 | 0.5 |
| `legato` | Desired connectedness of successive sounds | relative-intent | normalized | 0 / 1 | 0.5 |
| `breathiness` | Desired breathy vocal character | relative-intent | normalized | 0 / 1 | 0.5 |
| `clarity` | Desired distinctness of articulation | relative-intent | normalized | 0 / 1 | 0.5 |
| `space-width` | Desired perceived spatial width | relative-intent | normalized | 0 / 1 | 0.5 |
| `freedom` | Desired interpretive freedom inside existing hard constraints | relative-intent | normalized | 0 / 1 | 0.5 |
| `onset-offset-ms` | Desired signed displacement of onset; positive means later | physical-target | milliseconds | -1000 / 1000 | 0 |
| `gate-ratio` | Desired ratio to the bound note's authored gate | physical-target | ratio | 0.01 / 16 | 1 |
| `onsets-per-quarter` | Desired count of onsets per quarter-note interval | physical-target | events-per-quarter | 0 / 64 | absent |

No registered dimension is an implicit MIDI CC, mixer gain, plugin parameter or vocal curve. Equal spelling between an intent dimension and a Core vocal parameter does not establish an automatic conversion. Custom calibrated scales use another namespace/version and retain their calibration bytes. A reader must not silently convert a custom scale to the basic namespace.

## 4. Targets, containment and clocks

A Scope contains `target` and `range`. `target.kind:"song"` admits the bound song's musical targets. `target.kind:"entities"` admits the union of its exact EntityRefs. Time and target selection are intersected; neither enlarges the other.

For interpretation of the destinations in section8, the following containment is defined:

- A Core `track` contains its Clips and Notes. A Core `clip` contains its Notes and existing voice performances. A Core `note` contains itself.
- A Core `section` admits a destination only at an effective source position inside that Section's half-open range. It does not claim ownership of every note crossing its boundary.
- A Production track channel is associated with its explicit Core `trackId`; that association may establish track containment. An `audioTrack`, bus or master with no such binding is not guessed from a matching name.
- Other valid Common EntityRefs admit themselves only. A broader relationship requires an explicit relationship supported by the relevant existing profile; no nearest-time, same-pitch or name heuristic is used.

The existing owner rules remain: a Core Note reference requires the owning Clip in `ownerId`; a Clip reference requires its Track; a Visit reference requires its Performance Plan. Target resolution must use the exact bound state. Optional missing Production is unresolved, never a different live project with the same IDs.

`source-ticks` uses the Score's global PPQ clock, not Clip-local Note.start. Its finite range is `[startTick,startTick+durationTicks)`. Arithmetic must remain within the safe-integer domain. If `timeline.duration` is authored, the range must fit inside it; if absent, this profile does not infer a song-end limit from the last visible note. The finite lane range still limits every proposal.

`performance-ticks` uses the finite Performance Plan's global clock and names one `performancePlanId` and `visitId`. The range must lie entirely inside that Visit's projected interval. The inherited Visit projection determines which source entities occur there. Performance ticks are not source ticks or Visit-local ticks. All source lanes selected by one Interpretation must use the same clock kind and, for performance time, the same Plan and Visit.

An occurrence-specific proposal is not a source-global mutation. Applying it requires the existing supported performance realization or Take/Comp selection, or an explicitly materialized new revision with reconciled identities. Setting a source Note or source-global automation value for one Visit must not alter every repeated occurrence without an authorized source-global edit.

## 5. Curve evaluation

Every Lane declares `dimension`, Scope, `adherence`, integer `priority`, `interpolation` and nonempty `points`. Point positions are strictly increasing, unique integer ticks on the lane clock. The first point equals the range start. All points lie between the start and end inclusive; a point exactly at end supplies a limiting interpolation value and is never itself active. Values are bounded by the dimension scale.

For a query tick t inside the half-open range:

1. At a point, use its exact value.
2. Between consecutive points, `step` uses the left value; `linear` uses `v0+(v1-v0)*(t-t0)/(t1-t0)`.
3. After the last point but before scope end, hold the last value.
4. Outside the range there is no lane value. Do not extrapolate, loop or substitute the dimension neutral.

`instruction` and `tags` are authored descriptive context. They cannot weaken bounds, clock identity, a required lane, protected content or a concrete hard constraint. Different lane IDs remain different even if their curves are identical.

## 6. Explicit interpretation plans

An Interpretation supplies `id`, `name`, `version`, `sourceLaneIds`, `resolutionPolicy` and nonempty `mappings`. It is immutable once used as the identified interpretation in a report. Changing its numerical rules creates a new identity/version or a separately authored replacement state. A model may also consume raw intent through a generation request; it must report its actual capability and outcome under the existing generation contract. The scalar interpretation below is a bounded common procedure, not a universal psychological model.

For each Mapping, first resolve its dimension triple, exact destination and sample tick. From the selected lanes, keep only lanes of that dimension whose target contains the destination and whose range is active at that tick. If none remain, report `no-active-lane`. Unresolved references, unsupported vocabulary, unavailable necessary calibration, wrong clocks or illegal containment prevent a successful proposal.

The Mapping's tick does not invent an onset. For a Note destination it must equal that Note's authored effective onset in the selected source/Visit clock. For a vocal expression destination it must fall inside the owning Clip's occurrence. Channel/device automation destinations may sample any legal tick inside the admitted range. No scalar sample is silently expanded into a complete output curve.

## 7. Conflict resolution and precedence

Resolve active lanes in this order:

1. Existing scope/protection rules and explicit hard Core/Production/Generation constraints remain mandatory. A proposal that conflicts with them is unresolved. A preferred subjective value cannot override strict `phrasing`, `vocalFreedom`, a protected note/lyric or a required generation condition.
2. If any active lanes have `adherence:"required"`, all their values must be numerically equal. Unequal required values produce `conflicting-required`, under every resolution policy and every priority. Equal required values determine the result; differing preferred values do not weaken them.
3. If only preferred lanes remain, apply the declared policy below.

| Policy | Preferred-lane behavior |
|---|---|
| `reject-conflict` | All active values must be equal. Otherwise report `conflicting-values`. |
| `highest-priority` | Use the maximum numerical priority. If the values tied at that priority differ, report `priority-tie`; equal values may agree. Array order, ID spelling, specificity and recency do not break ties. |
| `weighted-average` | Use `sum(weight*value)/sum(weight)` over active preferred lanes. Omitted weight is1; every explicit weight is positive. All lanes must name the same versioned dimension and scale. This is an authored aggregation convention, not a claim that perceptions add linearly. |

Lower-priority or differing preferred values remain stored. Reports name the actual contributing lanes, including all disagreeing required or tied lanes when reporting a conflict. Mapping a narrower Scope does not secretly introduce a priority rule.

The current concrete Note/automation value remains the active musical data until an authorized edit is adopted. It is not erased merely because a proposal differs. A host may intentionally change that value under its normal editing authority, while honoring separately declared protection and hard constraints. This distinguishes the active value from a constraint forbidding its modification.

## 8. Numerical mapping and destination domains

After resolving one input value x, apply the Mapping's `knots`. At least two knot inputs are strictly increasing; outputs are finite numbers. If x is outside the knot-input domain, `outsideDomain:"reject"` reports `outside-mapping-domain`; `clamp` uses the nearest endpoint. Clamping applies only to this input domain, not to an illegal output or protected target.

Inside the knot domain, exact knot values use their authored output. `step` uses the left output between knots; `linear` uses the same piecewise linear formula as section5. Then apply `rounding:"none"` or `nearest-ties-to-even`. The latter returns the nearest mathematical integer; an exact half chooses the even integer, including negative values. No locale-sensitive rounding is permitted.

| Destination `parameter` | Required EntityRef / additional fields | Proposed unit and legal domain | Meaning on an authorized realization |
|---|---|---|---|
| `note-velocity` | Core `note`, owning Clip required | Integer1..127; nearest-ties-to-even required | Explicit replacement of Note.velocity. It does not set releaseVelocity. |
| `note-start-offset-ticks` | Core `note`, owning Clip required | Signed integer tick offset; nearest-ties-to-even required | Offset from the bound source Note.start, not a new absolute onset. Result must obey inherited Clip/absolute-time constraints. |
| `note-duration-ratio` | Core `note`, owning Clip required | Positive dimensionless ratio; rounding must be none | Multiply the bound duration by the ratio, then round the resulting tick gate using nearest-ties-to-even. Gate must remain at least1 and satisfy existing containment. |
| `channel-gain-db` | Production `channel` | -120..24dB; rounding none | One desired channel-gain automation sample in the selected clock. |
| `channel-pan` | Production `channel` | -1..1; rounding none | One desired pan automation sample in the selected clock. |
| `device-parameter-normalized` | Production `device`, nonempty `parameterId` | 0..1; rounding none | One sample for an actually supported native parameter or declared Portable DSP parameter. Equal parameter names do not establish equivalence. |
| `vocal-expression-normalized` | Core `clip`, owning Track required, existing `voiceId`, and `vocalParameter` | 0..1; rounding none | One desired sample of dynamics/breathiness/tension/brightness/voicing for the Clip's matching voice performance. Existing note-specific/Clip-wide replacement semantics remain. |

An invalid destination type, incompatible rounding mode or out-of-domain result produces `domain-violation`. Nothing is clipped into a superficially successful result. Applying an onset offset does not automatically enlarge a Clip or repair lyric/notation/audio alignments. Applying a gate ratio does not resize an acoustic tail. The adopting host must reconcile affected references and preserve protected relationships.

Physical-target units are explicit. A milliseconds-to-ticks interpretation must author the appropriate mapping for the pinned tempo map and sample position; treating milliseconds as ticks is forbidden. A time-varying tempo or expressive audio transformation may need a different mapping/engine. A basic dimension alone does not imply that such a mapping exists.

## 9. Reports and provenance

A Report identifies one Interpretation and has `basis:"authored-fixture"` or `implementation-report`. Each Mapping appears exactly once in `evaluations`. A `proposed` evaluation supplies one legal numeric value, nonempty contributing lanes and an empty reason-code list. It means that the scalar interpretation produced a proposal; it is not a claim that the project changed, audio was rendered or an artistic goal was achieved.

`unresolved` means the known interpretation could not choose a legal value or target because of conflicting/absent inputs or constraints. `unsupported` means the receiving implementation cannot carry out a required meaning or operation. Either supplies at least one reason code and no value. Missing evaluations are incomplete reporting, not success.

| Reason code | Meaning |
|---|---|
| `unsupported-vocabulary` | Required dimension/scale meaning is not implemented. |
| `missing-resource` | Necessary calibration, mapping or other bytes are unavailable. |
| `missing-target` | Exact bound musical target does not resolve. |
| `clock-mismatch` | Source/Plan/Visit clocks do not form one valid interpretation clock. |
| `scope-mismatch` | Destination or sample does not meet target/position containment. |
| `no-active-lane` | No selected applicable curve exists at the sample tick. |
| `conflicting-required` | Active required values disagree. |
| `priority-tie` | Maximum-priority preferred values disagree. |
| `conflicting-values` | Preferred values disagree under reject-conflict. |
| `outside-mapping-domain` | A value lies beyond knots under reject policy. |
| `domain-violation` | Parameter, rounding, result or eventual inherited musical bounds are invalid. |
| `protected-or-strict-constraint` | Proposal would violate an existing mandatory preservation or scope rule. |
| `engine-required` | The available data/processor cannot realize a requested control, such as unavailable resynthesis or plugin control. |

`evidenceResourceIds`, when supplied, identify immutable local evidence bytes. An implementation report must describe actual work performed; an authored fixture must not masquerade as a measurement. Reproducibility1.0 may record a processor/environment/result comparison separately. No report embeds its own enclosing document hash, and no assertion of perceptual success follows from the scalar value alone.

## 10. Adoption, concurrent edits and re-interpretation

An implementation prepares proposed Core/Production/voice changes under normal host authority. Before adoption it compares the exact bound Score, Production and applicable Expression data with the active state. Stale inputs require a fresh interpretation against the new base, or rejection/preservation; updating only hashes is insufficient. Protected manual edits and strict constraints must remain intact.

Adoption reconciles affected Note/Clip IDs, lyric/phoneme mappings, notation, audio objects, automation and Take/Comp selections as applicable. It publishes a coherent new revision and rebinds dependent companions atomically. For generated audio, existing Generative Music1.1 candidate/adoption records retain their role. For ordinary host edits, the host's existing transaction owns the mutation. Expression does not add an arbitrary patch endpoint or widen Plugin Context/Distributed authority.

A source Note rendered differently on two Visits must not be modified twice globally. Existing performance/take realization semantics govern occurrence-specific outcomes. Changing an interpretation plan later does not retroactively change an already materialized Note or stored render.

## 11. Capability claims and preservation

Implementations should declare document read/preserve, vocabulary interpretation, scalar interpretation and actual realization as distinct capabilities in the Implementation Profile. Preserving an unknown lane does not imply support for its meaning. A declared `required` intention cannot be treated as met merely because an unknown field survived a round trip.

Subjective interpretation is extensible through explicit vocabulary/version and separately declared engine capabilities, not undocumented changes to the basic vocabulary. Unsupported optional data may be preserved; unsupported required interpretation must be reported. A minimal OSTF reader need not implement this profile to read an ordinary Score without an active required Expression companion.

## 12. Authored example

[03-musical-expression.ostfp](../examples/03-musical-expression.ostfp) contains a complete Score and native Expression companion. The original first Note velocity is80. A single rising-energy lane, with an explicit linear40..120 velocity mapping, yields an authored expected proposal60 at its first onset. The Score still stores80.

A second Interpretation selects two equal-priority lanes whose values disagree. Its authored report is unresolved with `priority-tie`; it does not use array order to choose. Both reports have `basis:"authored-fixture"`. No interpreter, editing engine or audio renderer was executed to produce this example.

The same project deliberately contains an existing Core phrasing Direction. [06-lite-loss-report.json](../examples/06-lite-loss-report.json) explains why strict collapse of that richer project into Lite1.0 is rejected. See [OSTF_LITE.md](OSTF_LITE.md) for the simpler input format and [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md) for native companion packaging.
