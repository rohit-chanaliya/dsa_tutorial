# Interview Prep Tracker — DSA + System Design

> **Single source of truth** for DSA progress tracking across sessions (Office + Home).  
> **Target:** Strong Product Startups / Mid-Size Companies / MNCs (Python, no AI autocomplete during practice)  
> **Daily Time:** 1 – 1.5 hrs/day (Office light reading + Home deep focus)  
> **Role / Experience Level:** SDE-1 & Early SDE-2  
> **Target Timeline:** **8 months** *(Jan–Aug 2027 · full interview push: **Jul–Aug 2027**)*  
> **Master 8-Month Plan (incl. CityPulse & CS Core):** `../plan/01-roadmap-8months.md`  
> **Current Phase:** **Phase 1 (Month 1 — Jan 2027)** — ~70% DSA / ~20% System Design Fundamentals / ~10% CityPulse reading  
> **Last Updated:** 2026-12-31

---

## Overall Snapshot

| Track | Completed | In Progress | Total Core Topics | Interview Readiness |
| :--- | :---: | :---: | :---: | :--- |
| **DSA (Python)** | 5 | 1 | 17 | ~29% *(Foundation stage)* |
| **System Design — Fundamentals** | 0 | 0 | 8 | 0% *(Not started)* |
| **System Design — LLD (Machine Coding)** | 0 | 0 | 8 | 0% *(Not started)* |
| **System Design — HLD (Architecture)** | 0 | 0 | 10 | 0% *(Not started)* |

*(Readiness is based on **verified practice + review**, not just reading.)*

---

## Current Focus: 5-Day Revision (before Arrays)

**Why:** Day 1–5 topics were done back-to-back with no revision, and Rohit feels he is forgetting and mixing them up. No new topics until this is done.  
**Rules:** 30–40 min/day, blank file, don't open old solutions. Try 15 min; if stuck, look, then rewrite it the next day.

| Rev Day | Status | Write without looking | File | Solo / Needed help |
| :---: | :---: | :--- | :--- | :--- |
| 1 | `[ ]` | `count_digits`, `reverse_number` | `revision/day1_digits.py` | |
| 2 | `[ ]` | `factorial`, `reverse_array` | `revision/day2_recursion.py` | |
| 3 | `[ ]` | `count_frequencies`, LC 242 | `revision/day3_hashing.py` | |
| 4 | `[ ]` | LC 125, `selection_sort` | `revision/day4_pointers_and_selection.py` | |
| 5 | `[ ]` | `merge`, then `merge_sort` if possible | `revision/day5_merge_sort.py` | |

---

## 1. DSA Track (Striver A2Z + Startup Patterns)

Legend: `[x]` Done | `[~]` In Progress | `[ ]` Upcoming | `[R]` Needs Revision

| # | Status | Module / Topic | Striver Step | Key Deliverable / Proof | Notes |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | `[x]` | Python Reset, Complexity & Digit Extraction (`day01`) | 1.1, 1.2, 1.4 | Practice + LC 1295 | Done |
| 2 | `[x]` | Basic Math: Reverse, Armstrong, Palindrome (`day02`) | 1.4 | Practice + LC 9 (half-reverse) | Done |
| 3 | `[x]` | Recursion Basics: Sum, Factorial, Fibonacci (`day03`) | 1.5 | Practice + LC 509 (recursive, O(2^N) as asked) | Done; O(N)/O(1) optimization review pending (latest by DP, #16) |
| 4 | `[x]` | Recursion + Two Pointers (`day03b`) | 1.5 | Reverse array, Palindrome, **LC 125 (8/8 local PASS + LC submitted, O(N)/O(1))** | Guided on `isalnum()` + inner bounds — revisit later to verify solo |
| 5 | `[x]` | Hashing (`dict`, `set`, `Counter`) & Frequency (`day04`) | 1.6 | Q1 (4/4 solo), Q2 (5/5 guided), **LC 242 (7/7 local + LC submitted, O(N)/O(1))** | Revisit Q2 solo later |
| 6 | `[~]` | Sorting Basics & Custom Comparators (`day05`) | 2.1, 2.2 | Selection (**6/6 PASS, O(N²)/O(1)**) + Custom `sort(key=...)` (**6/6 PASS**) + LC 912 (Merge Sort) | Q1 & Q2 done (`02_practice_questions.py` 12/12 PASS; Q2 guided on `(-freq[x], x)`, T/S to confirm); **LC 912 7/7 local PASS + LC submitted (guided)**; Q2 T/S + solo revisit pending |
| 7 | `[ ]` | Arrays (Easy → Medium) + Prefix Sum / Kadane | 3 | 2Sum, Subarray Sum K, Rotate, Kadane | High startup frequency |
| 8 | `[ ]` | Two Pointers & Sliding Window | 10 | Variable + fixed window patterns | High startup frequency |
| 9 | `[ ]` | Binary Search (1D + Search on Answer) | 4 | Classic BS + Lower/Upper bound + 2 answer BS | |
| 10 | `[ ]` | Strings (Patterns, Anagrams, Palindromes) | 5 | Manipulation + Hash + Window combos | |
| 11 | `[ ]` | Linked List (Reverse, Cycle, Merge, LRU link) | 6 | Fast/slow pointers + dummy node | Useful for LLD LRU too |
| 12 | `[ ]` | Stack, Queue & Monotonic Stack | 9 | Valid parens, Next Greater, Sliding Max | |
| 13 | `[ ]` | Binary Trees & BST (DFS/BFS, Views, LCA) | 13, 14 | Traversals + recursion confidence | |
| 14 | `[ ]` | Heaps / Priority Queue & Greedy | 11, 12 | Top-K, Merge K, Intervals | High startup frequency |
| 15 | `[ ]` | Graphs (BFS, DFS, Topo Sort, Dijkstra) | 15 | Grid BFS/DFS + Cycle + Shortest Path | |
| 16 | `[ ]` | Dynamic Programming (1D, 2D, Knapsack, LIS) | 16 | Memoization → Tabulation core patterns | |
| 17 | `[ ]` | Backtracking & Bit Manipulation (basics) | 7, 8 | Subsets, Permutations, XOR tricks | |

---

## 2. System Design Track

### Part A — Fundamentals (Start Now: Light Weekend / 20 min Reading)

| # | Status | Topic | What You Must Be Able to Explain |
| :---: | :---: | :--- | :--- |
| 1 | `[ ]` | Client–Server, HTTP/HTTPS, REST vs gRPC | Request lifecycle, status codes, idempotency, pagination |
| 2 | `[ ]` | Latency, Throughput, Availability & SLA/SLO | Back-of-the-envelope math (QPS, storage, bandwidth) |
| 3 | `[ ]` | Load Balancing & Reverse Proxy | L4 vs L7, health checks, round-robin / consistent hashing |
| 4 | `[ ]` | SQL vs NoSQL & Indexing | B-Tree indexes, ACID, when to pick Postgres vs DynamoDB/Mongo/Redis |
| 5 | `[ ]` | Caching Strategies | Cache-aside, write-through, TTL, eviction (LRU/LFU), thundering herd |
| 6 | `[ ]` | Database Scaling | Replication, read replicas, partitioning/sharding, hot shards |
| 7 | `[ ]` | Async Processing & Message Queues | Kafka/RabbitMQ/SQS, pub-sub vs queue, retries, DLQ, idempotent consumers |
| 8 | `[ ]` | Reliability Basics | Rate limiting, circuit breaker, timeouts, retries with backoff, CAP theorem |

### Part B — LLD / Machine Coding (Startups Love This!)

| # | Status | Topic / Problem | Core Focus |
| :---: | :---: | :--- | :--- |
| 1 | `[ ]` | OOP, SOLID & Clean Design Principles | Cohesion, coupling, composition over inheritance, Python `abc` / `dataclass` |
| 2 | `[ ]` | Key Design Patterns | Strategy, Factory, Observer, Singleton, Decorator |
| 3 | `[ ]` | Parking Lot | Entities, spot allocation strategy, pricing, concurrency basics |
| 4 | `[ ]` | LRU Cache | `dict` + Doubly Linked List (`O(1)` get/put) — bridges DSA & LLD |
| 5 | `[ ]` | Rate Limiter | Token Bucket / Sliding Window (in-memory + distributed view) |
| 6 | `[ ]` | Splitwise / Expense Manager | Balance sheet graph, split strategies, simplification |
| 7 | `[ ]` | Notification / Alert System | Multi-channel (Email/SMS/Push), Strategy + Observer, retries |
| 8 | `[ ]` | BookMyShow / Seat Booking | Locking, race conditions, double-booking prevention |

### Part C — HLD (Classic Interview Designs)

| # | Status | System | Key Concept Tested |
| :---: | :---: | :--- | :--- |
| 1 | `[ ]` | URL Shortener (TinyURL) | Base62, DB schema, read-heavy caching, redirection |
| 2 | `[ ]` | Distributed Rate Limiter | Redis atomic ops, Lua/sliding window, API gateway |
| 3 | `[ ]` | Notification System | Queues, fan-out, retries, user preferences, rate limits |
| 4 | `[ ]` | News Feed / Timeline (Twitter/IG) | Pull vs Push fan-out, celebrity problem, cursor pagination |
| 5 | `[ ]` | Chat System (WhatsApp/Slack) | WebSockets, presence, message ordering, read receipts |
| 6 | `[ ]` | File Storage (Google Drive / S3-like) | Chunking, metadata vs blob storage, presigned URLs |
| 7 | `[ ]` | Search Autocomplete (Typeahead) | Trie/prefix index, pre-aggregation, caching |
| 8 | `[ ]` | Food Delivery / Ride Hailing (Uber/Zomato) | Geo-indexing (QuadTree/Geohash), matching, state machine |
| 9 | `[ ]` | Distributed Job Scheduler / Task Queue | Cron, leases, idempotency, retries, dead-letter queues |
| 10 | `[ ]` | Logging / Metrics / Analytics Pipeline | Write-heavy ingestion, batching, time-series DB |

---

## 3. 8-Month Execution Plan (Jan–Aug 2027 · 8–11 hrs/week)

*(Synced with `../plan/01-roadmap-8months.md` — CityPulse `server/` runs in parallel!)*

| Month | Phase & Split (DSA/SD/Project) | DSA Focus | System Design & CS Core Focus | Milestone Check |
| :--- | :--- | :--- | :--- | :--- |
| **Month 1 (Jan)** | Foundation (70 / 20 / 10) | Sorting (`day05`), Arrays, Strings | Fundamentals #1–#4 (HTTP/REST, Math, LB, SQL/NoSQL & Indexing) | Arrays/Hash/Strings Easy–Med solid |
| **Month 2 (Feb)** | Linear Patterns (65 / 20 / 15) | Two Pointers, Sliding Window, Binary Search | Fundamentals #5–#8 (Caching, Sharding, Queues, CAP) | Linear DSA + SD fundamentals 8/8 done |
| **Month 3 (Mar)** | Structures + LLD (55 / 25 / 20) | Linked List, Stack/Queue & Monotonic, Trees intro | LLD #1–#3 (OOP/SOLID, Patterns, Parking Lot) | Clean OOP LLD from scratch |
| **Month 4 (Apr)** | Trees/Heaps + HLD (50 / 30 / 20) | Trees/BST, Heaps/PQ, Greedy & Intervals | LLD #4–#6 (LRU, RL, Splitwise) + HLD #1–#2 (TinyURL, RL) | Strong Tree/Heap intuition + 2 HLD |
| **Month 5 (May)** | Graphs + Systems (45 / 35 / 20) | Graphs (BFS/DFS/Topo/Dijkstra/UF basics) | LLD #7–#8 (Notification, BookMyShow) + HLD #3–#5 | Core Graphs + 5 HLD systems |
| **Month 6 (Jun)** | DP + CS/DB Core (45 / 35 / 20) | DP (1D/2D/Knapsack/LIS), Backtracking, Bits | HLD #6–#8 + DBMS/OS/Net/Go Internals | Full syllabus touched once + Resume v2 |
| **Month 7 (Jul)** | Revision + Warm-ups (40 / 40 / 20) | Timed core ~110–120 problems + weak list | HLD #9–#10 + 2 LLD + 2 HLD timed mocks | 10–15 warm-up applications & calibration |
| **Month 8 (Aug)** | MNC / Target Push (35 / 35 / 30) | Daily timed mixed Mediums + missed Qs | Timed HLD (45m) + LLD (60m) + CityPulse deep dive | Active MNC / product interview loops |

> **SDE-2 Reality Check:** Apart from DSA + LLD + HLD, keep 1–2 real work/personal project deep-dives ready (architecture, trade-offs, bottlenecks, failures, metrics) — interviewers almost always ask this.

---

## 4. Definition of "Interview Ready"

You can call prep **interview level** when all 4 hold true:
- [ ] **DSA:** Can solve unseen **Easy in ≤ 15 min** and **Medium in ≤ 35 min** in clean Python without autocomplete, dry-run edge cases, and state optimal Time/Space complexity.
- [ ] **LLD:** Can design & code a clean, extensible machine-coding problem in **60–75 min** with proper classes, interfaces, edge cases, and runnable demo/tests.
- [ ] **HLD:** Can drive a **45 min** whiteboard discussion: Requirements → Capacity Math → API & Schema → Architecture → Deep Dive/Bottlenecks → Trade-offs.
- [ ] **Mocks:** Completed at least **3 timed DSA mocks**, **2 LLD mocks**, and **2 HLD mocks** with honest feedback.

---

## 5. Progress Log

| Date | Track | What Was Done | Next Step |
| :--- | :--- | :--- | :--- |
| 2026-12-29 | Setup | Created `AGENTS.md` (persistent workspace memory) and `PROGRESS.md` tracker synced with `day01`–`day03b`. | Finish LC 125 (`day03b`), start Day 4 Hashing, and do 1st System Design fundamentals session (Client–Server / HTTP / REST) on the weekend. |
| 2026-12-29 | Planning | Locked target: **SDE-1 & SDE-2**, timeline **5–6 months** (target ready: May–June 2027). Added 6-month execution plan to `PROGRESS.md`. | Finish `day03b` (`LC 125`) → Day 4 Hashing + SD Fundamental #1 on weekend. |
| 2026-12-29 | DSA (`day03b`) | Solved **LC 125 (Valid Palindrome)** with two pointers — 8/8 local tests PASS, O(N) time, O(1) extra space. Note: needed explanation on `isalnum()` & inner `left < right` guard; worth revisiting solo once. | Submit LC 125 on LeetCode, confirm T/S complexity, then start **Day 4 (Hashing)** + SD Fundamental #1 on weekend. |
| 2026-12-29 | DSA (`day04`) | Created `day04_hashing/` (`01_concept.md`, `02_practice_questions.py`, `03_leetcode_242.py`). | Complete Day 4 Hashing practice + LC 242 at home, submit LC 125, and start SD Fundamental #1 on weekend. |
| 2026-12-30 | DSA (`day04`) | Rebuilt Hashing concept (Brute → Array Hashing → Dict). Q1 `count_frequencies` **4/4 PASS solo**. Q2 `highest_lowest_freq` **5/5 PASS** (fixed unpacking/init/indentation/tie-breaker/return — revisit solo later). | Solve **LC 242 (Valid Anagram)** solo from Brute → Better → Optimized, then state T/S complexity. |
| 2026-12-30 | DSA (`day04`) | Rohit solved & self-fixed **LC 242 (Valid Anagram)** — **7/7 local PASS**. Code review caught hidden **$O(N^2)$** bug (`t[y] not in s` instead of `t[y] not in freq`). | Fix `not in s` → `freq.get(ch, 0) == 0`, state T/S complexity, submit LC 242 on LeetCode to close Day 4. |
| 2026-12-30 | DSA (`day04`) | Confirmed **LC 242 (Valid Anagram)** submitted/solved on LeetCode. **Day 4 fully wrapped up** (`~29%` DSA core topics). | Optional 10-min `set` warm-up: **LC 217 (Contains Duplicate)**. Next module: **Day 5 — Sorting Basics & Custom Comparators**. |
| 2026-12-30 | DSA (`day05`) | Scaffolded `day05_sorting/` (`01_concept.md`, `02_practice_questions.py`, `03_leetcode_912.py`). | Read Day 5 concept (Brute → Bottleneck → Merge/Quick → Timsort/`sort(key=...)`), solve Q1 + Q2 + LC 912. |
| 2026-12-30 | Planning | Extended target timeline to **8 months (Jan–Aug 2027)** for **MNC / strong product companies**; organized parent `interview_prep/plan/` with Office vs Home split & CityPulse Go track. | Read Day 5 concept at office, solve Q1 + Q2 + LC 912 at home, start SD Fundamental #1 on weekend. |
| 2026-12-31 | DSA (`day05`) | Solved **Q1 `selection_sort`** (**6/6 local PASS**), verified **O(N²) time / O(1) space**, and explained why it stays slow even on sorted input (inner loop always scans all remaining elements). Fixed swap-inside-loop & `print` vs `return` bugs; understood `range(n-1)` vs `range(i+1, n)`. | Next (one step at a time): Bubble/Insertion intuition, Q2 `sort_by_freq_then_val`, or Merge Sort (`LC 912`). |
| 2026-12-31 | DSA (`day05`) | Solved **Q2 `sort_by_freq_then_val`** (**6/6 local PASS**; `02_practice_questions.py` **12/12 PASS**). Wrote `freq` dict loop solo; guided on `sorted(..., key=...)` tuple `(-freq[x], x)` (sticky-note mental model). Revisit Q1/Q2 solo later & confirm Q2 T/S. | Next: **Merge Sort (`LC 912`)** from scratch (step-by-step visual, no dump), then quick Bubble/Insertion intuition. |
| 2026-12-31 | DSA (review) | Repo scan: Day 1–4 all local tests PASS. Rohit confirmed **LC 125 submitted on LeetCode**. LC 509 recursive solution matches the task as set; optimization was a later review step. | **LC 912**: start with the merge step (two sorted lists → one). |
| 2026-12-31 | DSA (`day05`) | Wrote the **merge step** of LC 912 (two sorted lists → one); tests PASS. Main loop mostly solo (fixed `.add` → `append` and reversed comparison); guided on leftover loops (`j < len(right)`). Found sorting confusing, so keep steps small. | Split step: halve the array + recursion, then combine into LC 912. Revisit merge solo. |
| 2026-12-31 | DSA (`day05`) | **Merge Sort working** (`merge` + `merge_sort`): all 7 LC 912 cases + N=50,000 PASS when run separately. Split slicing solo; guided on recursion structure and base case (`return arr`, not `[]`). | Move into `03_leetcode_912.py`, run 7/7, submit on LeetCode, explain T/S. Rewrite solo after 2–3 days. |
| 2026-12-31 | DSA (`day05`) | **LC 912 (Merge Sort) 7/7 local PASS** in `03_leetcode_912.py` (fixed helpers nested inside class). | Confirm LeetCode submission, explain T/S for LC 912 + Q2, solo rewrite after 2–3 days. |
| 2026-12-31 | DSA (`day05`) | Rohit confirmed **LC 912 submitted on LeetCode**. Worked out that 8 elements need 3 halvings (log N levels); O(N log N) / O(N) then explained. | State Q2 T/S, then close Day 5. Solo rewrite of Merge Sort after 2–3 days. |
| 2026-12-31 | Planning | Added a **5-day revision plan** and `revision/` (blank functions + tests); Arrays paused until it is done. | Revision Day 1: `count_digits`, `reverse_number`. Q2 T/S still open. |
