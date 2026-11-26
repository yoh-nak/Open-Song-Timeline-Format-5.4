# OSTF Efficient Exchange 1.0

**Normative · OSTF 5.4.0 · 2026-11-26**

Schema: [ostf-efficient-exchange-1.0.schema.json](../schema/ostf-efficient-exchange-1.0.schema.json).

## 1. Purpose

Efficient Exchange transfers immutable project metadata, selected JSON subtrees and bounded binary pieces, then optionally proposes an atomic musical-state change. A client need not retransmit a complete audio project for each AI instruction or edit. Exact content hashes allow already-held bytes to be reused; byte recipes can describe changed parts of an otherwise unchanged document or asset.

It is a transport-neutral protocol. The envelope does not require HTTP, WebSocket, a particular storage server or a particular programming language. Authentication, authorization, encryption and connection management belong to the host/transport. Stored message fields are not authenticated identities. A local application may use the same semantics without network access.

This protocol does not replace Generation Exchange. A generation job still uses its request/candidate/state/adoption contracts. Efficient Exchange can move the artifacts needed by that job or support other authorized host edits. It does not extend Plugin Context's existing write allowlists, bypass Distributed Session authority, or cause a generated candidate to be adopted merely because its bytes arrived.

## 2. Envelope and operations

Every message has `protocol:"OSTF-Efficient-Exchange"`, `protocolVersion:"1.0.0"`, unique `messageId`, `operation`, and the operation-specific `payload`. A response normally names its request through `inReplyTo`. Optional `extensions` retain the inherited extension rules. Message IDs correlate individual transmissions; they are not transaction idempotency keys or musical entity IDs.

| Operation | Purpose | Changes active music? |
|---|---|---|
| `inventoryRequest` | Ask for a frozen current inventory or a named retained one. | No |
| `inventory` | Publish an exact bound inventory. | No |
| `blobRequest` | Ask for one bounded interval of exact immutable bytes. | No |
| `blobChunk` | Supply those bytes with range, length and digest. | No |
| `fragmentRequest` | Ask for selected subtrees from pinned native documents. | No |
| `fragment` | Supply exact values and honest selection/dependency coverage. | No |
| `propose` | Register immutable input/output inventories, scopes and byte recipes for staging. | No |
| `proposalStatus` | Report staged transaction state, missing blobs and diagnostics. | No |
| `statusRequest` | Request the retained state of an exact transaction/proposal. | No |
| `commit` | Request atomic application of a ready proposal under host authority. | Only if the host accepts and commits |
| `commitResult` | Report applied, not-applied or unknown outcome. | Reports the result; reception does not reapply it |
| `discard` | Release uncommitted staging for the exact transaction. | No; cannot undo an applied transaction |
| `diagnostic` | Report explicit failure or other diagnostic information. | No |

Each operation's payload is closed by its schema. A receiver that does not implement an operation returns `unsupported-operation`; it must not interpret arbitrary payload keys as commands.

## 3. Byte identity and JSON binding

`BlobIdentity` consists of `sha256` and `byteLength`, identifying a complete immutable byte sequence. SHA-256 is lower-case hexadecimal as required by Common. Byte length counts original bytes, not Base64 characters, decoded Unicode code points or decompressed audio frames.

`BoundInventory` and `BoundProposal` each contain an original UTF-8 JSON byte sequence in padded standard Base64, its SHA-256/length, and a readable parsed `value`. The receiver strictly decodes Base64, checks the exact length/digest, parses strict JSON, and requires `value` to equal that parsed JSON value. Duplicate object member names, non-JSON numbers, invalid UTF-8, and malformed Base64 are rejected. JSON objects compare by member names/values; array order, string code points and number values retain their meaning. String normalization, type coercion, renaming and guessed defaults are not equality operations.

No implicit canonical JSON representation is defined. Hashing a fresh serialization of `value` is not equivalent to hashing the recorded source bytes. A digest wrapper is outside the bytes it binds: neither Inventory nor Proposal includes the digest of its own enclosing bound record. This avoids a self-hash requirement.

The standard JSON, JSON Pointer and Base64 foundations are RFC 8259, RFC 6901 and RFC 4648, as referenced in [REFERENCES.md](REFERENCES.md). This document adds the OSTF binding/state rules, not an alternative JSON syntax.

## 4. Native transfer inventory

`Inventory` has `format:"OSTF-Transfer-Inventory"`, `version:"1.0.0"`, `projectId`, `kind`, `closure:"closed"`, `manifestPath:"manifest.json"`, a decoded native Manifest 1.4 `manifest`, and `members[]`.

Each member has a package-relative `path`, complete `blob` identity and `mediaType`. It represents one real package member. The inventory includes `manifest.json` itself and the Score member, so there are at least two members. The decoded `manifest` view must equal the JSON value of the exact manifest member bytes. Its `projectId` must match the inventory. Member paths are case-sensitive native container paths; duplicate/colliding paths, directory traversal, absolute filesystem paths and symlink substitution are not allowed.

Every Score, document and asset descriptor in the manifest must resolve to an inventory member with the corresponding exact digest; native byte-length, media-type and binding constraints remain applicable. Every inventory member must have a legitimate declared native role or permitted package-member role under the container rules. An extra executable file is not authorized to run merely because it has a digest. The inventory does not invent new asset owners.

`closure:"closed"` means the complete declared native dependency closure is available as actual immutable members. A required unresolved external asset cannot be hidden behind that claim. Native closed transfers have absent/empty `externalAssets`. An engine/model identifier or an optional unavailable re-editing capability may still exist as metadata; this does not make its unavailable executable/model bytes magically part of the package. Such absence remains explicit under the relevant generation/reproducibility contract.

The two kinds are:

- `full-project`: a complete project, potentially including generation history, reproducibility reports and other supplemental records. This form is useful for read-only delivery/archiving.
- `musical-snapshot`: the history-free musical projection defined by the current package specification, including active Score, Production, Expression, DSP, other genuinely required musical documents and actual resource closure. Native generation/reproducibility/transfer history and history-only dependencies are omitted.

A native transaction requires both base and result to be closed `musical-snapshot` inventories of the same project using Score 5.4.0 and its current companion combination. An inventory of a full project may be fetched or queried, but cannot be submitted as a musical transaction base/result. A migration from an older Score is an explicit separate operation before creating such a base.

The inventory's original bytes and digest identify one immutable inventory publication. They do not define a universal music-state canonicalization. Repacking a ZIP, reordering metadata entries without changing their defined meaning, or appending parent history alone must not make the underlying music different. Freshness is evaluated as described in section 11.

## 5. Inventory publication and cache use

`inventoryRequest` identifies `projectId`. With no `inventorySha256`, it asks for a newly frozen authorized current inventory. With a digest, it asks for that exact retained inventory; the provider must not substitute a newer one with the same project name. Optional limits communicate the requester's bounds.

An `inventory` response supplies one `BoundInventory`. A sender may publish an inventory in preparation for a proposal when the host's transport/application permits it. Publication only populates authorized staging/cache data. The receiving host still decides whether it can accept that record and whether any later change is authorized.

An authenticated peer may reuse an already-held inventory or blob by its exact digest/length. Knowledge of a digest is not permission to read another user's bytes. Cache lookup remains scoped to authorized projects or explicitly shared resources. If the bytes are unavailable, the provider returns `missing-resource`; it must not generate replacement bytes under an existing digest or assume that a similarly named source is equivalent.

Content deduplication reuses bytes only. Two Production asset IDs may intentionally reference equal bytes while remaining separate musical assets with different owners, regions or provenance. A cache must not merge entity IDs, tracks, Voices, takes or edits because their current bytes match. Reference counts and garbage collection must protect live and retained immutable dependencies; `discard` does not authorize deleting blobs still referenced elsewhere.

## 6. Bounded blob/chunk transfer

`blobRequest` names the complete `blob`, `offset` and `byteLength`. The range is half-open: `[offset, offset + byteLength)`. The sum must be within the complete byte length and the agreed receiver limit. A zero-length request is allowed only for an actually empty blob at offset zero. Neither an offset nor a length is a sample-frame position.

`blobChunk` repeats the complete blob identity and exact requested interval, and includes `chunkSha256` and Base64 data. The receiver checks strict decoding, decoded length, range agreement and chunk digest before retaining the piece. Unrequested larger data must not be treated as accepted merely because a provider sent it. The sender must respect operational bounds and may reject an interval before allocation.

Pieces can arrive out of order and be resumed. Overlapping pieces are allowed only when their overlapping bytes agree; a conflict invalidates that transfer. The receiver tracks actual covered intervals and never treats a count of received messages as proof of complete coverage. Once `[0, wholeLength)` is covered, it computes the whole resource digest and checks its declared length before exposing the complete blob to native parsers/processors. A chunk hash alone is insufficient.

For an empty blob, the empty byte sequence and its actual SHA-256 are still required. A compressed audio file's byte chunks have no implied relationship to decoded sample-frame boundaries. JSON chunks may split UTF-8 code points or tokens and are not parsed as complete native documents before exact assembly. A receiver may display a separate bounded text preview, but must not label it a complete project or use it for commit.

This streaming model requires no whole project ZIP in each message. An implementation can stage members from local cache and bounded chunks, then construct a ZIP later if needed. Physical compression choices do not change native music ownership. The protocol does not require ZIP member order or compression bytes to be identical between hosts.

That freedom does not replace an existing whole-archive identity. Generation Exchange 1.1 `requestProject`/`resultProject` artifacts bind the exact original OSTFP ZIP bytes. If Efficient Exchange transports such an artifact, transfer its original ZIP as one complete blob, possibly in chunks, or use an exact byte-reassembly recipe whose final ZIP digest/length match that artifact. A newly repacked ZIP with equivalent native members does not automatically satisfy the earlier artifact digest. Native music-state comparison and whole-container byte identity are separate contracts.

## 7. Read-only semantic fragments

`fragmentRequest` binds an inventory by exact digest/length and lists selectors. Each selector has its own ID, `documentPath`, plain RFC 6901 `pointer`, and `purpose` (`target`, `context`, or `dependency`). The selected member must be a JSON document in that pinned inventory. An optional Common `entity` corroborates the native identity at that location and must resolve consistently; it cannot introduce a new DSP/Expression/Generation namespace or grant mutation permission.

Pointers resolve only in the exact pinned document. The empty string selects its root. Array positions are locations in that immutable input, not persistent musical IDs. Pointer escapes are interpreted under RFC 6901; no percent-decoding or URI-fragment conversion is guessed. A request for a nonexistent field remains an omission and is not converted to an empty successful value. A higher-level user request such as a bar, track or phrase must first be resolved through its actual native timing/identity model into explicit selected subtrees; this protocol does not guess time units from a pointer or label.

The response contains `entries`, `omissions`, `selectionComplete`, `dependencyClosure`, and `dependencyMembers`. Each entry names its original selector, member path/digest, exact pointer, purpose and the corresponding parsed JSON value. It is the full value of that selected subtree. A provider must not return a filtered note array under the original whole-array pointer while claiming it is that exact subtree. If a smaller bounded extraction is needed, return explicitly selected actual subtrees or an omission.

Every selector has exactly one corresponding entry or omission. `selectionComplete:true` requires all selectors to be supplied exactly and no omissions. The digest/length of the inventory and source-document digest bind the context; the response is not an independent native document. `purpose:"context"` helps an AI or editor read neighboring information and never widens a later write scope.

`includeDeclaredDependencies:true` requests the transitive declared native dependencies needed to interpret the selected values. `dependencyMembers` identifies the required immutable members; actual bytes may be fetched separately. `dependencyClosure:"complete"` requires all such dependencies to be known and listed or already contained in the selected values, with no unresolved required reference. If the provider cannot determine a selected value's required closure, it reports `incomplete` rather than inventing one. With dependencies not requested, it reports `not-requested`.

Complete selection coverage and complete dependency enumeration are separate. Neither means the response contains the complete project. The `maxBytes` bound limits the serialized UTF-8 fragment response payload before transport encoding; when it cannot fit, the provider returns explicit `too-large` omissions or a `limit-exceeded` diagnostic, without truncating a value. Implementations can request smaller selectors in another message.

## 8. Byte recipes and actual delta transfer

A `BlobRecipe` identifies the complete intended output blob and an ordered array of segments. Each segment is one of:

| Kind | Exact operation |
|---|---|
| `copy` | Copy the given half-open byte interval from one complete immutable source `BlobIdentity` already accessible under the host's policy. The range must be in bounds. |
| `literal` | Decode the exact Base64 bytes, check segment byte length and SHA-256, and append them. |

The recipient concatenates segments in order. Their length sum must equal the output length and the final assembled bytes must have the output digest. A recipe has no implicit newline insertion, string normalization, JSON serialization, decompression, interpolation, random source, script or executable opcode. Recipes are not recursively evaluated against each other's partial outputs. A copy source must already be a complete authenticated byte sequence; if it is unavailable the proposal waits for it or fails explicitly.

Several result members may reuse the same completed blob. A member's native meaning still follows its descriptor, owner and references. The receiver is not required to reconstruct a recipe when it already holds the exact complete output blob. Each output digest may have at most one submitted recipe in a proposal, avoiding contradictory assembly plans. Two differently authored recipes for equal bytes are not assumed equivalent unless the exact complete output digest is established.

The protocol intentionally transfers byte recipes rather than automatically applying arbitrary JSON Patch operations to a live mutable project. A JSON document is assembled as exact output bytes in staging, then parsed and compared under its explicit semantic write scope. This gives efficient transfer while preserving native identity, complete result validation and transactional adoption boundaries.

## 9. Immutable proposals and explicit scope

`propose` identifies a `transactionId`, `idempotencyKey`, bound `proposal`, and optional bound `inventories` (at most the base and result). Inventories already available in the authorized cache may be omitted. A Proposal contains its own local ID, exact base/result inventory identities, document changes, asset changes, byte recipes, origin and optional description. Its binding digest covers the entire accepted proposal. A change of any instruction, inventory, scope or recipe is a different proposal; it cannot retain the same transaction identity and pretend to be a retry.

Both inventories must name the same project and current family combination. The base is a complete immutable musical snapshot. The result is a complete proposed musical snapshot, including unchanged material. A fragment alone cannot serve as either. Native documents and assets omitted from a result are actual removals and require corresponding authorization; omission is not a convenient way to avoid transferring unchanged content.

### Document changes

Each `DocumentChange` names one unique native JSON document `path`, `operation`, allowed pointers and protected pointers. Replace/remove bind `expectedSha256` to the base member. Add/replace bind `resultSha256` to the result member. Add requires that the path was absent in the base; remove requires absence in the result. Add/remove require whole-document permission (`allowedPointers:[""]`). A replacement's pointers identify exactly the JSON subtrees that may change in that input/output document.

Allowed pointers form a union of subtrees. Protected pointers override that permission. A pointer not present in the input may authorize a specifically named new object member if its parent exists and the host authorizes that insertion; it does not authorize replacing the parent. Outside the permitted subtrees, parsed JSON values and native stable identities must remain equal. Native semantic/reference integrity is required even inside an allowed subtree.

Any array insertion, deletion, reordering or length change requires authorization for that array's pointer, not merely one old numeric element position. A client must not use a shifted array index to overwrite a different note or track. If finer native time/identity authorization is imposed by the host, that policy remains an additional constraint and the broader pointer does not override it. A request that needs broader scope must be proposed again with authorization; the host cannot silently expand the accepted scope.

Protected values must remain present and equal at their native identity/location. A removal of an ancestor containing protected content is a conflict. Protection applies even when the entire document is writable. When scope cannot be reconciled safely with unknown required native semantics, the host rejects instead of assuming the unknown content can be overwritten.

### Asset changes and manifest derivation

Each `AssetChange` names a unique non-document member path and add/replace/remove operation, with the same absent/expected/result preconditions. It is a request for that actual asset change, not permission to alter every place where a similar filename appears. Native resource owners, IDs and package bindings remain authoritative.

Every changed/added/removed non-manifest member must be accounted for exactly once by the appropriate document or asset change. Unchanged members retain exact bytes and native descriptor identity. A path cannot be both kinds or appear multiple times. Recipes may produce data but do not themselves authorize its introduction into the project.

The resulting native manifest must be complete and coherent. Its `packageFormat`, `packageVersion`, `projectId`, `title`, `metadata` and `extensions` retain their input JSON values for a native transaction. Changes to Score/document/asset descriptors and bindings must be the necessary consequence of the explicitly authorized member changes, including exact changed hashes; unrequested descriptor retargeting is forbidden. A manifest-only project metadata edit belongs to a separately authorized full host operation, not a hidden side effect of a partial music transaction.

If a changed Score requires Production, Expression or DSP hash pins to change, those affected documents and pointer changes must be part of the same proposed transaction. A host must not repair unlisted affected musical documents silently. Similarly, a note/lyric edit must update dependent mappings or report that the proposed state is incomplete. Original resource URI values are not rewritten merely because cache locations differ.

## 10. Staging, states and idempotency

The protocol distinguishes these states:

| State | Meaning |
|---|---|
| `waiting-resources` | The proposal is retained but required inventories, copy sources or result blobs are missing. Active music is unchanged. |
| `ready` | Required staging bytes and the complete proposed result have been accepted under the host's structural/semantic/scope checks. It is still inactive and the live base is not reserved. |
| `rejected` | The proposal cannot be staged/applied under the accepted contract; diagnostics explain why. |
| `discarded` | Uncommitted staging was explicitly discarded. |
| `expired` | Uncommitted staging passed the provider's retained lifetime. |
| `applied` | The proposal was atomically committed exactly once. |

The normal progression is `waiting-resources` to `ready` to `applied`. A proposal may reach `ready` directly if all data is already held. Waiting or ready may end in rejected, discarded or expired. Terminal states never transition back to ready or create a new application. A status `sequence` is monotonic for one transaction: each new state snapshot increases it; retransmission of the same snapshot retains its sequence. A lower sequence cannot overwrite a later client view; different content under the same transaction/sequence is a protocol error.

`missingBlobs` lists exact missing identities, including inventory documents when relevant. A ready/applied transaction has no missing required blobs. Missing optional execution dependencies remain disclosed under their native contracts; a physically closed stored project does not imply that its plugin/model can execute on this host.

Proposal idempotency is scoped to the authenticated caller, service namespace and `idempotencyKey`. The same key with the same `transactionId` and exact proposal digest returns the same retained transaction. The same key or transaction identity with different bound proposal content returns `idempotency-conflict`. Optional retransmission of previously supplied inventory records does not change the proposal when their exact referenced identities remain the same.

The provider retains enough identity/terminal information to avoid duplicating an operation during its declared retention contract. If it loses that knowledge, it must report `outcome-unknown` or `transaction-expired` and reconcile safely; it must not silently interpret a previously used key as a new operation in the same namespace. A client cannot resolve an unknown outcome by automatically generating a new key and resubmitting the same user change.

`statusRequest` binds both transaction ID and proposal digest. `discard` uses the same pair. Discard before commit releases only this uncommitted transaction's staging references; it does not erase other projects/history or undo an applied result. Commit and discard race under one atomic terminal-state decision: whichever is accepted first determines the outcome. A later discard cannot reverse applied music.

## 11. Freshness and atomic commit

`commit` binds the transaction, exact proposal digest and a commit idempotency key. The host must re-evaluate authority, complete dependencies, current constraints and the current musical base immediately before the atomic application. A prior `ready` message is not a lock or a promise that the user has not edited the project meanwhile.

Freshness compares the pinned base's actual native music state with the current host state: exact Score/Production/Expression/DSP and other active musical document bytes, active descriptor identities, and required native resource/binding closure. It does not compare only a display revision, only Score hash, only ZIP hash or only a newly serialized inventory hash. The comparison is based on the decoded native projection and its actual identified bytes. Container compression, member order and equivalent inventory representation alone are not musical changes. Appending parent generation/reproducibility/transfer history alone is not a musical change; changing an active expression curve or DSP graph is.

If the base changed, return `stale-base`. Preserve the staged alternative for inspection according to retention policy, reject its application, or create an explicitly reconciled new proposal with a new base and identity. Never silently apply old array pointers or overwrite later user edits. Disjoint changes may be merged only through that explicit reconciliation, with all resulting references and scope checked again; this protocol does not prescribe an automatic merge algorithm.

For a successful commit, publish the complete resulting musical state and required dependency/binding updates in one coherent transaction. Readers must not observe a half-updated Score with an old Production/DSP binding. Parent generation/reproducibility history is retained separately and the host refreshes any active owner bindings/history required by those profiles without overwriting earlier immutable records. A Generation candidate still needs its explicit generation-adoption semantics; Efficient Exchange cannot manufacture a satisfied assessment or skip that adoption contract.

Plugin Context and Distributed Session keep their own authority/commitment rules. A remote content-transfer peer does not acquire broader mutation rights by supplying a complete output snapshot. Loading models, executing DSP, selecting a take, unmuting a region or playing audio is not an automatic side effect of inventory publication, resource transfer, fragment delivery or staging. A committed music edit changes only the authorized project state and selection described by its native data.

Commit idempotency binds authenticated caller/service namespace/key to the exact transaction and proposal. A repeated accepted commit returns its original outcome and must not apply again. Different content under the same key conflicts. An applied `commitResult` names the exact proposed result inventory digest. `not-applied` supplies diagnostics and promises that this commit did not alter active music. `unknown` supplies an outcome-unknown diagnostic when the system cannot safely establish whether application occurred; it is not a successful or failed receipt that may be fabricated for convenience.

After an uncertain network interruption, query the retained transaction and reconcile actual current state before deciding on any further change. A host should publish its state and receipt atomically enough to recover the committed result. If that guarantee is unavailable, it must expose the uncertainty instead of producing a second application under a fresh key.

## 12. Limits, failures and resource safety

Resource limits may cover inventory/member/chunk/fragment bytes, recipe segment count, total staging bytes and transaction count. Enforce bounds before allocation and on decoded/assembled sizes, not only compressed transport size. An omitted bound is not an infinite-resource commitment. Unsupported limits or formats return explicit diagnostics; the protocol does not require accepting arbitrarily deep JSON, unbounded graphs, enormous assets or unknown code.

All file access resolves through authorized inventory/member/blob identities. A byte recipe cannot name a filesystem path, network URI or executable. URI references in native documents retain their normal access policy and do not cause automatic fetching. An Implementation Profile's declared dependencies do not override these rules.

The public diagnostic codes distinguish unsupported operation/family/capability, denied access, limits, missing resources, invalid inventory/fragment/proposal, byte mismatch, scope/protection conflict, stale base, idempotency conflict, terminal/expired transaction, unknown outcome and internal failure. Detailed messages should identify the relevant path/pointer when safe and useful. They must not leak unauthorized material as a diagnostic convenience.

## 13. Worked examples and implementation boundary

[08-efficient-exchange.json](../examples/08-efficient-exchange.json) is an explicitly illustrative catalog, not itself one protocol envelope or a native project. It contains actual input/result Score and manifest bytes, their exact inventories, a title/revision byte recipe, complete message envelopes and alternate terminal cases. The expected states are authored examples, not a recorded service run.

[SDK_CONTRACT.md](SDK_CONTRACT.md) defines language-neutral entry points around these rules. Applications may implement them incrementally and declare bounded module support. The current release provides the written contracts and authored fixtures; no service, validator, transaction engine, DSP renderer or interoperability test was executed for this publication.
