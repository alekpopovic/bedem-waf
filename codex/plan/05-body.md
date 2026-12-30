# v0.5 · Bounded body inspection

Read request content asynchronously and preserve upstream semantics across supported adapters.

**Phase suite** (from repository root, once the phase has built its prerequisites)

```sh
cd next && cargo test --locked --offline --workspace && sh tests/nginx/run.sh
```

Follow [the execution contract](../RUN.md). Use targeted checks during implementation and the complete suite at the phase gate. Paths below are planned locations. Create missing targets and tests as needed.

## BW-041 · Specify body states

**Target** `next/contracts/body.md`

Define absent, pending, complete, partial, oversized, unsupported and error outcomes. Separate transport size limits from inspection limits and document count behavior.

**Acceptance** — A matrix predicts status, forwarded bytes, event flag and cleanup for every state.

## BW-042 · Read without blocking workers

**Target** `next/nginx/src/body.c`

Use native asynchronous body callbacks with explicit request ownership, phase resume state and one-shot finalization. Never wait for network or file I/O on the event loop.

**Acceptance** — Buffered and deferred callbacks each produce a single verdict. A client disconnect does not resume or finalize twice.

## BW-043 · Handle file-backed buffers

**Target** `next/nginx/src/buffers.c`

Process memory chains incrementally. For temporary files implement bounded safe offload or an explicit documented unsupported outcome. Preserve original offsets for proxying.

**Acceptance** — A small body and a forced file-backed body deliver expected bytes or the declared protected refusal. No synchronous file read runs in the worker.

## BW-044 · Parse forms and media types

**Target** `next/core/src/body/form.rs`

Parse content type and parameters once. Bound key count, decoded bytes and repeated form fields. Expose parse state to policy.

**Acceptance** — A harmless multilingual form with repeated fields gives identical results across split chunks. Unsupported types stay explicit.

## BW-045 · Inspect JSON structurally

**Target** `next/core/src/body/json.rs`

Bound depth, token count, strings and extracted fields. Define duplicate key handling, cancellation and field redaction. Discard raw data promptly.

**Acceptance** — At-limit nesting passes, excess depth is classified, and a marked private value never appears in traces.

## BW-046 · Process multipart metadata

**Target** `next/core/src/body/multipart.rs`

Stream part headers and lengths with bounded boundary state. Limit field count, filenames and file bytes inspected. Keep file contents out of audit.

**Acceptance** — Split multipart boundaries and an empty upload preserve file bytes. A count-limit case produces the expected reason.

## BW-047 · Budget content coding

**Target** `next/core/src/body/coding.rs`

Handle explicitly enabled encodings with decoded-size, expansion and CPU ceilings. Keep original compressed content untouched for forwarding. Reject unknown stacks under strict profiles.

**Acceptance** — Synthetic compressed text matches the uncompressed semantic view. Exceeding the decoded limit stops work and records partial coverage.

## BW-048 · Verify streaming routes

**Target** `next/tests/nginx/streaming`

Define behavior for chunked requests, Expect handling, streaming uploads and unbuffered proxy routes. Require an explicit route exception for incompatible full inspection.

**Acceptance** — Supported routes preserve chunk content. Incompatible routes fail validation or report the declared limited inspection mode.

## BW-049 · Bound cleanup and concurrency

**Target** `next/tests/nginx/body_budget`

Exercise concurrent synthetic uploads with cancellation, memory pressure and multiple reloads. Instrument buffer and transaction lifetimes.

**Acceptance** — Peak usage stays under the declared envelope and returns to baseline. No body is written to a diagnostic file.

## BW-050 · Gate body support

**Target** `next/docs/releases/0.5.md`

Run native body conformance for every state and content family. Document tuning for uploads and how to restore the preceding profile.

**Acceptance** — All forwarded byte checks pass. Unsupported routes and files are visible in coverage reporting without raw content.
