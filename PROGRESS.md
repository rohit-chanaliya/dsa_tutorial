# Interview Prep Tracker — DSA + System Design

> **Single source of truth** for progress tracking across sessions.  
> **Target:** Mid-size / good startup interviews (Python, no AI autocomplete during practice)  
> **Daily Time:** 1 – 1.5 hrs/day  
> **Role / Experience Level:** SDE-1 & SDE-2 *(mid-size / good startups & better companies)*  
> **Target Timeline:** 5–6 months *(target interview-ready: **May–June 2027**)*  
> **Current Phase:** **Phase 1 (Month 1)** — ~80% DSA Foundation + ~20% System Design Fundamentals  
> **Last Updated:** 2026-12-30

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

## 1. DSA Track (Striver A2Z + Startup Patterns)

Legend: `[x]` Done | `[~]` In Progress | `[ ]` Upcoming | `[R]` Needs Revision

| # | Status | Module / Topic | Striver Step | Key Deliverable / Proof | Notes |
| :---: | :---: | :--- | :--- | :--- | :--- |
| 1 | `[x]` | Python Reset, Complexity & Digit Extraction (`day01`) | 1.1, 1.2, 1.4 | Practice + LC 1295 | Done |
| 2 | `[x]` | Basic Math: Reverse, Armstrong, Palindrome (`day02`) | 1.4 | Practice + LC 9 (half-reverse) | Done |
| 3 | `[x]` | Recursion Basics: Sum, Factorial, Fibonacci (`day03`) | 1.5 | Practice + LC 509 | Done |
| 4 | `[x]` | Recursion + Two Pointers (`day03b`) | 1.5 | Reverse array, Palindrome, **LC 125 (8/8 local PASS, O(N)/O(1))** | Submit on LeetCode; guided on `isalnum()` + inner bounds — revisit later to verify solo |
| 5 | `[x]` | Hashing (`dict`, `set`, `Counter`) & Frequency (`day04`) | 1.6 | Q1 (4/4 solo), Q2 (5/5 guided), **LC 242 (7/7 local + LC submitted, O(N)/O(1))** | Revisit Q2 solo later; confirm LC 125 submitted on LeetCode |
| 6 | `[~]` | Sorting Basics & Custom Comparators (`day05`) | 2.1, 2.2 | Selection + Custom `sort(key=...)` + LC 912 (Merge Sort) | Files created — start concept & practice |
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

## 3. 6-Month Execution Plan (1–1.5 hrs/day ≈ 8–10 hrs/week)

| Month | Phase & Split | DSA Focus | System Design Focus (LLD + HLD) | Milestone Check |
| :--- | :--- | :--- | :--- | :--- |
| **Month 1 (Jan)** | Phase 1 (80 / 20) | `day03b` (LC 125), Hashing, Sorting, Arrays, Strings | Fundamentals #1–#4 (HTTP/REST, Math, LB, SQL/NoSQL & Indexing) | Comfortable with Arrays/Hash/Strings Easy–Med |
| **Month 2 (Feb)** | Phase 1→2 (75 / 25) | Two Pointers, Sliding Window, Binary Search, LL, Stack/Queue | Fundamentals #5–#8 (Caching, Sharding, Queues, CAP) + LLD #1 (OOP/SOLID) | All linear DSA patterns + SD building blocks solid |
| **Month 3 (Mar)** | Phase 2 (60 / 40) | Binary Trees, BST, Heaps/PQ, Greedy | LLD #2–#6 (Patterns, Parking Lot, LRU, Rate Limiter, Splitwise) | Can code clean OOP LLD from scratch |
| **Month 4 (Apr)** | Phase 2 (60 / 40) | Graphs (BFS/DFS/Topo/Dijkstra), DP Part 1 | LLD #7–#8 (Notification, BookMyShow) + HLD #1–#4 (TinyURL, RL, Notif, Feed) | Core SDE-2 LLD done + 4 HLD systems practiced |
| **Month 5 (May)** | Phase 2→3 (50 / 50) | DP Part 2, Backtracking/Bits, Weak-Pattern Revision | HLD #5–#10 (Chat, Drive, Typeahead, Uber, Scheduler, Metrics) | Full syllabus covered once + revision list |
| **Month 6 (Jun)** | Phase 3 (Mocks) | Timed mixed Mediums + weak spot drills | Timed LLD (60–75m) + HLD (45m) + project architecture deep dive | Interview ready for SDE-1 & SDE-2 |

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
