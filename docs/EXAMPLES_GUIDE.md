# OSTF 5.4.0 — Complete example guide

**Authored examples · 2026-11-26 · No runtime verification performed**

This guide explains every current physical example and the embedded Efficient Exchange and Generation Exchange scenarios. It identifies what each file represents, which schema entry applies, what is merely an expected illustration, and where the retained older examples remain available. The examples illustrate the written contracts; they do not override normative requirements or establish that an implementation executed them.

The current directory contains **13 physical example files**: **one native `.ostf` Score, six native `.ostfp` projects and six JSON files**. One illustrative catalog contains **29 complete Efficient Exchange envelopes**, all **13 operations**, **five scenarios** and **seven actual byte artifacts**. Another catalog contains **24 complete Generation Exchange 1.1 envelopes**, all **ten operations** and **five scenarios**, alongside a standalone current submission and candidate project. These counts distinguish repository files from packaged members and embedded messages; the standalone submission is also represented in its protocol catalog, not claimed as another unique operation.

## 1. Suggested reading order

For a small composition tool, read 01 and 02 first, then 07. They show compact authored music, its full Core counterpart and a deliberately small capability declaration. Read 03 and 06 together to see why richer musical intent cannot silently collapse into a simplified format.

For an audio/DAW implementation, read 04 and 05, then 09. They distinguish a selected processing plan, a selected retained-audio alternative and a reproduction/evidence declaration. Read 10 through 13 to connect those music owners to a frozen generation request, exact-byte submission and a separately delivered candidate.

For a client/server or AI adapter, read 07 and 08, then 10 through 13. Efficient Exchange stages and transfers scoped complete results; Generation Exchange submits generation jobs and delivers candidates. A successful transport or authored status example does not by itself apply music edits or execute an engine.

| File | Form and primary subject | Schema entry or interpretation |
|---|---|---|
| [01-song.ostfl.json](../examples/01-song.ostfl.json) | Complete OSTF Lite 1.0 input | Root of `ostf-lite-1.0.schema.json` |
| [02-expanded-song.ostf](../examples/02-expanded-song.ostf) | Complete Core 5.4 Score counterpart | Root of `ostf-5.4.0.schema.json` |
| [03-musical-expression.ostfp](../examples/03-musical-expression.ostfp) | Native Score plus Expression companion | Manifest 1.4, Core 5.4 and Musical Expression 1.0 roots |
| [04-portable-dsp.ostfp](../examples/04-portable-dsp.ostfp) | Native source audio, Production and portable processing plans | Manifest 1.4, Core 5.4, Production 0.7 and Portable DSP 1.0 roots |
| [05-dsp-fallback.ostfp](../examples/05-dsp-fallback.ostfp) | Native/portable alternatives with selected retained-audio fixture | Same native schema families as 04; existing Production selection is authoritative |
| [06-lite-loss-report.json](../examples/06-lite-loss-report.json) | Complete strict-collapse conversion report | `ostf-lite-1.0.schema.json#/$defs/ConversionReport`, **not** the Lite root |
| [07-implementation-profile.json](../examples/07-implementation-profile.json) | Complete authored implementation declaration | Root of `ostf-implementation-profile-1.0.schema.json` |
| [08-efficient-exchange.json](../examples/08-efficient-exchange.json) | Illustrative catalog wrapper with full envelopes and byte artifacts | Wrapper is not a protocol envelope; each `scenarios[].messages[]` uses the Efficient Exchange 1.0 root |
| [09-reproducibility.ostfp](../examples/09-reproducibility.ostfp) | Native Score, comparison artifacts and unexecuted observation records | Manifest 1.4, Core 5.4 and Reproducibility 1.0 roots |
| [10-generative-portable-project.ostfp](../examples/10-generative-portable-project.ostfp) | Full native project with Expression, DSP and a frozen Gen 1.1 request | Manifest 1.4, Core 5.4, Production 0.7, Expression 1.0, DSP 1.0 and Generative Music 1.1 roots |
| [11-generation-submit.json](../examples/11-generation-submit.json) | Complete unexecuted Generation Exchange `submit` | Root of `ostf-generation-exchange-1.1.schema.json` |
| [12-generation-candidate.ostfp](../examples/12-generation-candidate.ostfp) | Complete authored candidate artifact with changed Expression/DSP and a full output context | Same current native families as 10, with a Generative Music 1.1 Candidate; no adoption receipt |
| [13-generation-exchange.json](../examples/13-generation-exchange.json) | Illustrative catalog of complete current Generation Exchange envelopes | Wrapper is not a protocol envelope; each `scenarios[].messages[]` uses the Generation Exchange 1.1 root |

Schema paths in the table are relative to the release `schema/` directory. An OSTFP is a container, not one JSON object: its manifest and each recognized native JSON document have their own schemas, while ZIP/member/binding relationships also obey the normative container rules. A wrapper's label or filename does not make it a native protocol document.

Exact authored file hashes, lengths and example metadata are recorded in [EXAMPLE_CATALOG.json](EXAMPLE_CATALOG.json). These are byte/inventory facts, not test outcomes.

## 2. Common packaging and authorship conventions

The six native OSTFP examples use Manifest 1.4 and actual enclosed Score 5.4 bytes. A package begins with a stored, uncompressed `mimetype` member containing the exact no-newline ASCII `application/vnd.ostf-project+zip`, followed by `manifest.json`. Descriptors bind the actual document/resource bytes. Resource IDs remain scoped to their owning document and mapped through the manifest.

Synthetic waveform fixtures are original source/reference signals. They are not recordings of an executed DSP graph, a deployed singing model or a measured plugin. A portable processing plan can be selected in Production while remaining unrendered in this authored package. The distinction is explicit in the example metadata.

`authored-fixture` means that a record was written to explain the contract. Expected proposals, rejections and transaction outcomes describe intended branches, not a service log. In Reproducibility, all fixture observations have `status:"not-run"`; an expected outcome never changes that status.

Ordinary JSON/ZIP serialization, exact lengths/hashes, source-signal construction and writing illustrative records were part of creating the files. No schema validator, converter, interpreter, transaction engine, DSP renderer, plugin, AI generator or interoperability test was run for this publication.

## 3. Example 01 — compact authored music

`01-song.ostfl.json` is a complete standalone **OSTF Lite 1.0.0** document titled “A path into the chorus”. It supplies tempo 128, meter `4/4`, key `Am`, one melody name, untimed Japanese lyric text and two eight-bar sections.

Verse uses the chord pattern `Am, F, C, G`; Chorus uses `F, G, Am, Am`. The exact repetition/timing rule belongs to [OSTF_LITE.md](OSTF_LITE.md); a reader must not guess a different duration for each chord based on its display label.

There are five authored notes. One Verse note begins at the exact rational quarter position `[4,3]` and lasts `[2,3]`. Another omits velocity deliberately. Omission remains unspecified; it is not silently replaced with a stored default. The two lyric lines are text, with language `ja`, and do not claim note/phoneme timing or sung audio.

This file is not an abbreviated native Score, a rendered song or an active OSTFP companion. Its root `format` is `OSTF-Lite`, and its `version` is the Lite syntax version. A consumer expands it using the defined mapping before treating the result as Core 5.4.

## 4. Example 02 — full Core counterpart

`02-expanded-song.ostf` is the independently authored full **Core 5.4.0** counterpart of 01. It has the required native collections, fixed PPQ 960, 16 separate chord events, one melody Track, two Clips and five Notes. IDs follow the Lite mapping rules.

| Source element | Authored Core representation |
|---|---|
| Verse, eight bars of 4/4 | Section `lite.section.1`, start 0, duration 30,720 ticks |
| Chorus, eight bars of 4/4 | Section `lite.section.2`, start 30,720, duration 30,720 ticks |
| Exact `[4,3]` note onset | Clip-local Note start 1,280 ticks |
| Exact `[2,3]` note duration | Note duration 640 ticks |
| Omitted Lite velocity | Velocity remains omitted in the matching Core Note |
| Japanese lyric text | Preserved as the corresponding untimed native lyric text |

The file illustrates the deterministic expansion contract. It is not represented as output from an executed converter. A reader can compare the written representations to understand the rules, but this release does not present such inspection as a test result.

Section positions use the source-global timeline; Note positions remain Clip-local. This separation matters when creating partial excerpts, changing section placement or translating note positions for DSP input. Reading this Core file does not select an instrument or synthesize its melody.

## 5. Example 03 — intent, interpretation and conflict

`03-musical-expression.ostfp` is a complete native project with `score.ostf` and `expression.json`. The Score extends the simple song with an existing Core phrasing Direction. The new companion binds the exact Score bytes and retains the independent musical intent/interpretation records.

Its `energy.main` lane addresses Track `lite.melody` over the full source Tick range, with a rising linear shape. A second preferred lane, `energy.alternate`, deliberately conflicts at equal priority. The lanes retain their exact vocabulary/dimension identity, scope and interpretation context; an energy value is not a universal measured emotion or a hidden volume control.

Two authored reports show different cases:

| Interpretation | Authored report | Meaning |
|---|---|---|
| `velocity.main` | `proposed`, value 60 | One explicitly selected energy lane maps its first value through a declared linear velocity range 40..120. |
| `velocity.conflict` | `unresolved`, reason `priority-tie` | Two selected equal-priority lanes disagree; storage order does not pick a winner. |

The original first Note still stores **velocity 80**. The proposed value 60 is not applied to it. No interpreter, editor or audio renderer was executed. Both reports explicitly have `basis:"authored-fixture"`.

This demonstrates the separation between authored intent, a concrete interpretation/proposal, conflict resolution and host adoption. The existing Core Direction is retained rather than moved into a second canonical Track owner. See [MUSICAL_EXPRESSION.md](MUSICAL_EXPRESSION.md) for the exact mapping and conflict rules.

## 6. Example 04 — portable processing plan and primitive repertoire

`04-portable-dsp.ostfp` contains a real mono synthetic source WAV, an audio-only Core/Production arrangement, actual FIR coefficient bytes and a native Portable DSP companion.

The effect device explicitly selects graph `portable-chain` with `rendererSelection:"portable"`. Its processing plan includes gain, normalized biquad coefficients, FIR, saturation, linked compression, lookahead limiting and an explicit causal feedback echo. The finite tail and compensation are authored separately. The two-tap coefficient resource contains actual little-endian binary64 data and uses a `dspResource` binding.

The same DSP companion also stores graph `voice-demo`, an **unselected** instrument illustration. It uses concrete note controls, an oscillator/sample combination, matrix and multiplication, an ADSR, velocity scaling and a control oscillator. Together the two graphs contain every defined node kind:

`constant`, `gain`, `mix`, `matrix`, `biquad`, `delay`, `compressor`, `limiter`, `fir`, `saturator`, `oscillator`, `samplePlayer`, `envelope`, `multiply`, `controlMultiply`.

The optional `example.json` is an illustrative supplement with family `OSTF-Authored-DSP-Example`, not another native DSP owner. It documents that no runtime was executed and includes a complete `NoteEventSequence` example. That nested object uses `ostf-portable-dsp-1.0.schema.json#/$defs/NoteEventSequence`; its wrapper does not use that schema root.

**No processed output audio is supplied.** A selected plan in this authored project describes what a capable renderer would execute. The preserved source WAV is not relabeled as the output of the graph. The stored instrument graph is not selected by a Production device and does not cause automatic playback.

See [PORTABLE_DSP.md](PORTABLE_DSP.md) for sample-clock ordering, typed ports, initial conditions, arithmetic, parameter mappings, the fifteen algorithms and rendering limitations.

## 7. Example 05 — selecting retained audio honestly

`05-dsp-fallback.ostfp` illustrates three distinct representations: a native plugin descriptor, a stored portable graph and an independently authored retained-audio fixture. It does not assert that the native plugin was installed or that either processor produced the retained WAV.

The actual audible-selection state is expressed through Production:

- The source channel is muted.
- Its native device and portable alternative remain preserved.
- The retained channel is active and contains the selected retained-audio region.
- The retained channel has no copy of the source effect chain, avoiding accidental second processing.

`dsp.json.renderAlternatives[]` associates the stored alternative with a source Tick scope, an existing Production audioSource and existing regions. Its relationship is **`unassessed`**, with basis **`authored-fixture`**. This record describes the association; it does not itself activate a channel or establish acoustic equivalence.

The main distinction is between preserving a processor/state, rendering an available graph, and playing stored output bytes. Selecting retained audio does not restore unavailable native editing or re-synthesis capability. Any actual equivalence observation would be recorded separately in Reproducibility.

## 8. Example 06 — strict Lite collapse rejection

`06-lite-loss-report.json` is a complete **OSTF-Lite-Conversion-Report 1.0.0** object. Its schema entry is the Lite schema's `$defs/ConversionReport`; applying the Lite song root to the entire report would be the wrong document type.

It references the exact 03 package and declares `direction:"collapse"`, `policy:"strict"`, `basis:"authored-fixture"` and `status:"rejected"`. The three reported losses are:

| Reported loss | Why strict collapse cannot silently proceed |
|---|---|
| Core Track Direction at `/tracks/0/directions` | Lite 1.0 has no representation for this authored phrasing direction. |
| Native Expression companion | Intent lanes, interpretation plans and reports would be lost. |
| Package identity/manifest information | A standalone Lite document cannot retain the complete native package identity and byte-binding manifest. |

This is an authored expected rejection. **No Lite output is claimed and no converter was executed.** The full 03 project remains the authoritative source. A future converter can offer a separately requested permissive projection, but it must retain its real loss/identity report rather than present it as faithful strict collapse.

## 9. Example 07 — a small implementation declaration

`07-implementation-profile.json` is a complete **Implementation Profile 1.0.0** declaration for an “Illustrative Basic Reader”. Its one claim covers module `basic`, actions `read` and `preserve`, and exact Core version `5.4.0`. It declares a 10,485,760-byte project limit and JSON-depth limit 64, with one coherent offer referencing the claim.

The claim's scope is complete **for that Basic action contract**, not for every OSTF module. It does not claim write, edit, render, generation or exchange support. Its basis is `authored-fixture`, evidence is empty, and no real SDK implementation or observed compatibility is represented.

The file demonstrates that a small tool can describe its useful scope without claiming all DAW/AI functionality. The exchange catalog in 08 mentions this file as an independent example; it does not claim that this Basic reader implemented the exchange scenarios. See [IMPLEMENTATION_PROFILES.md](IMPLEMENTATION_PROFILES.md).

## 10. Example 08 — complete Efficient Exchange scenarios

`08-efficient-exchange.json` has `format:"OSTF-Authored-Exchange-Catalog"`. It is an **illustrative wrapper**, not one native protocol envelope and not an OSTFP archive. Its `execution` object explicitly records `authored-fixture`, `serviceExecuted:false` and `verificationPerformed:false`.

### 10.1 Bound byte artifacts

The catalog contains seven actual Base64 byte artifacts with their exact digests and lengths:

| Artifact ID | Contents and applicable entry |
|---|---|
| `base-score` | Complete Core 5.4 source bytes |
| `result-score` | Independently authored expected Core 5.4 result bytes |
| `base-manifest` | Manifest 1.4 for the source state |
| `result-manifest` | Manifest 1.4 for the expected result state |
| `base-inventory` | Efficient Exchange `$defs/Inventory` source-state bytes |
| `result-inventory` | Efficient Exchange `$defs/Inventory` expected-result bytes |
| `proposal` | Efficient Exchange `$defs/Proposal` bytes |

The music example is intentionally small. Only `song.title` and `document.revisionId` change; musical content remains the same. The project-level manifest title is retained, while its Score digest changes. An authored byte recipe has three copy segments and two literal segments describing how to reconstruct the independently supplied expected Score bytes. **That recipe was not executed during this publication.**

Exact bytes and parsed object views serve different purposes. A reader must not replace one with a new JSON serialization while retaining its old digest. The catalog is not a claim that a partial fragment or a short source chunk contains the complete base project. Its setup states that the host already owns the complete base.

### 10.2 The thirteen operations

Each object in `scenarios[].messages[]` is a complete envelope using `ostf-efficient-exchange-1.0.schema.json`. The catalog covers:

| Operation | Illustrated responsibility |
|---|---|
| `inventoryRequest` | Request an inventory under explicit transfer limits |
| `inventory` | Return exact bound inventory bytes and its object view |
| `blobRequest` | Request an exact bounded byte interval |
| `blobChunk` | Return original bytes with interval and chunk identity |
| `fragmentRequest` | Select scoped JSON values and request dependency information |
| `fragment` | Return selected values with coverage/omission context |
| `propose` | Submit one immutable scoped proposal for staging |
| `proposalStatus` | Report monotonic waiting/ready/terminal transaction state |
| `statusRequest` | Query the exact retained transaction/proposal |
| `commit` | Request application under the exact proposal/base and host authority |
| `commitResult` | Distinguish applied, not-applied and unknown outcomes |
| `discard` | Discard uncommitted staging without undoing an applied result |
| `diagnostic` | Explain a rejected/unsupported condition |

### 10.3 Five scenarios and their boundaries

| Scenario | Envelopes | What it shows |
|---|---:|---|
| `normal-stage-commit-replay` | 18 | Inventory and fragment reads; a bounded chunk; staged proposal; missing result-manifest transfer; ready state; applied commit; idempotent replay and retained terminal status |
| `alternative-stale-base` | 3 | Alternative continuation from ready: a later user edit makes the base stale, so application is rejected |
| `alternative-discard` | 4 | Alternative continuation from ready: discard wins before commit; a subsequent commit is not applied |
| `bounded-transfer-rejection` | 2 | A deliberately out-of-bounds request and its expected limit diagnostic |
| `alternative-unknown-outcome` | 2 | Commit recovery when actual application cannot be established; no automatic resubmission under a new key |
| **Total** | **29** | **All thirteen operation names** |

The alternative scenarios are separate continuations. They do not append contradictory terminal states after the normal path's applied result. The oversized `ex-026` request is a **negative example**: its requested byte count exceeds both the blob length and the allowed bound. It is not offered as a valid positive transfer request.

Applied statuses in this catalog are authored expected states. No actual project transaction, network service, byte-recipe executor or recovery test ran. Normative state transitions and integrity obligations are in [EFFICIENT_EXCHANGE.md](EFFICIENT_EXCHANGE.md), with conceptual SDK interfaces in [SDK_CONTRACT.md](SDK_CONTRACT.md).

## 11. Example 09 — declaration, expectation and observation

`09-reproducibility.ostfp` contains a minimal Score, native `reproducibility.json` and two small independently authored JSON resources. The resources have different textual representations and are intended to illustrate the difference between exact stored bytes and parsed JSON values.

There are three authored claims, all with assertion `unknown`, and three observations:

| Observation | Status | Expected outcome | Meaning of the authored case |
|---|---|---|---|
| `expected-retention` | `not-run` | `met` | Retrieval of the exact supplied artifact would preserve its bytes. |
| `expected-json-equivalence` | `not-run` | `met` | The two authored JSON texts are intended to express the same JSON values under the declared criterion. |
| `expected-byte-difference` | `not-run` | `unmet` | Whitespace, ordering and number-token spelling differ, so a byte comparison has a different expected result. |

**None is an executed comparison or a measured pass.** The status remains `not-run` even where `expectedOutcome` is `met`. No fictional execution environment, measurements or observation timestamp is supplied.

The exact resources demonstrate what is pinned by a subject/reference. They do not assert audio equivalence, model reproducibility, perceptual quality or successful replay of a process. A future real observation would retain its actual criteria, evidence and conditions through [REPRODUCIBILITY.md](REPRODUCIBILITY.md).

## 12. Example 10 — integrated Expression/DSP generation context

`10-generative-portable-project.ostfp` is a full current native project. It combines the actual richer Score/Expression material from 03 with the source/processing material from 04, authored for the combined Score's timebase. It adds a melody channel and an explicit portable instrument selection alongside the audio channel. It retains the original source WAV and actual coefficient bytes.

The parent project contains:

- `score.ostf` — the canonical music, including the existing phrasing Direction.
- `production.json` — audio and melody channels, device selections, source placement and audio asset ownership.
- `expression.json` — the native intent lanes, interpretations and authored reports.
- `dsp.json` — the native effect/instrument graphs and nonaudio coefficient resource.
- `generation.json` — one immutable Generative Music 1.1 request, its authored capability offer and its active context.
- `contexts/base.ostfp` — a separate complete history-free musical snapshot.
- `resources/request.json` — the actual original UTF-8 bytes of the request used by 11.

The base snapshot contains **both native Expression and native DSP**, plus Score, Production and their actual asset closure. It uses the corresponding project identity/title and musical document/descriptor identities, while omitting generation history. The complete parent and history-free snapshot are different artifacts with their own exact hashes. A context is not reduced to Score/Production when new native music owners are present.

### 12.1 The unexecuted request

Request `request-structured-transform` uses operation `transform` and output mode `symbolic`. It asks for the actual native `expression` and `portable-dsp` outputs at project granularity, each required with complete declared coverage. Its prompt asks for expressive intent and graph parameters appropriate to a brighter chorus while retaining required identities and protected music data.

Its write target contains the Expression and DSP documents. The full Score and Production documents are supplied as read context and also explicitly protected. This gives useful surrounding music without widening the write scope. A later candidate would still have to maintain the protected references, actual dependency closure and native integrity rules.

The selected capability/offer is explicitly `authored-fixture`. It declares structured document output and states that no deployed model, graph editor or audio renderer was executed. There are **no candidate or adoption records**. `candidateCount:1` is the request, not evidence that a candidate was produced.

This case demonstrates that a generator can return public processing and expression data without claiming a completed audio render. It is a symbolic request; it does not fabricate the audio/alignment obligations of a hybrid request. Actual graph execution, acoustic quality and later host adoption remain separate capabilities.

## 13. Example 11 — current Generation Exchange submission

`11-generation-submit.json` is one complete **Generation Exchange 1.1.0** `submit` envelope. It uses the request in 10 and includes:

| Payload field | Bound material |
|---|---|
| `idempotencyKey` | The declared identity for the illustrative submission |
| `request` | The readable complete request object |
| `requestBytesBase64` | The original UTF-8 request bytes, encoded as Base64 |
| `requestSha256`, `requestByteLength` | Identity and length of those original request bytes |
| `requestProject` | The exact complete `10-generative-portable-project.ostfp` artifact |

The `requestProject` is the **full parent project**, not its history-free base snapshot. It supplies the generation companion, selected capability and request/resource closure needed by the submission. The snapshot remains the request's pinned musical context within that parent.

The envelope sits outside the referenced project and neither the request nor project contains its own enclosing digest. This avoids inventing a canonical JSON serializer or a self-hash cycle. Relative artifact locators refer to the sibling example as authored and remain subject to host access policy.

No submission was sent, no job was accepted, and no generator ran. The file illustrates exact-byte binding and native family versions. It does not include a fabricated job state or result. Current amendments are in [GENERATION_INTEGRATION.md](GENERATION_INTEGRATION.md), with the complete adopted exchange semantics in the [integrated manual](COMPLETE_MANUAL.md).

## 14. Example 12 — actual authored candidate and separate output context

`12-generation-candidate.ostfp` is a complete current native project containing a **hand-authored Generative Music 1.1 Candidate**. It continues the request material from 10 and supplies actual changed Expression/DSP bytes, their resource closure and a separate complete output snapshot. The artifact is supplied to illustrate the result format; no AI model or generation service created it.

The two intentional musical document changes are:

| Native document | Addressed value | Base | Authored output |
|---|---|---:|---:|
| `expression.json` | Lane `energy.main`, point at source tick 30,720 | 0.75 | 0.8 |
| `dsp.json` | Graph `portable-chain`, node `feedback`, `gain` | 0.25 | 0.2 |

The protected Score and Production bytes, original request bytes, selected authored capability/offer, base snapshot and source/coefficient resources are retained. Musical IDs are retained. The changed energy point and feedback coefficient illustrate editable public structure; they do not establish that a rendered chorus is brighter or musically better.

### 14.1 Two complete musical contexts

The generation companion retains base context `base-with-expression-and-dsp` and adds output context `output-with-expression-and-dsp`. `activeContextId` names the output. Each context points to its own actual history-free OSTFP snapshot with complete Score, Production, Expression, DSP and required resources. The full result project contains the generation record; neither musical snapshot copies that generation history into itself.

The two contexts deliberately have identical Score and Production hashes while their Expression and DSP bytes differ. This demonstrates why exact musical context identity includes **every present native music owner**. Comparing only Score and Production would miss these edits. An unchanged protected document does not make the whole music state unchanged.

Candidate `candidate-structured-transform` binds the original request, capability, coherent offer, base context and output context. Its two output selections address the complete native Expression and DSP documents in the output context. Their coverage is declared at **project granularity**, with the corresponding full selection as the universe and no gaps. This does not claim note, phoneme, stem or waveform alignment. The actual output snapshot also contains the sources and coefficients needed by the graph; the candidate is not just a list of changed values.

### 14.2 Authored assessment and adoption boundary

The Candidate's origin and both assessments have `basis`/kind `authored-fixture` as appropriate to their record types. The two assessment statuses are `met` to illustrate the expected structural result: each requested native output is supplied. Their details explicitly exclude performed verification, acoustic measurement and artistic acceptance. These assessment records are distinct from Reproducibility observations; the `not-run` observation rule in 09 remains unchanged.

`editabilityClaims` is empty and the reproduction declaration is `stored-output-only`. Those values do not establish a running editor, successful process replay, measured DSP equivalence or synthesized audio. The changed public graph remains an unexecuted processing description.

There is **no adoption receipt**. A deliverable project can present the candidate output as its own active context while remaining a staged result relative to the receiving user's project. Candidate publication, protocol success and the illustrative assessments do not mutate that receiving project. Any later application remains subject to its current complete base, protected scope and host authority under the adopted generation contract.

## 15. Example 13 — complete current Generation Exchange scenarios

`13-generation-exchange.json` is an illustrative **OSTF-Authored-Generation-Exchange-Catalog** wrapper. The wrapper itself is neither a Generation Exchange envelope nor an OSTFP. Its `schemaEntry.path` points to `../schema/ostf-generation-exchange-1.1.schema.json` and applies to **each `scenarios[].messages[]` object**. All 24 such objects are complete authored envelopes.

The setup binds the original request bytes in 10, the exact full request project 10, the standalone submission 11 and the exact full result project 12. The normal path includes that original submission. Candidate publication points to the real supplied candidate artifact, rather than to a nonexistent render or an inline partial music document.

Project artifact digests identify the full original ZIP bytes. Repacking identical member contents into a new archive is not automatically the same bound artifact. The base and output snapshot identities remain separate from the complete parent/result archive identities. Resource locators do not grant credentials, code-execution permission or project-write authority.

### 15.1 The ten operations

| Operation | Illustrated responsibility |
|---|---|
| `capabilitiesRequest` | Request capabilities suitable for the intended operation, output mode and conditions |
| `capabilitiesResponse` | Return the applicable coherent authored offer and its bound capability declaration |
| `submit` | Submit original request bytes and the complete bound request project under an idempotency key |
| `submission` | Accept, replay or reject submission without inventing a second accepted job |
| `statusRequest` | Request the retained state of the identified job |
| `jobState` | Report a monotonic authored job snapshot and its published candidate references |
| `cancel` | Request cancellation of that job |
| `cancellation` | Distinguish a requested cancellation from an already terminal result |
| `candidate` | Publish the immutable candidate identity and exact result project artifact |
| `diagnostic` | Report an independent service-level condition with its bounded meaning |

Capability discovery in this catalog uses the Generative Music engine/offer model. The unrelated implementation declaration in 07 is not substituted for an engine offer, and this authored response is not evidence of a deployed engine.

### 15.2 Five scenarios and their boundaries

| Scenario | Envelopes | What it shows |
|---|---:|---|
| `normal-success-late-cancel-replay` | 13 | Capability discovery, the original submission, queued/running states, actual candidate artifact publication, success with the one requested candidate, late cancellation and same-key replay of the same terminal snapshot |
| `alternative-early-cancellation` | 5 | Alternative suffix after the running state, before publication: cancellation request, cancelled terminal state without a candidate, and repeated cancellation returning that same terminal snapshot |
| `alternative-failure` | 3 | Alternative suffix after running: failure with a diagnostic, followed by polling that returns the same failed snapshot |
| `alternative-submission-rejection` | 2 | Independent submission rejected before any job exists because the hypothetical peer cannot obtain the required project bytes; diagnostic `RESOURCE_UNAVAILABLE` |
| `independent-service-diagnostic` | 1 | A complete `LIMIT_EXCEEDED` diagnostic with no associated job or state transition |
| **Total** | **24** | **All ten current operation names** |

In the normal path, the accepted job starts at sequence 0, runs at sequence 1, exposes the candidate at sequence 2 and succeeds at sequence 3. Late cancellation does not rewrite that terminal outcome. Same-key replay returns the retained job snapshot rather than creating a new generation attempt.

The cancellation and failure alternatives replace the normal suffix after the running state. They do not append cancellation or failure after success. The unavailable-project alternative starts without an existing job or idempotency record; it is not a retry against a previously accepted job. The independent limit diagnostic belongs to neither continuation. These boundaries explain the examples' ordering without creating contradictory transitions for one job.

Every catalog execution flag is false, and all service/job outcomes are illustrative authored states. No messages were sent, no job queue was run, no cancellation race was exercised and no AI or DSP process was executed. Actual manually authored output bytes in 12 make the delivery relationship concrete; they do not turn this catalog into a service log. The host-adoption boundary remains the one described in 14 and the normative generation documents.

## 16. Coverage map and limits

| Subject | Current examples |
|---|---|
| Small authoring syntax and deterministic Core mapping | 01, 02 |
| Existing Core intent plus native Expression | 03, 10, 12 |
| Explicit interpretation proposal and unresolved conflict | 03 |
| All fifteen Portable DSP primitive kinds | 04 |
| Actual audio/coefficient resource ownership | 04, 05, 10, 12 |
| Native/portable/retained-audio selection distinctions | 05 |
| Loss-reporting strict collapse | 06 |
| Small orthogonal implementation capability | 07 |
| All thirteen Efficient Exchange operations | 08 |
| Chunking, fragments, byte recipes and atomic staging | 08 |
| Stale base, discard, bounded rejection and unknown outcome | 08 |
| Stored bytes versus semantic comparison, with no invented observation | 09 |
| Complete context closure including new musical owners | 10, 12 |
| Expression/DSP generation outputs with protected Score/Production | 10, 12 |
| Current exact-byte Generation Exchange submission | 11 |
| Actual authored candidate state with separate output context | 12 |
| All ten current Generation Exchange operations and their job/cancellation boundaries | 13 |

The set covers these written subjects and operation vocabularies. It does not enumerate every legal combination, establish universal musical input coverage or certify an implementation. Negative/unknown cases are intentional parts of the examples. An assertion, a proposal, an expected branch, a selected plan and an executed result remain distinct.

## 17. Preserved 5.3 and earlier examples

The exact [OSTF 5.3 distribution archive](../inherited/OSTF_5.3.0_GitHub_Release.zip) remains included without rewriting its documents or examples. Inside that archive:

- `docs/EXAMPLES_GUIDE.md` explains its **13 historical physical examples**.
- `docs/EXAMPLE_CATALOG.json` contains **23 historical Generation Exchange 1.0 message envelopes**, covering that protocol's ten operations across five scenarios.
- Its examples include MIDI-free generated audio, inherited notation/audio, staged versus adopted candidates, vocal and lyric requests, mixture/stem limits, partial regeneration, engine continuity, unavailable required editing, stale-base rejection and candidate delivery.
- Its retained baseline archive preserves the 5.2 examples and earlier adopted source material at their original versions.

These are **historical examples at their authored versions**, not additional current 5.4 files or current Generation Exchange 1.1 messages. They must not be silently relabeled. Their original guides explain any authored fixture or prior-report boundaries. Historical status statements do not become evidence of 5.4 verification.

The current package therefore keeps complete earlier source material while presenting a smaller current set focused on 5.4's additions and integrations. For normative family bindings and conversion behavior, use [PACKAGE_AND_MIGRATION.md](PACKAGE_AND_MIGRATION.md), [CONFORMANCE.md](CONFORMANCE.md) and the [complete integrated manual](COMPLETE_MANUAL.md).
