# OSTF Lite 1.0.0

**Normative expansion format for OSTF 5.4.0.** Schema: [ostf-lite-1.0.schema.json](../schema/ostf-lite-1.0.schema.json). Exact identifiers: `format:"OSTF-Lite"`, `version:"1.0.0"`.

## 1. Purpose and scope

OSTF Lite is a small, standalone way to author a song's title, global tempo/meter/key, full-bar sections, whole-bar chord labels, one optional melodic track and optional untimed lyric text. It expands into ordinary Core5.4.0. An application supporting this input subset need not implement Portable DSP, generation engines, notation, audio analysis or a complete DAW.

Lite is not an alternate native Score inside OSTFP. A package's active Score remains a complete `.ostf` document with the current Core discriminator and required fields. A Lite file may be retained as a supplemental source attachment. It does not automatically replace or govern an independently edited Score, and source/update identity is never inferred from a matching title.

Expansion below is deterministic at the JSON logical-value level. It specifies every emitted field, omission, array order, ID, timing and default. It does not fix whitespace, JSON member ordering, numeric lexemes, line endings or the SHA-256 of a serializer's bytes. Exact-byte references use the actual serialized output. No synthesized sound, chord voicing, accompaniment, lyric alignment or notation is invented by expansion.

## 2. Minimal input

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

Omitted meter means4/4. Each chord-list element occupies exactly one whole bar, so the Verse's four-element pattern repeats twice across eight bars. The Chorus also repeats its four-element pattern twice; its two adjacent `Am` entries remain separate one-bar events. The four labels are not stretched to two bars each. This rule is part of Lite1.0, not a guess made by a converter.

## 3. Input fields and explicit defaults

| Field | Required | Meaning and omission rule |
|---|---|---|
| `format` | Yes | Exactly `OSTF-Lite`. |
| `version` | Yes | Exactly `1.0.0`. |
| `title` | Yes | String copied verbatim to song.title; may be empty. |
| `tempo` | No | Quarter notes per minute, greater than0 and no more than1000. Omitted means120 for expansion. |
| `meter` | No | ASCII `n/d`: n1..64, d in1,2,4,8,16,32,64. Omitted means`4/4`. No spaces or leading zeroes. |
| `key` | No | ASCII A..G, optional `#` or `b`, optional final lowercase`m`. No final`m` means major. Omission leaves song.key absent. |
| `sections` | Yes | Nonempty ordered list of sequential sections. |
| `melodyName` | No | Name of the single melodic track. Presence forces that track to exist, even if it has no notes. Omission uses `Melody` only if notes require a track. |
| `lyrics` | No | One whole, untimed text string. Preserve Unicode and line breaks exactly. |
| `lyricLanguage` | No | Authored language-tag string for that lyric document; requires lyrics. Omission remains omission. |

Defaults are procedures of Lite expansion. JSON Schema `default` annotations alone do not modify an input document. No field is inserted into the original Lite object unless the caller explicitly saves a separate normalized input.

Duplicate JSON member names, nonfinite numbers and unrecognized fields are not accepted as valid Lite input. A receiver must not silently discard an unknown required meaning or treat a differently versioned input as1.0. Strings are not automatically trimmed, transliterated, case-folded or Unicode-normalized. Unknown titles, section names, literal chord labels and lyric text remain authored text.

## 4. Section and chord-pattern rules

Every Section requires nonempty `name` and integer `bars` from1 through65536. Sections are concatenated in array order beginning at source tick0. Lite1.0 has no pickups, negative time, gaps between sections, overlapping sections, repeats of entire sections, variable meter, tempo changes or partial bars.

`chords` may be omitted or empty, meaning no harmony events in that Section. A nonempty pattern contains nonempty literal strings or `null`. Its length must divide the Section's bar count exactly. A `null` position emits no chord event for that bar; it does not emit a chord called "null", continue an earlier event or silently imply a tonal resolution. Existing note playback is unaffected.

A chord label is copied literally. Expansion does not parse it into root/intervals/bass or render it. Complex symbols such as slash chords may be stored as labels, but a consumer cannot claim that Lite supplied structured pitch classes for them. Explicit structured harmony requires full OSTF. `N.C.` is a literal label; use `null` when the Lite intent is to emit no harmony event.

The pattern repetition applies to `chords` only. Notes are authored once at their explicit positions within the Section. There is no implied rhythmic accompaniment, strumming, bass line, scale, instrument or MIDI Program Change.

## 5. Notes and exact quarter-note positions

An optional Section `notes` array contains pitched events for the one melodic track. Every Note has `at`, `duration`, integer `pitch`0..127, and optional integer `velocity`1..127. Notes may overlap; the single track may contain chords/polyphony. Input array order is retained, including simultaneous or otherwise unsorted onsets. Duplicate events are not merged.

Times use **quarter-note units**, independent of the meter denominator. They are section-local for `at`, and positive durations for `duration`. Each field has two supported forms:

| Form | Example | Meaning |
|---|---|---|
| A nonnegative/positive number that is a multiple of0.25 | `1.5` | One and a half quarter notes. The0.25 grid is a sixteenth note. |
| An exact two-integer array `[numerator,denominator]` | `[1,3]` | One third of a quarter note. |

Rational denominators must be positive divisors of960, as enumerated in the schema. Fractions need not be reduced. The numerator is nonnegative for position and positive for duration. Conversion multiplies the exact quantity by960; no quantization is permitted. A denominator such as7 cannot be silently rounded onto the grid; full OSTF Notation or another explicit representation must be used when required.

Every emitted tick, Section sum and Note end must remain within0..9007199254740991. A Note's converted gate is at least1. Its onset plus gate must fit within its Section. There are no negative anticipations or cross-section note gates in Lite1.0. A producer must report that input as outside this subset rather than resize or split it silently.

Omitted velocity remains absent in Core. It does not become100,127 or a host's preview default. There are no Note-Off velocity, probability, deviation, enabled-state, fixed-trigger, MIDI channel, MPE, CC, bend, pressure, keyswitch or sound-slot fields in this subset.

## 6. Deterministic expansion: timeline and identity

The target is Core **5.4.0** with **PPQ960**. Let n/d be the resolved global meter. The integer bar length B is `960*4*n/d`; the allowed denominators divide3840, so B is integral. Let section index i begin at1, section start S1=0, duration Di=`bars_i*B`, and subsequent start Si+1=`Si+Di`. Let total duration T be the sum of Di.

Emit the following timeline exactly, apart from JSON member order:

- `timeline.sections` in input order, each with `id:"lite.section.<i>"`, the literal name, `start:Si` and `duration:Di`.
- `tempoChanges:[{"at":0,"bpm":resolvedTempo}]`.
- `meterChanges:[{"at":0,"numerator":n,"denominator":d}]`.
- `duration:T` and `barOrigin:0`.
- No keyChanges or other optional timeline fields.

Indices in generated IDs are unpadded base10 positive integers. Names, pitches, labels and content hashes never determine IDs. Existing IDs in a separate target project must not be overwritten because they happen to use the same `lite.` prefix. Expansion creates a fresh document; importing its content into another project needs the host's normal identity reconciliation.

For Section i and its local one-based bar b, let j=`(b-1) modulo patternLength`. A nonnull pattern value emits:

```json
{
  "id": "lite.chord.<i>.<b>",
  "start": "Si + (b-1)*B",
  "duration": "B",
  "label": "literal pattern value"
}
```

The strings used for formulas in this explanatory block stand for the calculated numeric values; they are not literal Core data. Chords are ordered by Section and bar. Do not merge adjacent equal labels, omit their identities, add parsed intervals or extend a chord through a null bar. Emit `harmony.scales:[]`.

## 7. Deterministic expansion: melody, lyrics and song

Emit a melodic track when `melodyName` is present or at least one Section contains at least one Note. Otherwise `tracks:[]`, and omit song.primaryMelodyTrackId/song.melodyTrackIds.

When emitted, the one Track has exactly `id:"lite.melody"`, `name` equal to the provided melodyName or `Melody`, `trackType:"melodic"`, and `clips`. For every Section, including empty-note Sections, emit one Clip in Section order with `id:"lite.clip.<i>"`, `start:Si`, `duration:Di`, and a `notes` array. Emit no implicit instrument, soundSource, MIDI routing, direction, enabled flag, Clip name or other optional field.

For Note index k within its Section, beginning at1, emit `id:"lite.note.<i>.<k>"`, Clip-local `start:960*at`, `duration:960*duration`, and the literal `pitch`. Copy velocity only when present. Preserve note order; do not sort or coalesce. The song contains `primaryMelodyTrackId:"lite.melody"` and `melodyTrackIds:["lite.melody"]` when the track exists.

The song always contains the literal title. If key is present, parse the first letter into tonic.step, map absent accidental to0, `#` to1 and `b` to-1, and emit:

```json
{
  "state": "tonal",
  "tonic": {"step": "A", "alter": 0},
  "mode": "minor",
  "label": "Am"
}
```

This example shows `Am`; the actual spelling and suffix determine the values. Absence of the suffix emits mode`major`, presence emits`minor`. Preserve the original key spelling as label. Do not derive a scale definition or automatically change Note pitches to fit this key.

If lyrics is absent, emit `lyrics:{"documents":[],"phrases":[],"units":[],"alignments":[]}` and omit song.primaryLyricDocumentId. If lyrics is present, including an empty string, emit exactly one document with `id:"lite.lyrics"` and optional copied language; one phrase with `id:"lite.lyric.phrase"`, `documentId:"lite.lyrics"` and the complete literal text; empty units and alignments; and `song.primaryLyricDocumentId:"lite.lyrics"`. Do not split newlines, infer timing, phonemes, lyric units, note alignments or Voices. A melodic track plus lyric text does not automatically establish a sung voice relationship.

## 8. Complete target shape and omissions

Every expansion emits exactly these root members:

`format`, `version`, `ppq`, `song`, `timeline`, `harmony`, `tracks`, `soundSlots`, `lyrics`, `resources`.

The first three are `OSTF`, `5.4.0`,960. `soundSlots` and `resources` are empty arrays. The other values are fully specified in sections6–7. There is no implicit `document` UUID/revision, host extension, provenance, analysis, Audio Model, notation, performance plan, generation companion or plugin state. An application may later author those into an explicit richer revision; that later revision need not remain exactly collapsible to Lite.

The result is a musical document, not a rendered song. Audio generation remains a separately requested engine operation under Generative Music1.1. A new song can begin in Lite, expand into Core and subsequently request editable singing or instrumental audio without treating Lite as the owner of those richer results.

## 9. Strict collapse and canonical Lite output

Strict collapse is defined only for the exact logical subset produced by expansion. It must account for the complete source artifact, including active companions, existing stable identities and dependencies. A file containing unsupported data cannot qualify merely because a subset of its visible notes looks simple.

A successful strict collapse yields a Lite input whose expansion reproduces the complete Core JSON logical value, including emitted/omitted fields, IDs and array order. JSON member order and numeric lexeme differences are not musical-value differences. An identical ZIP serialization or original Lite byte string is not promised. A package wrapper may be reduced only when it has no other meaningful documents/resources or nondefault metadata that would be lost; otherwise preserve the project and report the loss.

The canonical Lite output of that exact subset is formed as follows:

1. Write exact format/version and title. Omit tempo when120; otherwise write it. Omit meter when4/4; otherwise write canonical `n/d`. Preserve the matching key label if song.key is present.
2. Keep Section order/names/bar counts. For each Section, form its per-bar string/null sequence from the exact whole-bar chord events. Omit chords when all bars have no event. Otherwise write the shortest repeating sequence whose repetitions reproduce all bars exactly. The shortest length is unique; don't merge adjacent event identities.
3. If a track exists, always write melodyName, including an empty name. Write each nonempty Section's notes in original order; omit empty notes arrays.
4. For a tick quantity q, write the number q/960 when it is a multiple of0.25. Otherwise write the reduced integer pair `[q/g,960/g]`, with g the greatest common divisor of q and960. Copy velocity only when present.
5. Write lyrics and optional lyricLanguage only when the exactly matching one-document/one-phrase structure exists. Preserve the complete string.
6. Require the strict identity/field/timing conditions of the expansion image. Any mismatch is a reported refusal, not a silent cleanup.

This inverse is a mathematical specification. Implementations need not run an expanding converter as a validation technique. This release's example counterpart is authored data; no conversion implementation was executed during preparation.

## 10. Lossy projections and conversion reports

An explicitly authorized `allow-loss` export may produce a separate Lite projection while retaining the original full project. It must name actual source/output bytes and record every omitted or changed information class. The standard does not prescribe a universal way to summarize arbitrary multitrack/audio/notation projects into one melody and whole-bar labels. A lossy writer must disclose its selection/transformation policy; no implicit "first track wins", quantization or section merging is supplied by this profile.

`allow-loss` does not force a writer to invent representable musical content. A writer may refuse an unsupported projection. If a requested transformation would change pitches, timing, harmony or identities, those changes must be explicitly authorized and disclosed; an omitted feature must not be presented as lossless merely because its original bytes are retained elsewhere.

The schema's named `$defs/ConversionReport` describes a standalone `OSTF-Lite-Conversion-Report`1.0.0. It is not a Lite document and must not be passed to the Lite root validator. Reports include exact source artifact URI/hash/length/media type, direction, policy, basis, status, losses, optional output artifact, identity mappings and explanatory details.

| Field/value | Rule |
|---|---|
| `direction` | `expand` or `collapse`; a malformed Lite input is not a valid successful expansion. |
| `policy` | `strict` permits no information loss; `allow-loss` requires explicit projection policy and a complete loss inventory. |
| `basis:"authored-fixture"` | Illustrative expected report; status may be proposed or rejected, never completed. |
| `basis:"implementation-report"` | Report actual converter behavior; do not label a planned conversion completed. |
| `status:"proposed"` | Exact output bytes exist as a proposed artifact; adoption is not implied. |
| `status:"completed"` | Conversion actually produced the identified output. This is not acoustic/interop certification. |
| `status:"rejected"` | No output artifact is claimed; at least one reason/loss is supplied. |
| `losses[]` | Each item identifies an actual source document and RFC6901 pointer, loss class, severity and explanation. A whole collection pointer can cover that complete collection. |
| `identityMappings[]` | Known source/result IDs for retained corresponding entities. Empty means no identity map is claimed, not that identity is unimportant. |

The loss vocabulary distinguishes unsupported fields/companions, identity changes, timebase changes, unrepresentable timing, tempo/meter changes, Section or chord structure, multiple tracks, Note properties, lyric structure, notation, audio/production, MIDI expression and unknown required semantics. These categories must not be collapsed into an undifferentiated "compatible" flag.

For a strict rejected source, list all known losses relevant to the attempted export, not just the first convenient one. The source artifact must remain available. Do not overwrite the authoritative OSTF/OSTFP with Lite on failure. Source paths are document locations, not permission to fetch or execute arbitrary URLs.

## 11. Compatibility and minimum implementation

Lite1.0 targets Core5.4.0. It does not relabel a5.3 or4.x document. Export to an older Core is a separate conversion under the existing migration rules, with truthful representation/loss reporting. A Lite-capable application may support other target versions through explicitly different converter modes; it cannot call those outputs the normative expansion of this version.

Implementation claims should distinguish parsing/preservation, deterministic expansion, strict collapse and a documented lossy projection. None implies rendering or audio generation. A text assistant may emit valid Lite without implementing all of OSTF, but a host must still apply the normative temporal/identity rules before calling its output an expanded Core document.

Lite defaults make a new input small; they do not authorize injecting guessed defaults into existing Core Notes or another program's project. Generic JSON minification, archive compression and content-addressed transfer are different operations and do not change this music subset. See [IMPLEMENTATION_PROFILES.md](IMPLEMENTATION_PROFILES.md) and [EFFICIENT_EXCHANGE.md](EFFICIENT_EXCHANGE.md).

## 12. Authored examples

| File | Contents |
|---|---|
| [01-song.ostfl.json](../examples/01-song.ostfl.json) | Two eight-bar sections, chord patterns, a single melody including exact triplet timing, and Japanese untimed lyric text. |
| [02-expanded-song.ostf](../examples/02-expanded-song.ostf) | Independently authored full Core5.4 counterpart with fixed PPQ960,16 separate chord events, two Clips and five Notes. The Note with omitted Lite velocity also omits it in Core. |
| [03-musical-expression.ostfp](../examples/03-musical-expression.ostfp) | A richer project with an existing Core phrasing Direction and a native Musical Expression companion. |
| [06-lite-loss-report.json](../examples/06-lite-loss-report.json) | Authored expected strict-collapse rejection for the richer project: Core Direction, native Expression information and package identity/manifest information would be lost. No Lite output is claimed. |

The example files contain real JSON/ZIP bytes and exact associated digests where recorded. They are written illustrations, not outputs from an executed converter or evidence that a test suite passed. No schema validator, converter, generation engine or audio renderer was run for these examples.
