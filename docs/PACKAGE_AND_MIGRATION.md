# OSTF 5.4 packaging and migration

**Normative · Manifest 1.4.0 · 2026-11-26**

## 1. File forms and exact family combinations

The active full Score remains `.ostf`, and the native project package remains `.ostfp`. OSTF Lite is a separately identified simplified JSON source, never a second interpretation of an active `.ostf`. It can be stored as a source attachment or expanded explicitly into current Core.

An OSTFP is a ZIP whose first member MUST be `mimetype`, stored without compression, with exactly the ASCII bytes `application/vnd.ostf-project+zip` and no newline. The second member MUST be `manifest.json`. Every other payload member is declared exactly once as the active Score, a document or an asset. Inherited path, uniqueness, archive-limit and digest rules remain mandatory. The media-type string is the existing project convention, not a claim of IANA registration.

| Score | Production | Distributed | Native generation |
|---|---|---|---|
| 4.3.0 | 0.2.0 | OSTF-Distributed-Session-0.2 / 0.2 | Not native |
| 5.0.0 | 0.3.0 | OSTF-Distributed-Session-0.3 / 0.3 | Not native |
| 5.1.0 | 0.4.0 | OSTF-Distributed-Session-0.4 / 0.4 | Not native |
| 5.2.0 | 0.5.0 | OSTF-Distributed-Session-0.5 / 0.5 | Not native |
| 5.3.0 | 0.6.0 | OSTF-Distributed-Session-0.6 / 0.6 | Generative Music 1.0.0 |
| 5.4.0 | 0.7.0 | OSTF-Distributed-Session-0.7 / 0.7 | Generative Music 1.1.0 |

Companions remain optional. The table does not require every companion to exist. Manifest 1.4 preserves these exact family combinations. New native Expression, DSP and Reproducibility companions are allowed only with Score 5.4. A current minimal project requires none of them.

Generation Exchange 1.0 and 1.1 can be retained as identified supplemental history. Only the matching current contract is executable as a current 5.4 generation request. Keeping older wire bytes does not silently migrate their hashes, versions or source identities.

## 2. Native companion descriptors

| Role | Family | Version | Meaning |
|---|---|---|---|
| `expression` | `OSTF-Musical-Expression` | 1.0.0 | Scoped expressive intent and explicit interpretation data |
| `dsp` | `OSTF-Portable-DSP` | 1.0.0 | Public processing graphs and declared result alternatives |
| `reproducibility` | `OSTF-Reproducibility` | 1.0.0 | Artifact conditions, provenance, claims and observations |
| `generation` | `OSTF-Generative-Music` | 1.1.0 | Current generation requests, candidates and history |

At most one active document of each native role exists in a package. Descriptor family/role/version and actual document discriminators MUST agree. Their `score` references pin the actual active Score bytes. A companion using Production referents pins the actual Production bytes with `productionSha256`.

Conventional filenames are `expression.json`, `dsp.json`, `reproducibility.json` and `generation.json`; descriptor paths are authoritative. The descriptor's `required` flag retains its inherited meaning. A reader cannot claim faithful supported processing by ignoring a required unknown companion. An optional descriptor is not authority to discard its bytes during an otherwise preserving save.

Implementation Profile, Efficient Exchange and Lite have role `supplement` when declared as recognized documents. Their family/version discriminators remain explicit. A Lite source cannot occupy `manifest.score`; only its actual expanded Core document can.

## 3. Resource resolution and reuse

Manifest 1.4 adds `expressionResource`, `dspResource` and `reproducibilityResource` binding kinds. Each resolves a corresponding companion's `resources[].id` to an actual manifest asset, scoped by document path. `generationResource`, `coreResource` and `productionAsset` retain their established meanings.

A binding does not rewrite the locator in the source document. IDs and digest/length/media metadata must agree with the actual assigned bytes. Missing, contradictory or ambiguous bindings are unresolved rather than guessed. New non-audio resource assets ordinarily use manifest purpose `other`; actual audio sources remain in the existing Production/audio owners.

DSP sample/IR sources refer to actual Production `audioSource` assets and decoded sampling metadata. Reproducibility may describe the same bytes for comparison; it does not create a second active playback source. One immutable blob may serve multiple legal bindings, while each semantic resource ID remains distinct.

Content-addressed transfer deduplicates storage/transmission. It does not merge same-sounding clips, equal-valued notes, separate takes or distinct semantic owners. Byte identity and entity identity are different properties. A package writer must retain the correct document-relative resolution even when using shared storage internally.

The inherited package path, manifest integrity, archive and external-asset rules remain applicable. A URI, module, coefficient resource, report or plugin state is not an instruction to execute code or fetch a remote URL.

## 4. Three kinds of project representation

### 4.1 Full project

The normal OSTFP contains active musical state and any retained generation, provenance, evidence, capability or exchange history. A full request/result artifact can include that history when its contract requires it. The manifest names exact stored bytes.

### 4.2 Musical snapshot

A native history-free snapshot contains Score, optional Production, active Expression/DSP and genuine musical dependencies. It omits native generation/reproducibility companions, exchange messages and history-only dependencies. The parent full project retains them. A referenced musical asset is retained even if other report history is removed.

A required unknown dependency cannot be omitted to obtain an apparent closure. If the writer cannot interpret and preserve necessary closure, it must report that limitation. The current native report document itself is not a playback dependency; parameter/state data needed for music must have a musical owner.

### 4.3 Exchange inventory or fragment

Efficient Exchange can represent a complete native member inventory, a bounded resource chunk or a selected JSON fragment. Only the declared complete snapshot with all required bytes available can be applied as complete state. A fragment contains context/selection information and does not impersonate a standalone valid Score or a full OSTFP.

The exact UTF-8 inventory bytes have their own digest. Their JSON view and manifest view do not authorize canonicalization of the source bytes. Reconstructing an equivalent native project does not reproduce a particular original ZIP unless its exact archive bytes are also bound and reconstructed.

## 5. Musical state identity and exact-base checks

For a current generation/adoption or efficient-change transaction, compare the complete active musical state: exact Score/Production bytes, the presence and exact bytes of Expression/DSP, their logical role/family/version identities and all resolved musical resources. Do not compare only the Score hash.

Transport-only changes such as ZIP compression or manifest member ordering do not change music if every active owner and resource resolves identically. Storage locators can change only when their binding semantics remain identical. Unknown extension semantics cannot be waved away as harmless storage changes.

Adding independent generation, reproduction or transfer history does not itself change the musical state. A change to a musical document's bytes does, even if the changed field is an embedded interpretation report. The separate Reproducibility companion is the appropriate location for general observation history that should not alter musical snapshots.

A stale result can be preserved, rejected or rebased through a new explicit request/proposal. It cannot overwrite later work merely because a human-readable project name or entity ID still matches. Native references, protected regions and current authority remain mandatory.

## 6. Portable device selection and concrete audio fallback

Production 0.7 adds `portableDspGraphId` and `rendererSelection` to a device. If a portable graph is present, selection is explicit: `native` requires `plugin`, while `portable` requires the graph. With a plugin alone and no selection field, inherited native behavior applies. A portable-only device does not invent a plugin identifier.

Only the selected renderer processes that slot. Existing enabled/bypass/unavailable behavior and device chain order remain. Native plugin `stateAssetId` still refers to the native alternative; it is not reinterpreted as portable graph state. Portable parameter automation requires explicit graph parameter mappings and does not infer equivalence from native parameter names.

An unavailable native renderer may be replaced by a supported portable alternative through an authorized explicit selection change. This change is not automatically acoustically equivalent. A retained audio alternative may preserve a concrete result through existing regions/Takes/Comps, with the covered processing/input selection suppressed as required. The graph's alternative descriptor alone does not select audio or start playback.

Never double-play a source and its replacement or run both native and portable alternatives as an implicit blend. A user may author an actual parallel mix separately; that is explicit production structure and no longer the meaning of a renderer alternative.

## 7. Upgrading 5.3 to 5.4

1. Retain the original project/archive and its byte identities where history matters.
2. Change the active Score discriminator to 5.4.0 without inventing new musical content.
3. Update existing Production, Distributed and Plugin Context bindings to their corresponding current families; reconcile exact Score byte pins and dependent materialized-result pins.
4. Author Manifest 1.4 with actual family/version descriptors, member hashes, assets and bindings.
5. Add new native companions only when their real data exists. Existing projects do not need empty graphs, invented expressions, fabricated evidence or placeholder generation requests.
6. Migrate active Generative Music to 1.1 only with reconciled 5.4 contexts, current roots and unchanged historical identities preserved appropriately. Old 5.3 snapshots can remain conditioning/history; they are not writable current bases.
7. Generate current proposals against a fresh complete music snapshot, including any active Expression/DSP.

The mechanical version change is not the whole migration when exact byte bindings, resource paths, device renderer selection or generation history depend on earlier bytes. New native data must be explicit; it is not inferred from natural-language comments.

## 8. Backward export to 5.3 and earlier

Export creates a separate projection and retains the 5.4 original. Core's inherited musical fields can be retained with the appropriate discriminator and updated exact bindings. New native companions and binding kinds are not native to old readers. Preserve them as explicit opaque material when supported and report their unavailable native interpretation.

| 5.4 material | Backward treatment |
|---|---|
| Existing Core/MIDI/notation/lyrics/Voice/Audio Model data | Retain when representable, reconcile byte pins and inherited rules |
| Expression intent | Preserve opaque source; any concrete realization must be separately authored and identified |
| Portable DSP with native selection and an actual plugin | Export the native device fields; report loss of the portable alternative |
| Portable-only or portable-selected device | Use an actual authorized representable alternative/render, or reject faithful processing export; do not fabricate a generic plugin |
| Retained rendered audio | Keep real assets with correct explicit region/take/comp selection and covered-source suppression |
| Reproducibility claims/history | Preserve as opaque records; old readers do not natively evaluate the new contract |
| Generation outputs/conditioning targeting Expression/DSP | Preserve current records; do not relabel them as old 1.0 requests with unchanged meanings |
| Lite source | Preserve as an attachment or explicitly expand; it is never a native old Score |
| Efficient Exchange records | Preserve historical bytes; old transport support is not inferred |

Choosing a native plugin instead of a portable graph may change sound and must not be reported as lossless audio reproduction merely because both have a similarly named parameter. Selecting a pre-existing render requires its actual coverage and current applicability; a future render instruction is not already playable audio.

4.x vocal/lyric/Special Tracks conversion remains governed by the retained baseline rules. 5.4 does not retroactively make every audio, notation, production or generation field representable in 4.x. A conversion report distinguishes preserved bytes, interpreted data, realized output and lost capability.

## 9. Lite expansion and collapse

The Lite document's exact expansion rules are in [OSTF_LITE.md](OSTF_LITE.md). Defaults are defined by that algorithm; JSON Schema `default` annotations do not mutate arbitrary inputs. Generated IDs are deterministic within the Lite projection and do not authorize renaming unrelated existing full-project identities.

Collapse to Lite is explicit and scoped. A strict collapse rejects data outside the representable subset. A lossy projection enumerates omissions and retains the source. Unknown extensions, nonrepresentable clocks, native profiles, performance data and package identity must not disappear without a report. A successfully displayed chord list is not evidence of a complete project round trip.

## 10. Source preservation and publication boundary

The exact [5.3 distribution](../inherited/OSTF_5.3.0_GitHub_Release.zip) and all 31 of its schema files are retained unchanged. The complete integrated manual preserves the earlier normative bodies and identifies current amendments. Historical reports keep their original scope and are not 5.4 test results.

The publisher requested release without verification. File/hash inventories and assembled documents are publication metadata. No validator, converter, renderer, AI engine, DSP processor or interoperability suite was run for this release. [RELEASE_REPORT.md](RELEASE_REPORT.md) records the authored delivery scope.
