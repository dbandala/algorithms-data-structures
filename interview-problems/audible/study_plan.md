# Audible Interview Loop — Intensive Study Plan

> Note: Audible is an Amazon subsidiary and follows Amazon's standard SDE hiring
> pipeline. This plan is based on well-documented, stable facts about that
> process, not a live scrape of job postings — update it if your recruiter
> email specifies something different.

## The loop, at a glance

The "first offline assignment" is almost certainly the **Online Assessment (OA)**,
done solo on your own time (commonly via HackerRank / Amazon's assessment
portal). It typically has two parts:

1. **Coding section** (~70–90 min): 1–2 problems, LeetCode Easy–Medium
   difficulty. Common topics: arrays/strings, hash maps, two pointers /
   sliding window, intervals, trees/graphs (BFS/DFS), heaps/top-K, basic DP.
2. **Work Style / Work Simulation assessment**: situational-judgment
   multiple-choice questions mapped to Amazon's 16 Leadership Principles (LPs)
   — no coding, just "how would you behave in this scenario."

If the OA is cleared, next is a **virtual onsite loop** (4–5 interviews,
~1 hr each): each round pairs a technical problem (coding, and for senior
roles possibly system design/OOD) with 1–2 LP behavioral questions in STAR
format. One round is typically the Bar Raiser, focused heavily on LPs.

## Day 1 — Core coding patterns (6–8 hrs)

| Block | Focus | Do |
|---|---|---|
| 1 (90 min) | Arrays / Hashing / Two-pointer | Redo [watch_score.py](../amazon/watch_score.py) from scratch without looking at the existing solution; then solve 2 fresh problems: "min window containing two targets", "subarray sum equals K" |
| 2 (90 min) | Sliding window & intervals | Re-derive [audible_listening_session.py](../amazon/audible_listening_session.py); add: merge intervals, insert interval, meeting rooms II |
| 3 (90 min) | Heaps / Top-K | Re-derive [audible_listening_logs.py](../amazon/audible_listening_logs.py) using a heap instead of full sort (O(n log k) vs O(n log n) — be ready to discuss the tradeoff); solve "K closest points" ([k_closest_points_to_origin.py](../../problem-solving/k_closest_points_to_origin.py)), "kth largest element" ([kth_largest_element_in_an_array.py](../../problem-solving/kth_largest_element_in_an_array.py)) |
| 4 (90 min) | Trees / Graphs (BFS/DFS) | Review [breadth_first_search.py](../../algorithms/breadth_first_search.py), [depth_first_search.py](../../algorithms/depth_first_search.py), [same_tree.py](../../algorithms/same_tree.py); solve one graph problem cold (e.g. course schedule / number of islands) |
| 5 (60 min) | Mock OA under time pressure | Pick 2 random medium problems, give yourself 70 min total, no notes, no repo reference |

## Day 2 — Design, DP, and behavioral (6–8 hrs)

| Block | Focus | Do |
|---|---|---|
| 1 (90 min) | OOD / data structure design | Extend [audible_audiobook_chapters.py](../amazon/audible_audiobook_chapters.py): add "get chapter at timestamp" (binary search over sorted chapters), "resume playback position", LRU cache for recently played ([lru_cache.py](../../problem-solving/lru_cache.py)) |
| 2 (60 min) | DP basics | Fibonacci variants, longest common subsequence ([longest_common_subsequence.py](../../problem-solving/longest_common_subsequence.py)), climbing stairs, house robber |
| 3 (90 min) | Second full mock OA | Timed, 2 problems, 70–90 min, then review mistakes |
| 4 (60 min) | Leadership Principles prep | Write out 6–8 STAR stories (Ownership, Bias for Action, Customer Obsession, Deliver Results, Dive Deep, Disagree & Commit) — reused across the Work Style assessment and later onsite rounds |
| 5 (30 min) | Logistics | Confirm OA platform/instructions, allowed languages, quiet environment, scratch paper, re-read the actual assignment email for stated topics |

## Notes specific to this repo

- The existing "Audible-flavored" files in [interview-problems/amazon](../amazon)
  are a strong signal of the real question style: domain dressed up as
  audiobooks/listening data, wrapping a standard algorithm. Practice
  explaining your approach out loud while solving — some OAs include a
  written-rationale box.
- [watch_score.py](../amazon/watch_score.py) currently only tracks the *last*
  index of each series, which is correct for "minimum window containing both
  series once each." If the real prompt allows a true sliding-window /
  shrink-from-left variant (smallest subarray containing at least one of each
  of K values), be ready to code that version too — it's the more commonly
  tested generalization.

## Follow-ups

- [ ] Generate fresh, timed, audiobook-themed mock problems for practice.
- [ ] Paste in the actual assignment/job description to tailor this plan further.
