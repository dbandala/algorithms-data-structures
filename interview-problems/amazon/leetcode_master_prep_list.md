# Complete LeetCode + Design Prep List — Amazon SDE → Senior/SDE3 bar

> Compiled 2026-10-16. Cross-references the existing repo inventory
> (`problem-solving/`, `system-design/`) against a deep forum/Discuss sweep
> (LeetCode Discuss 2025-2026 compilation threads, a 4,577-report Amazon
> frequency gist, crackedprep.com's Feb-2026 tracker, TeamBlind, Glassdoor,
> and a July-2025 Mexico City SDE report) to find what's **actually being
> reported right now**, not stale evergreen lists. Companion to
> [study_plan_digital_payments_lead_sde.md](study_plan_digital_payments_lead_sde.md) —
> that file is the week-by-week plan; this file is the exhaustive problem
> inventory it draws from.
>
> Legend: ✅ = already in this repo (file linked) · 🆕 = gap, not yet in repo.

---

## A. Tier 1 — reported in nearly every 2025-2026 source (highest ROI)

Good news: **every Tier-1 problem is already in the repo.** This is your
cold-redo list for Week 1 of the existing plan — don't skip these just
because they're "easy," they're also the most likely to get an
unprompted follow-up twist at the Senior bar.

| # | Problem | Pattern | Status |
|---|---|---|---|
| 1 | Two Sum | Hash map | ✅ [two_sum.py](../../problem-solving/two_sum.py) |
| 200 | Number of Islands | Grid BFS/DFS | ✅ [number_of_islands.py](../../problem-solving/number_of_islands.py) |
| 3 | Longest Substring Without Repeating Characters | Sliding window | ✅ [longest_unique_substring.py](../../problem-solving/longest_unique_substring.py) |
| 146 | LRU Cache | Design | ✅ [lru_cache.py](../../problem-solving/lru_cache.py) |
| 56 | Merge Intervals | Intervals | ✅ [merge_intervals.py](../../problem-solving/merge_intervals.py) |
| 42 | Trapping Rain Water | Two pointers | ✅ [trapping_rain_water.py](../../problem-solving/trapping_rain_water.py) |
| 347 | Top K Frequent Elements | Heap/bucket sort | ✅ [top_k_frequent_elements.py](../../problem-solving/top_k_frequent_elements.py) |
| 207/210 | Course Schedule / II | Topological sort | ✅ [course_schedule.py](../../problem-solving/course_schedule.py) / [course_schedule_2.py](../../problem-solving/course_schedule_2.py) |
| 139 | Word Break | DP | ✅ [word_break.py](../../problem-solving/word_break.py) |
| 215 | Kth Largest Element in an Array | Heap/quickselect | ✅ [kth_largest_element_in_an_array.py](../../problem-solving/kth_largest_element_in_an_array.py) |
| 973 | K Closest Points to Origin | Heap | ✅ [k_closest_points_to_origin.py](../../problem-solving/k_closest_points_to_origin.py) |
| 994 | Rotting Oranges | Multi-source BFS | ✅ [rotting_oranges.py](../../problem-solving/rotting_oranges.py) |

---

## B. Gap list — new problems to add, by priority

These are reported in recent (2025-2026) sources but **not yet in the
repo**. Ordered by signal strength within each tier.

### Tier 1 — add first (named in specific 2025-2026 reports, not just evergreen lists)

| # | Problem | Pattern | Why it's here |
|---|---|---|---|
| 2812 | Find the Safest Path in a Grid | Multi-source BFS + binary search on answer | Named explicitly in an **Aug 2026 Bar Raiser report** — directly current |
| 560 | Subarray Sum Equals K | Prefix sum + hash map | Named directly in a **July 2026 phone screen** report; same family as your [continuous_array.py](../../problem-solving/continuous_array.py) (LC 525) — do both, they train the same prefix-sum-equality skill you were just debugging |
| 438 | Find All Anagrams in a String | Sliding window | Named directly in a **May 2026 phone screen** report |
| 127 | Word Ladder | BFS on implicit graph | "Most-reported single Hard graph question" across SDE-1/SDE-2 lists, still current |
| 239 | Sliding Window Maximum | Monotonic deque | Recurring "Tier 3" question per gist, deque pattern you don't have elsewhere |
| 55 / 45 | Jump Game / Jump Game II | Greedy/DP | Staple across SDE-1 and SDE-2 lists; you have no Jump Game variant yet |
| 337 | House Robber III | Tree DP | Closes the Robber trilogy — you have I and II, this is the binary-tree version and a different DP shape |
| 64 | Minimum Path Sum | Grid DP | Common grid-DP warm-up, missing from your DP set |
| 224 | Basic Calculator | Stack + parsing | Recurring SDE2 phone-screen question; good production-code/edge-case round |
| 273 | Integer to English Words | String construction, Hard tier | Classic Amazon Hard staple, string-heavy, nothing like it in your repo |
| 1169 | Invalid Transactions | Array/hash parsing | Payments-shaped (fraud-flag parsing) — thematically on-target for this org even though not confirmed payments-specific |

### Tier 2 — strong pattern coverage, still recurring

| # | Problem | Pattern |
|---|---|---|
| 827 | Making A Large Island | Grid BFS/DFS + union-find angle |
| 934 | Shortest Bridge | Multi-source BFS |
| 399 | Evaluate Division | Graph (weighted union-find or DFS) |
| 332 | Reconstruct Itinerary | Eulerian path / DFS backtracking |
| 841 | Keys and Rooms | Graph reachability |
| 802 | Find Eventual Safe States | Graph cycle detection |
| 547 | Number of Provinces | Union-find / connected components (companion to the one you have) |
| 863 | All Nodes Distance K in Binary Tree | Tree→graph BFS |
| 1197 | Minimum Knight Moves | BFS shortest path on infinite grid |
| 518 | Coin Change II | DP (counting, not min) — distinct DP shape from your Coin Change |
| 140 | Word Break II | DP + backtracking (companion to Word Break) |
| 1235 | Maximum Profit in Job Scheduling | DP + binary search, interval-flavored |
| 1277 | Count Square Submatrices With All Ones | 2D DP |
| 340 | Longest Substring with At Most K Distinct Characters | Sliding window |
| 904 | Fruit Into Baskets | Sliding window (same shape as 340) |
| 1658 | Minimum Operations to Reduce X to Zero | Sliding window (reframed as prefix sum) |
| 424 | Longest Repeating Character Replacement | Sliding window |
| 692 | Top K Frequent Words | Heap + custom comparator |
| 295 | Find Median from Data Stream | Two heaps — explicit SDE2 report |
| 460 | LFU Cache | Design, harder companion to LRU |
| 355 | Design Twitter | Design + heap merge |
| 380 / 381 | Insert Delete GetRandom O(1) (+ Duplicates) | Design, array+hashmap |
| 528 | Random Pick with Weight | Binary search + prefix sum |
| 472 | Concatenated Words | Trie + DFS/DP (companion to your Trie file) |
| 1275 | Design Tic-Tac-Toe | Design, O(1) win-check trick |
| 968 | Binary Tree Cameras | Tree DP / greedy post-order |
| 662 | Maximum Width of Binary Tree | BFS with position encoding |
| 25 | Reverse Nodes in k-Group | Linked list manipulation |
| 772 | Basic Calculator III | Stack + recursion (Hard companion to 224) |

### Tier 3 — lower priority (fading from onsite reports, but still valid OA padding)

Detect Cycles in a 2D Grid (1559) · Critical Connections in a Network
(1192) · Bus Routes (815) · All O\`one Data Structure (432) · Online
Election (911) · Partition Labels (763) · Most Common Word (819) ·
Reorder Data in Log Files (937) · Search Suggestions System (1268) ·
Subtree of Another Tree (572) · Prison Cells After N Days (957) ·
Number of Dice Rolls With Target Sum (1155).

### Amazon-exclusive OA bank (not standard numbered LeetCode, GfG/Discuss-sourced)

These circulate specifically as **Amazon Online Assessment** questions
(not confirmed on current onsite loops, so treat as OA-only padding, not
onsite prep): Five Star Sellers · Optimal Utilization · Fill the Truck ·
Treasure Island I & II · Critical Routers · Min Cost to Connect Ropes ·
Min Cost to Connect All Nodes · Zombie in Matrix (same pattern as Rotting
Oranges — skip if short on time) · Favorite Genres · Number of Clusters ·
Substrings of Size K with K Distinct Chars · Max of Min Altitudes.
Only worth doing if your OA isn't waived for your level.

---

## C. LLD / HLD design rounds (theme-level, no LeetCode number)

Design rounds are weighted at least as heavily as coding at the Senior
bar. Cross-checked against what's already built in
[system-design/](../../system-design):

| Design | Status |
|---|---|
| Rate limiter | ✅ [distributed_rate_limiter](../../system-design/distributed_rate_limiter) — reframe per-merchant per existing study plan |
| Notification/alerting at scale | ✅ [notification_system.excalidraw](../../system-design/notification_system.excalidraw) |
| URL shortener (TinyURL) | ✅ [url_shortener.excalidraw](../../system-design/url_shortener.excalidraw) |
| Ride-hailing / matching service | ✅ [ride_matching_service.excalidraw](../../system-design/ride_matching_service.excalidraw) |
| Food delivery platform | ✅ [food_delivery_system.excalidraw](../../system-design/food_delivery_system.excalidraw) |
| Distributed job scheduler | ✅ [distributed_job_scheduler.excalidraw](../../system-design/distributed_job_scheduler.excalidraw) |
| **Parking lot system** | 🆕 — repeatedly called "the most common Amazon LLD question" (multi-floor, spot search, vehicle-type counting); you have nothing like it |
| **Elevator system** | 🆕 — classic Amazon OOD staple, state-machine heavy (pairs well with your existing FSM/dispatch-table work in `embedded-systems/`) |
| **Vending machine** | 🆕 — state machine + payment flow, directly payments-adjacent |
| **Amazon Locker System (HLD)** | 🆕 — named explicitly in an SDE2 100-list design section; also thematically on-brand for a logistics/payments org |
| **Collaborative doc editor (Google-Docs-style)** | 🆕 — named in recent SDE2 compilation; tests CRDT/OT + consistency reasoning, good Senior-bar depth signal |
| **Employee ratings / review system** | 🆕 — named in recent SDE2 compilation, lower priority than the above |
| Payment gateway / ledger / offline mobile payment / fraud pipeline | Already scoped as **new, from-scratch** designs in the study plan's Week 3-4 — no change, those remain your top-priority payments-specific designs |

---

## D. Payments/fintech signal — what the forums actually show

No source ties a specific LeetCode number to Amazon's Digital Payments
org — the signal is thin and theme-level only:

- No leaked payments-org-specific coding question exists in current
  public discussion (checked LeetCode Discuss, Glassdoor, a July-2025
  Mexico City SDE report — that report confirms the **process shape**
  — OA → live coding in English → LP behavioral — but discloses no
  specific problem).
- The closest thematically-adjacent *coding* problems are **Optimal
  Account Balancing (465)** — ✅ already in your repo
  ([optimal_account_balancing.py](../../problem-solving/optimal_account_balancing.py))
  — and **Invalid Transactions (1169)**, added to Tier 1 above.
- Everything else payments-specific is a **system-design theme**
  (idempotency keys, double-charge prevention, outbox pattern,
  ledger/reconciliation, fraud scoring) — already fully scoped in the
  study plan's Week 3-4 section. Don't go looking for a payments
  LeetCode problem that doesn't exist; put that energy into the design
  rounds instead.

---

## E. How this plugs into the existing 6-week plan

- **Week 1 diagnostic**: pull your 4 random timed problems from Section A
  (all already in repo) — this is unchanged.
- **Week 1-2 gap reps**: work Section B Tier 1, then Tier 2, in order.
  That's ~11 + ~28 problems — at 2-3/day over the existing Week 1-2
  window you'll clear Tier 1 and most of Tier 2; Tier 3 and the OA bank
  are optional overflow if you still have runway before the loop date.
- **Week 3-4 design**: Section C's four 🆕 LLD items (parking lot,
  elevator, vending machine, locker system) are good 45-minute drills to
  slot alongside the payments-specific designs already in the plan —
  bar raisers sometimes open with a "warm-up" generic LLD before pivoting
  to the domain-specific one, so having both ready matters.
- No change needed to Week 5-6 (LPs, mocks).

---

## Next step

This file is the **list only** — none of the 🆕 problems have skeleton
files yet. If you want, I can scaffold Python skeleton files for the
Tier 1 (and optionally Tier 2) gap list the same way the existing 50
pattern-gap files were created, so they show up in `problem-solving/`
ready to fill in.
