# OSTF Portable DSP Profile 1.0.0

**Normative · OSTF 5.4.0 · 2026-11-26**

This profile defines a bounded, public signal-processing graph with fifteen specified primitives, exact routing, explicit control mappings, initial conditions and a declared numerical model. It supplies a portable description of those algorithms. It does not define the internals of a commercial plugin or make every processor with similarly named knobs equivalent.

The structural source is [ostf-portable-dsp-1.0.schema.json](../schema/ostf-portable-dsp-1.0.schema.json). [Reproducibility](REPRODUCIBILITY.md) records reproduction conditions and observed results. [Implementation profiles](IMPLEMENTATION_PROFILES.md) distinguish preserving a graph from rendering its actual primitives. Existing production, audio, Take/Comp and permission rules remain in the [integrated manual](COMPLETE_MANUAL.md).

## 1. Root, package and ownership

The closed root contains `profile:"OSTF-Portable-DSP"`, `profileVersion:"1.0.0"`, `id`, `score`, `resources` and `graphs`. `productionSha256`, `renderAlternatives` and namespaced `extensions` are optional structurally. The `score` reference binds the exact Score 5.4.0 document. `productionSha256` is mandatory semantically whenever a graph, asset, device, input port or alternative resolves into Production.

An OSTFP Manifest 1.4 descriptor uses role `dsp`, family `OSTF-Portable-DSP` and version `1.0.0`. At most one native DSP companion is active. A recognized active graph and its dependencies participate in the musical-state closure used by generation and efficient exchange. Merely storing a graph does not select it or process audio.

| Owner | Authoritative information |
|---|---|
| Score | Notes, musical timing, MIDI, lyrics, notation and inherited performance intent |
| Production | Audio assets/regions, channel/device order, selected renderer, normalized automation, routing and selected Takes/Comps |
| DSP companion | Public graph algorithms, typed connections, graph-local parameters, initial conditions and nonaudio resource descriptors |
| Reproducibility | Exact inputs/environment and observed, unobserved or failed reproduction claims |

DSP `resources[]` are immutable nonaudio byte descriptors: `id`, `kind`, `uri`, `sha256`, `byteLength`, `mediaType`, optional `description`. Kinds are `coefficients`, `state`, `evidence` and `other`. Manifest bindings use `dspResource`. An opaque state/evidence resource can be preserved without interpretation. This version does not import an arbitrary checkpoint, load code or execute a module by reading it.

Samples and impulse responses resolve to **Production assets of purpose `audioSource`**, including exact sampling metadata and bytes. They are not duplicated as a new DSP audio registry. Hashes, IDs and URIs identify data; they do not authorize plugin loading, network access or execution.

The graph consumes decoded floating-point samples. For a supported signed integer PCM encoding of `b` bits, its input amplitude convention is `integerValue / 2^(b-1)`; for supported unsigned 8-bit PCM it is `(integerValue-128)/128`. Supported floating-point PCM retains its finite numerical value before conversion to the graph arithmetic. The decoder must not add loudness normalization, a pan law or automatic gain. A compressed/other encoding requires an identified supported decoder and declared decode conditions; an unavailable decoder is a missing dependency. An encoded-file hash alone does not establish identical decoding in every environment. Exact reproduction can retain the realized decoded input or identify the actual decoder and its output in Reproducibility.

## 2. Production device integration and selection

Production 0.7 adds `portableDspGraphId` and `rendererSelection` to a device. A device has at least a native `plugin` or a portable graph. A portable-only device explicitly selects `portable`. When a portable alternative exists, `rendererSelection` is explicit: `native` requires the plugin descriptor; `portable` requires the graph. The graph's `role` agrees with the device's role.

Only the selected representation supplies that device's processing. Native and portable representations MUST NOT both run as parallel audible replacements merely because both are stored. The inherited channel `deviceIds` order, channel routing, sends, sidechains, mute/solo and Take/Comp selection remain authoritative.

For a selected portable effect or utility:

- Its graph output channels match the channel/device slot's native channel count.
- A `main` input has that same channel count. The graph may explicitly convert channels internally with a matrix, but its external slot width remains fixed.
- An effect has exactly one `main` input. A utility may have zero or one. A utility with no main input can intentionally generate a signal; that is visible graph behavior.
- A Production sidechain `targetPortId` resolves to exactly one graph input whose binding is `sidechain`. Matching display labels is insufficient. Its channel width must match, or an explicit upstream conversion must be authored.
- `enabled:false` removes the device from processing. Re-enabling resets the graph and begins a new invocation at that sample. Seeking/reconstruction follows §6.
- `enabled:true,bypass:true` retains state advancement but passes the unchanged main audio for an effect/utility; a no-main utility supplies silence while bypassed. An instrument supplies silence while bypassed while its active voices still advance. Thus bypass does not create a hidden reset. The actual enabled/bypass streams are reproduction inputs.

The unavailable-device policies remain the inherited policies. A host may offer native, portable and retained-audio alternatives, but selecting an alternative is an explicit production-state operation under existing host authorization. A selection change reconciles parameter lanes and dependencies; it is not an automatic claim that the alternatives sound the same.

At re-enabling, normalized automation is evaluated at the current musical position; the node reset does not rewind that automation. A disabled instrument does not implicitly recreate notes that began while it was disabled. Any reconstructed held-note onset or continuation must be supplied as an explicit newly realized note/control input, with its reset/replay boundary recorded.

Instrument graphs use the separate per-note realization in §12. A bare imported MIDI stream, sound-slot label or symbolic expression is not an implicit complete instrument input. Unsupported musical realization must be disclosed or materialized by a supported adapter.

## 3. Graph structure and typed ports

Every graph contains `id`, `name`, `role`, `sampleRateHz`, `channels`, `arithmetic`, `initialization`, `compensationFrames`, `tailFrames`, `inputs`, `nodes`, `connections` and `parameters`. `voicePolicy` is required only for `instrument`. `description` and namespaced `extensions` are optional.

`sampleRateHz` is a fixed positive integer. Native output width `channels` is one or two. This version has no implicit variable sample rate, surround conversion, oversampling, asynchronous node or block-rate control. A processor unable to execute the authored rate or width must report the limitation.

Input bindings `main` and `sidechain` carry audio. `noteGate`, `noteFrequencyHz` and `noteVelocity` carry scalar control and have `channels:1`. Note-control bindings are permitted only in instrument graphs, occur at most once per binding, and are required when present. Main occurs at most once. Sidechain IDs are distinct. A missing optional sidechain yields zero; a missing required sidechain is an unsatisfied input requirement. An effect's main is required.

Input IDs, node IDs and parameter IDs are each unique within their own graph namespace. Graph IDs and resource IDs are each unique within the root. These local IDs do not extend Common `EntityRef` domains.

A source endpoint identifies `{kind:"input"|"node",id}`. Every node has a single output. A target identifies `{kind:"node",id,port}` or `{kind:"output"}`. The latter is the graph's one main audio output. Every required node input and the graph output have exactly one connection; an optional input has at most one. Fan-out is permitted. Fan-in requires a mix node. No duplicate target, guessed port, silent channel conversion or implicit audio/control conversion is allowed.

| Node kind | Required input ports | Optional input ports and defaults | Output |
|---|---|---|---|
| `constant` | — | — | Scalar control |
| `gain` | `in`: audio of node width | `factor`: scalar control, default 1 | Audio of node width |
| `mix` | `in0` … `inN-1`: audio of node width | — | Audio of node width |
| `matrix` | `in`: audio of `inputChannels` | — | Audio of `channels` |
| `biquad` | `in`: audio of node width | — | Audio of node width |
| `delay` | `in`: audio of node width | — | Audio of node width |
| `compressor` | `in`: audio of node width | `detector`: audio of node width, default `in` | Audio of node width |
| `limiter` | `in`: audio of node width | — | Audio of node width |
| `fir` | `in`: audio of node width | — | Audio of node width |
| `saturator` | `in`: audio of node width | — | Audio of node width |
| `oscillator` | — | `frequency`: scalar Hz, default `frequencyHz` | Mono audio or scalar control, selected by `signalKind` |
| `samplePlayer` | `gate`: scalar control | `rate`: scalar ratio, default `rate` | Audio of node width |
| `envelope` | `gate`: scalar control | — | Scalar control |
| `multiply` | `a`, `b`: audio of node width | — | Audio of node width |
| `controlMultiply` | `a`, `b`: scalar control | — | Scalar control |

Connections match both signal kind and width. A `control` oscillator can drive a factor or frequency port; an `audio` oscillator cannot do so by an implicit cast. A factor applied to stereo audio is explicitly broadcast by the gain algorithm. All nodes in a selected graph are evaluated; unselected graphs are retained without execution.

## 4. Sample clock, ordering and causal feedback

One graph frame is one instant containing all channels. Integer `n=0` is the first frame of an invocation. All ports and nodes advance once per frame. A caller supplies the exact sample-rate input streams and a finite requested frame count. No node derives time from wall clocks, thread timing or a network clock.

For each frame:

1. Read each `delay` node's old ring-buffer output for the frame.
2. Evaluate the remaining instantaneous graph in a topological order after removing edges into `delay` nodes from the instantaneous dependency relation. If several nodes are eligible, use ascending node-ID Unicode code-point order.
3. Obtain the graph output and all delay input values.
4. Commit each delay input to its ring buffer and advance its index once.

The reduced dependency graph MUST be acyclic. **Only explicit `delay` nodes break cycles.** Compressor history, a limiter's lookahead, a FIR leading zero or a coefficient that happens to cancel a path does not break the structural dependency relation. Zero-delay algebraic feedback is unsupported. Multiple delays in a cycle all read old state before any writes.

Mix and matrix accumulation orders are specified below; storage-array order does not otherwise grant an alternative evaluation order. Implementations may optimize only while preserving the defined semantics, relevant numerical contract and errors. Block size is not a semantic smoothing period. Changing processing block size must not move events or reset state.

All frame ranges are half-open. Integer positions, sums of positions and lengths, counters and buffer bounds stay within the safe integer range shown by the schema. A resource range must fit its actual decoded frame/element count. A frame is not a single interleaved channel sample or a Score Tick.

## 5. Arithmetic and numerical claims

`arithmetic:"float64-ordered"` defines this profile's public arithmetic convention:

- Convert JSON scalar parameters and decoded inputs to IEEE-style binary64 using round-to-nearest, ties-to-even. Integer indices remain exact integers.
- Round each specified elementary addition, subtraction, multiplication and division to binary64; do not substitute a fused multiply-add or keep an extended accumulator where the specified operation order would change.
- Normalize a zero to positive zero. Flush any subnormal intermediate/result with magnitude below `2^-1022` to positive zero at each primitive scalar-operation boundary. This explicit convention must be emulated if the native arithmetic differs.
- Reject nonfinite parameters, inputs or intermediate/output values. Do not silently clip an overflow, map NaN to silence, or report a complete successful render after numerical failure. Preserve any partial output as partial with its diagnostic.
- `sin`, `tanh`, `exp` and `log` denote their real mathematical functions. Their binary64 approximations must have absolute error no greater than `2^-48` for bounded `sin`/`tanh`, and no greater than `2^-48 * max(1,abs(exactResult))` for `exp`/`log` in the finite domains used here. The exact math-library implementation is an environment condition for byte-reproduction claims.
- Use binary64 `pi = 3.141592653589793`. `10^z` means `exp(z * log(10))` with the specified rounding boundaries. Transcendental tolerance is not a guarantee of identical output bits.

These are processing semantics, not a claim that the examples were rendered. Order, rate, control inputs, decoders and initial conditions are also reproduction conditions. A numerical comparison must name its actual error metric and tolerance through Reproducibility. Equal plugin parameter names or seed strings do not establish equivalence.

The graph's output is floating-point signal data and may legitimately exceed unit amplitude. Quantization, dithering, clipping and sample-format/container encoding are outside the graph and must be declared in a reproduction/export recipe. A WAV hash measures those exact file bytes, not automatically the identity of decoded PCM from differently encoded files.

## 6. Reset, seek, boundaries and compensation

`initialization:"node-defined-reset"` applies the initial conditions in §§8–11. Delay/FIR/biquad/compressor history begins at zero, limiter gain at one, oscillator phase at `initialPhase`, and sample players/envelopes inactive. Reset all per-instance state together; processing order must not leak state from a previous invocation.

An effect/utility normally has one invocation beginning at its declared processing origin. An instrument voice has one invocation beginning with that realized note. A caller seeking to a later point either replays the required input/control history from reset or uses an explicitly supported, separately identified engine checkpoint. This version defines **reset and replay as the portable baseline**. Opaque state bytes do not automatically qualify as an interchangeable portable checkpoint.

`compensationFrames` is the author's explicit integer alignment offset for the slot. Raw graph output sample `n` is associated with caller presentation frame `n-compensationFrames`. It is not an inferred latency measurement and does not rewrite internal edges. A caller processes the additional necessary input frames, retains the declared pre-roll origin, and crops/places output according to that offset. If required input beyond a retained boundary is unavailable, it cannot silently invent context and claim exact reproduction.

For example, a limiter with 16-frame lookahead can be compensated by 16 frames; a deliberately authored echo delay can remain an audible musical delay. Parallel paths are only aligned by explicit graph nodes and connections. A host MUST NOT add an unrecorded internal path compensation merely because a path contains a delay or limiter.

`tailFrames` is a finite requested post-input tail for an effect/utility invocation. After the caller's input interval, main/sidechain audio is zero. Normalized automation holds its last value, and no new note begins. Process exactly the tail length when a tail is requested, then stop; feedback/IIR/synthesis is not assumed to decay to absolute silence. An instrument voice instead uses `voicePolicy.releaseFrames` after its gate-off (§12); graph `tailFrames` MUST be zero for instrument graphs. A project selecting a tail must also authorize and place its resulting musical scope under the existing region/Take rules.

Enabled transitions, invocation origin, requested output interval, compensation and cropping are part of a reproducible invocation. Merely knowing a graph ID and sample rate is insufficient.

## 7. Normalized parameters and automation

Each `parameters[]` entry publishes `id`, `nodeId`, `field`, `minimum`, `maximum`, `scale` and `quantization`. It maps the existing Production device parameter target `{kind:"device",deviceId,parameterId}` into exactly one eligible node field. `parameterId` equals the published ID. No two public parameters own the same node field. A mapped field cannot simultaneously be overridden by a connected input port.

`minimum < maximum`. For normalized `u` in `[0,1]`:

- Linear: `v = minimum + (maximum-minimum)*u`.
- Logarithmic: both bounds are positive; `v = exp(log(minimum) + (log(maximum)-log(minimum))*u)`.
- `nearest-integer` then applies `floor(v+0.5)` and is required for the duration fields listed below. All other eligible fields use `continuous`.

The authored node field is the static baseline before the first corresponding automation point. No automatic default normalized value is invented or written into Score/Production. Existing source-global Tick interpolation remains authoritative. A musical renderer must explicitly realize that automation onto this graph's sample clock; the exact resulting stream can be retained for reproduction. A generic DSP executor cannot infer a tempo, Performance Plan, Visit or an external parameter stream from a graph alone.

| Node | Eligible fields | Units and restrictions |
|---|---|---|
| constant | `value` | Finite scalar control |
| gain | `gain` | Linear gain, `[-64,64]`; multiplication by a separate factor input remains explicit |
| compressor | `thresholdDb`, `ratio`, `kneeDb`, `attackFrames`, `releaseFrames`, `makeupDb` | Schema ranges; duration fields nearest-integer |
| limiter | `ceilingDb`, `releaseFrames` | Schema ranges; release nearest-integer; lookahead is immutable |
| saturator | `drive`, `ceiling`, `mix` | Schema ranges; ceiling strictly positive |
| oscillator | `frequencyHz`, `amplitude`, `offset` | Frequency within `[0,Fs/2]`; frequency cannot be mapped when its frequency input is connected |
| samplePlayer | `rate` | Ratio `[0,256]`; cannot be mapped when rate input is connected |
| envelope | `attackFrames`, `decayFrames`, `sustain`, `releaseFrames` | Schema ranges; duration fields nearest-integer and captured at segment entry |

All other fields are immutable for an invocation. The complete mapped range, not just its current value, must fit the field's valid domain and the graph sample rate. Invalid normalization, a nonfinite value, an unknown field or an unsupported target is an error, not an implicit clamp. Production device enabled/bypass automation retains its separate boolean targets.

Switching a device from a native plugin to a graph does not establish that a similarly named native parameter maps to the graph's parameter. The host must reconcile lanes as an explicit state edit or report that they are unavailable. A portable parameter declaration alone does not mutate native state.

## 8. Stateless arithmetic, matrix and saturation primitives

Let `x_c[n]` be an audio channel, and `s[n]` a scalar control.

### 8.1 Constant, gain and multiplication

`constant` emits its current finite `value` as control. `gain` computes `t = x_c[n] * gain`, then `y_c[n] = t * factor[n]`; the omitted factor is one. A negative gain/factor inverts polarity. `multiply` computes `a_c[n]*b_c[n]`. `controlMultiply` computes scalar `a[n]*b[n]`. There is no hidden smoothing or saturation.

### 8.2 Mix and matrix

For mix, `gains.length = inputCount`. For each output channel start an accumulator at zero, visit input indices `i=0..N-1`, compute `term = in_i,c[n]*gains[i]`, and add the term to the accumulator. All declared input ports are required, including a gain-zero input.

For matrix, `coefficients` has `channels` rows and `inputChannels` columns. Output row `r` starts at zero and accumulates `coefficients[r][c]*in_c[n]` in ascending column order. Mono-to-stereo duplication, stereo sum and polarity changes are explicit coefficients, with no pan law, loudness preservation or normalization inferred.

### 8.3 Saturator

For each channel compute `z=drive*x` and a wet value:

- `hard-clip`: `wet = min(ceiling,max(-ceiling,z))`.
- `tanh`: `wet = ceiling*tanh(z/ceiling)`.

Then compute `dryPart=(1-mix)*x`, `wetPart=mix*wet`, and `y=dryPart+wetPart`. The algorithm does not insert oversampling, antialiasing, DC blocking or makeup gain. Different oversampled or analog-modelled saturators are different algorithms and must not be silently substituted.

## 9. Biquad, causal delay and FIR/IR

### 9.1 Biquad

The normalized denominator has `a0=1`; five authored coefficients are authoritative. Frequency/Q/EQ brand labels are not sufficient substitutes. With zero prehistory, per channel:

```text
t = b0*x[n]
t = t + b1*x[n-1]
t = t + b2*x[n-2]
t = t - a1*y[n-1]
y[n] = t - a2*y[n-2]
```

Only after output is obtained are input/output histories shifted. Coefficients are immutable for the invocation. They satisfy `abs(a2)<1`, `1+a1+a2>0` and `1-a1+a2>0`, making the real second-order denominator strictly stable; finite-input overflow is still an error. General EQ construction can author coefficients using an identified design method, but that method is not inferred at render time.

The [W3C Audio EQ Cookbook](https://www.w3.org/TR/audio-eq-cookbook/) is background for coefficient design. This profile's portable object is the authored normalized coefficient set and recurrence; it does not incorporate or relicense that document's full coefficient catalogue.

### 9.2 Causal delay

For integer `D=delayFrames>=1`, `y_c[n]=x_c[n-D]`, with all negative-frame input zero. The read-before-evaluate/write-after-evaluate rule in §4 makes feedback causal. Delay length is immutable for an invocation. Fractional or modulated-delay interpolation is not implied by this primitive.

A feedback echo is an explicit mix, gain and delay cycle. Its feedback gain and finite tail are authored. The format does not promise that every authored feedback network is perceptually useful or globally stable. Implementations enforce their stated resource and numerical limits and report failure instead of silently altering the network.

### 9.3 FIR and impulse responses

For kernel `h_c[k]`, `k=0..K-1`, output starts at zero and accumulates `h_c[k]*x_c[n-k]` in ascending lag order, with negative input frames zero. Kernels are immutable and finite. No normalization, centered alignment or implicit latency compensation occurs.

The three kernel encodings are:

| Kind | Exact interpretation |
|---|---|
| `inline` | `coefficients[k]`, one kernel shared by all node channels |
| `resource` | Exactly `coefficientCount` finite little-endian binary64 values, no header, no padding, in ascending lag order; resource kind `coefficients`; exact byte length `8*coefficientCount` |
| `audioAsset` | The declared Production audioSource range decoded without loudness normalization, at exactly the graph sample rate |

`audioAsset.channelMapping:"mono-shared"` requires a mono source and applies its one IR to every node channel. `parallel` requires source channels equal to node channels and uses each corresponding IR separately. This version does not imply cross-channel convolution or true-stereo matrix IR routing; that can be authored with separate explicit graph branches/matrices where representable.

This supports a concrete convolution-reverb representation. A generic room-size/decay knob set is not a substitute for an exact IR or a separately specified algorithm. FFT implementations can realize the same mathematical convolution, but a different accumulation order is not a byte-identity claim under `float64-ordered`; declare the actual algorithm in the reproduction conditions and supported numerical comparison.

## 10. Compressor and sample-peak limiter

### 10.1 Compressor

The detector is the optional `detector` port, otherwise `in`. For each frame take `p=max_c(abs(detector_c))`. The linked envelope begins at `e[-1]=0`. Select `T=attackFrames` if `p>e[n-1]`, otherwise `releaseFrames`. Let `a=0` for `T=0`, otherwise `a=exp(-1/T)`. Compute:

```text
t1 = a * e[n-1]
t2 = (1-a) * p
e[n] = t1 + t2
L = 20 * log(max(e[n], 1e-20)) / log(10)
d = L - thresholdDb
```

This defines amplitude smoothing and a -400 dB detector floor. It is not an RMS detector, a peak-hold circuit or a logarithmic-envelope compressor.

Let `s=1/ratio-1`, `K=kneeDb`. Gain reduction `G` in dB is:

- `K=0`: `G=s*max(d,0)`.
- `K>0` and `d<=-K/2`: `G=0`.
- `K>0` and `d>=K/2`: `G=s*d`.
- Otherwise: `q=d+K/2`; `G=(s*q*q)/(2*K)`, evaluating products left-to-right.

Compute `g=10^((G+makeupDb)/20)` and `y_c=in_c*g`. All channels share `g`. Attack/release changes apply to the current frame's envelope update. The algorithm contains no lookahead, oversampling, automatic release, parallel blend or implicit makeup.

### 10.2 Limiter

Let `L=lookaheadFrames`, `C=10^(ceilingDb/20)`. Input frames before zero are zero. At processing frame `n`, the audio to emit is `x[n-L]`; compute linked peak `p` over **all channels and all input frames `n-L..n` inclusive**. Set target gain `t=1` when `p=0`, otherwise `min(1,C/p)`. Initial `g[-1]=1`.

If `t<g[n-1]`, set `g[n]=t`. Otherwise, with `a=0` for zero release and `a=exp(-1/releaseFrames)` otherwise, compute `r=1+(g[n-1]-1)*a`, then `g[n]=min(t,r)`. Output is `x_c[n-L]*g[n]`.

The explicitly delayed sample is always included in the detector window, and gain never exceeds the target for that window. This specifies sample-peak limiting. It makes no intersample/true-peak, perceptual loudness or commercial-limiter-equivalence claim. Output alignment uses declared graph compensation; the limiter does not move the Score or an audio region itself.

## 11. Oscillator, sample player and linear ADSR

### 11.1 Oscillator and LFO

The oscillator has one channel and explicit `signalKind:"audio"|"control"`. Its phase begins at `p=initialPhase` in `[0,1)`. Use connected frequency input if present, otherwise the current `frequencyHz`. Frequency is finite and within `[0,Fs/2]`; invalid input is an error, not an aliasing clamp.

At the current phase, waveform `w` is:

| Waveform | Value |
|---|---|
| sine | `sin((2*pi)*p)` |
| saw | `2*p-1` |
| triangle | `1-4*abs(p-0.5)` |
| square | `1` for `p<0.5`, otherwise `-1` |

Compute `y=offset+amplitude*w`, then advance `p=p+frequency/Fs` and replace it by `p-floor(p)`. A frequency change preserves phase. Initial phase is immutable during the invocation. The saw, triangle and square are the specified direct waveforms; no bandlimiting, BLEP, random phase or oversampling is inferred. An LFO is the same oscillator with control output and the desired frequency/offset/amplitude.

### 11.2 Sample player

`assetId` identifies an exact Production audioSource with matching sample rate and channel count. The selected source window is `[startFrame,startFrame+frameCount)`. The node begins inactive with previous gate zero. `gate>0` is on. A rising edge activates the node and resets its fractional position to `startFrame`, even if the previous playback had not finished. A constant high gate at invocation frame zero is a rising edge.

`one-shot` ignores falling edges and continues until the end of the selected window. `gate-loop` uses a contained `[loopStartFrame,loopEndFrame)` interval with positive integer length. While gate is high, a position reaching/passing `loopEndFrame` wraps to `loopStartFrame + remainder(position-loopStartFrame,loopLength)`. The start position must not be after `loopEndFrame`. After a falling edge, wrapping stops and the remaining source window plays once to its end. Retrigger still resets immediately.

Before reading an active frame, perform any enabled loop wrapping. If position is outside the selected window, output zero and deactivate. Otherwise let `j=floor(position)`, `f=position-j`. Read sample `a` at `j`; `b` is the next source frame, except it wraps from the loop end to loop start while looping, and is zero beyond the selected window when not looping. For each channel compute `a + (b-a)*f` in that order.

After emitting, advance position by the connected scalar `rate` or the current authored rate. The valid range is `[0,256]`; zero holds the position. Rate is source frames per graph frame, not semitones or Score ticks. There is no hidden pitch-preserving time stretch, antialiasing or automatic resampling. A semitone-to-rate conversion, when desired, is an explicitly realized control input. A sample's provenance or sound-slot identity does not change its read algorithm.

### 11.3 Envelope

`envelope` produces scalar control. Its input is on when `gate>0`. Initial output is zero, previous gate is off and state is idle. Attack reaches one, decay reaches `sustain`, and release reaches zero, with integer frame lengths. Rising gate retriggers attack from the previous output; falling gate starts release from the previous output. A rising edge is not inferred repeatedly while the gate stays positive.

Each segment captures its start level, target level and duration on entry. Attack captures target one; decay captures the then-current sustain; release captures target zero. A parameter change during a segment does not alter its captured duration or target. At sustain state the current sustain parameter is used for that frame, so an authored sustain change can be immediate.

For each frame:

1. Apply a detected gate edge, taking the previous output as the new segment's start.
2. Resolve zero-duration segments immediately to their endpoints, continuing until idle, sustain or a positive-duration segment is reached. Entering decay after attack captures its parameters at that transition.
3. For a positive segment of length `D`, advance its elapsed count from `k` to `k+1`, then output `start + (target-start)*((k+1)/D)`. Thus the first positive-duration frame already advances, and the `D`th frame reaches the endpoint. On reaching the endpoint, enter the next state for the following frame.
4. Sustain outputs its current value; idle outputs zero. Store output and gate state for the next frame.

Attack transitions to decay; decay to sustain; release to idle. For a zero attack and zero decay, the first active frame therefore outputs sustain. For a zero release, the first off frame outputs zero. There is no exponential curve, automatic breath, legato note merging or voice-wide envelope sharing.

## 12. Instrument voices and realized note input

Instrument graphs have no `main` or `sidechain` bindings and require `voicePolicy`:

```json
{
  "allocation": "per-note-oldest-steal",
  "maxVoices": 8,
  "releaseFrames": 4800,
  "steal": "immediate"
}
```

An instrument input is a complete `NoteEventSequence` with `format:"OSTF-DSP-Note-Events"`, `version:"1.0.0"`, matching `sampleRateHz` and events. Each event has unique `id`, nonnegative `startFrame`, positive `durationFrames`, positive `frequencyHz<=Fs/2`, and `velocity` in `[0,1]`; an optional Common `source` reference records provenance. Its start, gate end and lifetime must fit the integer domain. This is a runtime/artifact DTO, not a competing active Score format.

For each event instantiate a fresh graph at `startFrame`. Its note controls are:

- `noteGate = 1` for the half-open duration, then zero during release.
- `noteFrequencyHz` is its authored constant frequency throughout its lifetime.
- `noteVelocity` is its authored scalar throughout its lifetime.

At each global frame, expire voices whose gate plus release interval ended. Then start all events for that frame in ascending event-ID code-point order. If starting a voice would exceed `maxVoices`, immediately remove the active voice with earliest start frame, breaking ties by ascending event ID. A voice in release still counts toward the bound. Stealing has no hidden fade. Sum voice outputs by ascending `(startFrame,eventId)` order, from zero, channel by channel. There is no gain normalization by voice count.

An event's voice runs exactly `durationFrames + releaseFrames` frames unless stolen or the invocation is cropped. It can end with an intentional discontinuity; no additional envelope or tail is inferred. Graph `tailFrames` is zero for instruments. `compensationFrames` applies uniformly to the summed instrument output, and the caller supplies/retains its pre-roll and crop policy.

Per-device normalized automation is realized at the global invocation frame and supplied to every active voice. Node phase, envelope and sample positions are voice-local. A runtime may render voices in parallel only if final accumulation and declared numerical behavior remain equivalent.

Score-to-note realization is a separate, explicit mapping. It must resolve selected Take/Comp/Visit, actual note times, tuning/frequency, velocity, probability, keyswitch/sound-slot handling and any supported expression before claiming a complete realized stream. Unsupported pitch bends, sustain pedal, MPE, release velocity, legato or articulation behavior cannot be silently discarded under a faithful-render claim. A simple adapter may declare a restricted subset or store the actual resulting event/control streams. Fixed-trigger notes are not automatically pitched oscillator notes. Already realized inputs can be passed directly by an authorized caller.

The DTO can be retained as a Reproducibility artifact. Its hash plus graph identity, resources and normalized streams describes concrete DSP input. It does not prove that a human or engine's interpretation of a musical instruction was the only correct interpretation.

## 13. Retained audio and fallback records

`renderAlternatives[]` contains `id`, `deviceId`, `graphId`, `audioAssetId`, `regionIds`, `coverage`, `relationship`, `basis` and `description`. Coverage uses a source channel and a half-open source-global Tick range. The asset and all named regions exist in the pinned Production and refer to that audioSource; the regions describe the authored alternative placement for the declared coverage. Graph and device associations resolve exactly.

`relationship` is `unassessed` or `approximation`. `basis` is an author declaration or an `authored-fixture`. Neither value claims a measurement. Measured numerical/byte/perceptual observations belong to Reproducibility, whose subject can point to this DSP document and graph. The DSP document need not hash that report back, avoiding a digest cycle.

The record is informational. It does not activate, mute, move, adopt or replay anything. A retained audio fallback becomes audible through existing Production region/channel/Take/Comp selection. Its covered source and processing chain must not also play as the same replacement unless that layering is explicitly authored. A rendered alternative is not automatically sent through the original effect chain a second time.

If the native plugin is missing, a host can retain native state, select a supported portable graph, or select a valid retained render according to its existing policy. It must describe the actual choice and limitations. A retained render can preserve its own bytes even when editable native state or a portable approximation is unavailable. Equal sound, generic editability and arbitrary re-synthesis are separate claims.

## 14. Unsupported data, limits and capability declarations

Portable DSP 1.0 implements the fifteen named primitives and their stated variants. It has no implicit proprietary EQ curve, convolution partition schedule, neural processor, pitch shifter, phase vocoder, fractional/modulated delay, multirate graph, audio-rate node-code module or general executable bytecode. Existing Audio Model pitch/time edits remain separate higher-level operations whose supported rendering algorithms must be declared.

An implementation may support a subset. It states exact primitive/variant support, sample rates, widths, coefficient/buffer/voice limits, precision behavior, input realization and actions. Reading/preserving every field is not the same capability as rendering all graphs. A resource limit is a reported limitation, not permission to truncate a kernel, shorten a delay, drop voices beyond a different hidden policy, substitute a different saturator, or skip an unsupported required node.

Generative Music 1.1 can request or condition on `portable-dsp` and `expression` data. Returning a concrete graph can satisfy an appropriate symbolic output requirement; it does not establish that the graph has been rendered or that a required audio output exists. A hybrid requirement still needs its actual audio, symbolic result and declared alignment. A graph/project-to-render association can cover only that declared granularity; it is not evidence of note- or phoneme-level acoustic alignment. Graph generation, musical input realization and DSP rendering are separately supported and separately reported actions.

Suggested semantic diagnostics include missing-production-binding, missing-input, unknown-node/port, incompatible-signal-kind, channel-mismatch, instantaneous-cycle, parameter-conflict, out-of-domain-control, unavailable-resource, sampling-mismatch, invalid-range, resource-limit, numerical-failure, unsupported-note-realization and unavailable-checkpoint. These describe processing conditions; they do not alter existing protocol authorization.

Unknown optional extensions can be retained under inherited rules. An extension that changes processing semantics needs an explicit supported requirement/version. A processor must not ignore it while claiming the altered algorithm was faithfully rendered. Embedded resources remain data and do not grant automatic execution.

## 15. Authored examples and publication scope

[04-portable-dsp.ostfp](../examples/04-portable-dsp.ostfp) contains a genuine synthetic source WAV, two authored binary64 FIR coefficients, a selected portable effect plan with causal feedback, and an unselected instrument graph illustrating the remaining primitives. All fifteen node kinds appear across the two graphs. There is **no processed output render**. Its `example.json` includes a complete illustrative `NoteEventSequence` and states that nothing was executed.

[05-dsp-fallback.ostfp](../examples/05-dsp-fallback.ostfp) stores a native plugin descriptor, an unselected portable graph and an independently authored retained-audio fixture. Production mutes the source channel and selects the retained channel without the source effect chain. The retained WAV is not claimed to have been produced by the native plugin or the graph; its relationship is unassessed. This demonstrates selection and provenance boundaries without fabricating an acoustic result.

The publisher requested release without verification. No DSP, plugin, renderer, AI model, schema validator or test suite was run to produce this specification. Source fixtures, schema serialization and exact byte/package metadata are authoring deliverables. They are not a passed conformance or sound-quality report.
