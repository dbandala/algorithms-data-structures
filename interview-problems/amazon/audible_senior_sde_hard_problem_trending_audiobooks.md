# Audible — Senior SDE Hard Practice Problem: "Trending Now"

> Compiled 2026-12-17. Built the same way as
> [leetcode_master_prep_list.md](leetcode_master_prep_list.md) and
> [study_plan_digital_payments_lead_sde.md](study_plan_digital_payments_lead_sde.md) —
> researched from current (2025-2026) interview reports, then turned into
> a from-scratch problem rather than a recycled LeetCode number, so it
> won't show up verbatim in a question bank.

## What the research actually shows

Sources (Dec 2026 search):

- [Audible SWE interview questions — Glassdoor](https://www.glassdoor.com/Interview/Audible-Software-Engineer-Interview-Questions-EI_IE9266.0,7_KO8,25.htm)
  and the [SDE II-specific Glassdoor page](https://www.glassdoor.com/Interview/Audible-Software-Development-Engineer-SDE-II-Interview-Questions-EI_IE9266.0,7_KO8,44.htm) —
  loop is **5 rounds: 3 coding + 1 system design** (+ HM/bar-raiser), each
  coding round opens with a short behavioral check against **Audible's
  People Principles** (their flavor of Amazon's LPs) before the technical
  portion.
- [Prepfully — Audible SWE interview questions, 2026 list](https://prepfully.com/interview-questions/audible/software-engineer) —
  standard-band Audible rounds skew **Easy-Medium**, one specific reported
  question is domain-flavored: *"find all combinations of two audiobooks
  that sum to a given target value"* (a Two Sum variant with an audiobook
  skin) — confirms the loop likes to re-skin standard patterns in
  listening/catalog terms rather than inventing new algorithms.
- [onsites.fyi — Amazon SDE III Senior interview questions](https://www.onsites.fyi/blog/article/amazon-sde-iii-software-engineer-interview-questions) —
  the signal that matters most for *your* bar: at Senior/SDE-III, coding
  problems become **"LeetCode Hard level with multiple constraints"** —
  explicit examples reported: *"design a concurrent LRU cache with TTL
  eviction," "optimize a job scheduler for 1M tasks/sec with priority
  queues," "implement a distributed semaphore for rate limiting across 100
  nodes," "design a thread-safe, memory-efficient in-memory database with
  snapshot isolation."* The pattern: **take a Medium data-structure
  design, then bolt on scale + concurrency + memory constraints as live
  follow-ups.**
- [InterviewKickstart — Amazon SDE interview questions 2026](https://interviewkickstart.com/interview-questions/companies/amazon/sde) —
  general-band Amazon coding still centers on arrays/strings, hash maps,
  trees/graphs (BFS/DFS), DP, heaps/priority queues, and recursion — so the
  Senior-bar "hard" questions are usually **two of these patterns fused
  together**, not an exotic new one.

**Takeaway for this file**: build one problem that (a) re-skins a classic
pattern in Audible's domain the way their actual reported questions do,
(b) fuses two-plus patterns the way Amazon's general Hard tier does, and
(c) has live follow-ups toward concurrency/scale the way the SDE-III
reports describe — that's what a lead-level loop will actually feel like,
closer to the real thing than drilling a raw LeetCode Hard number.

---

## Problem: Trending Now

Audible wants a real-time **"Trending Now"** rail on the home screen: the
K audiobooks with the most plays in the trailing 24 hours, updated as
plays stream in continuously from the mobile/Fire apps.

Design a class that supports:

```
record_play(audiobook_id: str, timestamp: int) -> None
get_top_k(k: int, now: int) -> list[tuple[str, int]]
```

- `record_play` is called once per playback-start event, roughly
  **10,000 times/second** at peak, across a catalog of **~2,000,000**
  titles.
- `get_top_k` returns up to `k` `(audiobook_id, count)` pairs for plays
  within the trailing `window_seconds` (e.g. 24h), **sorted by count
  descending, ties broken by most recent play descending**. It's called
  far less often than `record_play` (the rail refreshes every few
  seconds), so it's fine for it to do more work per call than
  `record_play` does.
- **Events can arrive slightly out of order**: ingestion is distributed,
  so a `record_play` call can land with a timestamp up to `SKEW_SECONDS`
  (say 5s) earlier than the latest timestamp already recorded for that
  title. The window is 24h, so this skew is tiny relative to it — that
  fact is meant to be used, not fought.
- `k` is small (≤ 100). Counts you must expire as the window slides —
  there's no explicit "un-play" event, so something has to notice that an
  old timestamp fell out of the window.

### Example

```
window_seconds = 100
record_play("A", 0); record_play("A", 10)
record_play("B", 5); record_play("B", 6); record_play("B", 7)

get_top_k(2, now=50)   -> [("B", 3), ("A", 2)]

record_play("A", 90)
get_top_k(2, now=90)   -> [("A", 3), ("B", 3)]   # tie, A more recent -> ranks first

get_top_k(2, now=115)  -> [("A", 1)]             # B's three plays (5,6,7) all
                                                   # aged out of the last 100s;
                                                   # A's 0,10 aged out too, only
                                                   # the play at 90 survives
```

### Why this is genuinely Hard, not a re-skinned Medium

A naive approach — recompute every title's count from scratch on every
`get_top_k`, or keep one global heap and never touch it between plays —
is either too slow (O(catalog) per query) or wrong (a heap entry's count
goes stale the instant time passes, with no event to trigger a decrease).
The real difficulty is **the window slides continuously but counts only
change explicitly on insert, never on expiry** — you need a structure
that tolerates stale entries and fixes them lazily, which is the same
core trick behind LFU Cache (LC 460) and lazy-deletion Dijkstra, fused
with the sliding-window-per-key trick from problems like Sliding Window
Maximum (LC 239). Two fused patterns, exactly matching what the SDE-III
reports describe.

### Approach sketch (don't peek before attempting)

1. Per `audiobook_id`, keep a `deque` of play timestamps. `record_play`
   appends; expiry pops from the front while `front <= now - window`.
   This is O(1) amortized per timestamp over its lifetime — each
   timestamp is pushed once, popped once, ever.
2. Maintain a max-heap keyed by `(-count, -last_played, id)`. Every
   `record_play` pushes a **new** heap entry with the freshly recomputed
   count — old entries for the same id are left in the heap, stale.
3. `get_top_k` pops from the heap; for each popped entry, **re-validate**
   it against the authoritative current count (re-run expiry for that id
   with the query's `now`). If it matches, it's a genuine top-k member —
   keep it. If it's stale, push the corrected entry back and keep
   popping. Track `seen` ids so a title's older stale entries don't get
   double-counted once its freshest entry has already been accepted.
4. The clock-skew insight: because skew is bounded to a few seconds and
   the window is 24h, you never need to keep a title's deque sorted to
   handle out-of-order arrivals — the disorder never occurs anywhere near
   the expiry boundary the front-popping logic inspects. Recognizing you
   can *skip* a sorted-insert is the kind of "don't over-engineer" signal
   a bar raiser is listening for.

Full reference implementation with a correctness-checked example
(including the duplicate/expiry/out-of-order cases above) is in
[audible_trending_audiobooks.py](audible_trending_audiobooks.py) — write
your own version first, then diff your approach against it.

**Complexity**: `record_play` is O(log n) for the heap push, O(1)
amortized for expiry (n = live heap entries, bounded by total plays in
the window). `get_top_k(k)` is O((k + s) log n) where `s` is the number
of stale entries encountered before finding k valid ones — amortized
across calls this stays cheap because each stale-correction reflects real
elapsed time, not unbounded rework.

---

## Follow-ups to rehearse out loud (this is where Senior loops actually live)

Narrate these unprompted if the interviewer doesn't ask — at the Senior
bar, raising the next constraint yourself is part of the signal.

1. **Concurrency** — multiple ingestion workers call `record_play`
   concurrently; `get_top_k` is read by the home-screen service
   concurrently with writes. A single global lock around the shared heap
   serializes 10k/s writes through one critical section — bad. Shard by
   `hash(audiobook_id) % P` into `P` independent `TrendingTracker`
   shards, each with its own lock (or lock-free via per-shard
   single-writer queues); `get_top_k` queries all `P` shards for their
   local top-`k` and merges with a small k-way heap merge —
   `O(P·k·log k)`, not `O(catalog)`.
2. **Scale past one box** — 2M titles × 24h of timestamps is too much
   per-title state to hold exactly on one node if the catalog or window
   grows. Discuss trading exact counts for a bounded-memory approximate
   structure — Count-Min Sketch for frequency estimation, or the
   Space-Saving algorithm (what Twitter's real trending-topics systems
   use) to track only candidate-worthy titles with bounded error, instead
   of exact per-title counters for the entire catalog.
3. **Reconciliation across shards after a rebalance** — if `P` changes
   (autoscaling the shard count), a title's history is now split across
   the wrong shards. Talk through a migration strategy (dual-write during
   a transition window, or just accept a bounded "cold window" per
   reshard since this is a trending *rail*, not a financial ledger — the
   cost of a brief accuracy dip is low, which is the right trade-off call
   to state explicitly).
4. **Memory bound** — what if a tiny fraction of titles are pathologically
   bursty (e.g. a bot inflates play counts)? Discuss a per-title/per-IP
   rate cap on `record_play` ingestion as a defensive measure, separate
   from the data-structure design itself — shows you're thinking about
   abuse, not just the happy path, which tends to read well against
   Audible's Customer Obsession / Insist on the Highest Standards
   principles.

## How this plugs into the existing plan

Slot this as the **Day 6 "Hard problem combining two patterns"** drill
already called for in
[study_plan_digital_payments_lead_sde.md](study_plan_digital_payments_lead_sde.md#week-1–2-coding-dsa-senior-bar) —
same cadence, just the payments domain swapped for Audible's actual
domain. Time-box: 35 minutes to a correct single-node solution before
looking at the reference file, then 15 minutes narrating the four
follow-ups above out loud, unprompted, as if a bar raiser just asked
"how would this change at 100x scale?"
