# Time Scheduling, Estimation & Cron Reliability

Realistic human estimation, calendar architecture, debunked chronobiology myths, timezone/DST engineering, and reliable cron/agent job scheduling. Complements [execution-and-prioritization.md](./execution-and-prioritization.md) and [cross-cutting-ux.md](./cross-cutting-ux.md).

---

## 1. Estimation & Calibration (Outside View Before Deadlines)

- **Planning Fallacy (Buehler et al. 1994):** predictions are dominated by rosy plans (**71%** future plans, **3%** problems, **7%** past experience); only **29.7%** hit "best guess" (`33.9d` predicted vs `55.5d` actual). Bias vanished only when forcing connection to *relevant past outcomes*.
- **Reference Class Forecasting (UK DfT / Oxford Global Projects 2020/2021, 2,522 builds):** require **`n ≥ 20`** comparable past projects; apply uplift to **base estimate only** (never double-count over contingency!).
  - **IT schedule overrun (`n=36`, only class ≥20):** Mean **`+78–83%`**, **`RCF50 = +51%`**, **`RCF80 = +140–157%`** (~**2.4–2.6×** base estimate for an 80% reliable software deadline!).
  - Emit **`P50` target / `P80` committed** ranges — never bare single-point deadlines for multi-step work.
  - *Critique (Love & Ahiaga-Dagbui 2018):* RCF is an outside-view floor/sanity bound, not a substitute for bottom-up risk analysis on unique first-of-a-kind work.
- **Pooled buffers > padding every subtask:** individual task padding triggers Parkinson's/Student Syndrome and hides earliness (Goldratt CCPM). **Keep buffer pooling; discard Goldratt's arbitrary 50%-cut rule** (Trietsch 2010: 0/9 projects finished on time under 50% cut!). Calibrate via historical `actual/estimated`, SSQ of spreads, or **+20–30%** daily block cushion.
- **PERT 3-point (`(O+4M+P)/6`) limits:** use to elicit asymmetric spread, **not** as an exact probability (real tasks are lognormal with `cv > 0.66` in 80% of cases; PERT averages 40% mean / 549% variance error, Keefer & Bodily).

---

## 2. Human Calendar Architecture & Energy (Myth-Free)

| Role / Work Mode | Canonical Structure | Rules & Myth Corrections |
|---|---|---|
| **Maker** (coding, writing, design) | Protected contiguous blocks (**≥ half-day**, ~3–4 h deep cap/day) | Cluster meetings as office hours at day edges (*Paul Graham 2009: 1 stray meeting blows an afternoon*). |
| **Manager** (decisions, 1:1s, triage) | Slotted 30–60 min grid | Batch meetings; never split a maker's peak block. |
| **Predictable knowledge work** | Day-level **time blocking** + mid-day re-blocking | Add **+20–30%** block cushion; redraw remainder on disruption instead of abandoning. Never rigidly block off-work hours. |
| **Routine / inertia start** | **Timeboxing / Pomodoro** (`24/6` or `12/3`) | Biwer 2023 (`N=87`): less fatigue for routine student study. **Not for deep debugging/flow/ADHD** (resets 20–40 min ramp). |
| **High-interrupt ops / on-call / caregiving** | **Theme windows + priority queue** | **Not for rigid hour-by-hour grids** (cascading failure/guilt!). |

- **Debunked myths:**
  - **90-min ultradian brain clock (Kleitman BRAC):** solid in *sleep* (~96 min), **NO waking 90-min cognitive periodicity** (Neubauer & Freudenthaler 1995, `N=60`, 9h every 10m). Treat 60–120 min as a loose ceiling, not biology.
  - **Micro-breaks (`≤10 min`, Albulescu 2022 *PLOS ONE*, `N=2,335`):** boost vigor (`d=.36`) & cut fatigue (`d=.35`), **NOT heavy-cognitive performance (`d=−.09`, `p=.54`)**! Take **`>10-min` recovery breaks** after heavy cognitive blocks.
  - **Chronotypes:** evening types face chronic social jetlag (Roenneberg 2012: 69% ≥1h SJL); synchrony helps **older adults (83%)** & strong evening types more than average young adults (45%, 2025 PRISMA). Never enforce universal 08:00 deep work.
  - **Tight deadlines / Parkinson's Law:** satire, not physics; high time pressure harms creativity for 1–2 days afterward (Amabile et al. 2002 HBR).
  - **Meta-analysis nuance (Aeon 2021 *PLOS ONE*, `N=53,957`):** time management boosts **well-being (`r=.31`) > job performance (`r=.19` trim-and-fill)**; conscientiousness `r=.45`.

---

## 3. Capacity, Slack & Operational Toil

- **Cap planned utilization at `≤70–80%`** (Kingman's curve: `80%→4×`, `90%→9×`, `95%→19×` wait; leave 20–30% slack for variance & unplanned work).
- **Google SRE toil cap:** **`≤50%`** manual/repetitive toil (`~33%` avg; 6-person rotation floor = 33%, 8-person = 25%).
- **Paging budget:** **`≤2` distinct incidents per 12-h on-call shift**; `<50%` alert accuracy = broken; `>10%` FP = review/fix. Route: Page (urgent human action now) / Ticket (days) / Log.

---

## 4. Timezone, DST & Calendar Data Engineering

| Concept | Canonical Storage | Never Do |
|---|---|---|
| Past event / log / job run | **UTC instant** (RFC 3339 / `Temporal.Instant`) | Local time w/o offset |
| Future human/local recurring meeting | **Local wall-clock + IANA TZID** (`Europe/Paris`) or **RFC 9557** + `RRULE` (RFC 5545) | Static `EST`/`UTC-5` or UTC-only (drifts on DST/law change!) |
| Date only (birthday, invoice, deadline day) | **Plain date** `YYYY-MM-DD` | `YYYY-MM-DDT00:00:00Z` (shifts day in `UTC-5`!) |
| DST duration math | Calendar (`+1 day` keeps local wall) vs clock (`+2 h` = 7,200 s) | `+86,400 s` for recurring local meetings |
| Workweeks & weekends | **Unicode CLDR `weekData`** (`firstDay`, `weekendStart/End`) | Hardcoding Mon–Fri / Sat–Sun globally |

- **DST disambiguation (explicit policy required!):**
  - **Spring-forward gap** (`02:30` skipped): `compatible`/`later`, `earlier`, `reject`, or RFC 5545 (ignore nonexistent recurrence).
  - **Fall-back fold** (`01:30` twice): `earlier`, `later`, or `reject`.
- **IANA `tzdb` (RFC 6557):** updates **~20×/year** — update container `tzdata` regularly! Never use inverted POSIX `Etc/GMT+5`.

---

## 5. Automated / Cron / Agent Job Scheduling

- **No `:00` / `@daily` thundering herds:** add jitter or deterministic per-host hash offset (`runwisp` 2026: 63% of 20k crons fire at `:00`; GitHub Actions `00:00–06:59 UTC` averaged **103 min late**). `systemd`: pair `RandomizedDelaySec=` + `FixedRandomDelay=true` + **`AccuracySec=1us`** (default 1 min coalesces timers!; note large delays reset on reboot!).
- **Retries:** capped exponential backoff + **Full Jitter** `random(0, min(cap, base × 2^attempt))` + retry budget (Brooker/AWS). Never un-jittered retries.
- **Overlap policy (never assume `Allow` is safe):** shared state/billing/ETL → **`Forbid` (K8s) / `Skip` (Temporal)** + **`activeDeadlineSeconds`**. Latest-wins refresh → `Replace` / `CancelOther`. Zero-drop sequence → `BufferOne` (keeps *oldest*!) / bounded `BufferAll`.
- **Missed runs:** set explicit `startingDeadlineSeconds ≥ 10` (K8s) / tight `catchupWindow` (Temporal default = **1 year!**). Always require **idempotency keys** (at-least-once delivery!). **K8s caveat (`#57940`, Oct 2026):** `>100` missed schedules logs warning *and still starts 1 most-recent Job* — test your version!
- **Cron TZ & DST:** default **`Etc/UTC`** for backend jobs; local IANA `timeZone` *only* for human-facing schedules — **avoid `01:00–03:59` local** (`robfig/cron` in K8s **fires TWICE on fall-back**!). Reject `CRON_TZ=`/`TZ=` inside K8s `.spec.schedule`.
- **Dead-man's switch (catches silent skips/hangs/exit-0-empty):** ping external monitor (`/start`, `/fail`, success after commit) + check output freshness. **Size `grace ≥ max_jitter + max_runtime + buffer`.**

---

## 6. Deterministic Checks

- Human plans: `utilization ≤ 0.80` (`WARN >0.80`, `ERROR ≥0.90`); `toil ≤ 0.50`; ranges (`P50`/`P80`) on multi-step deadlines; no stray `<4h`-gap meeting inside maker half-day; `>10 min` recovery break after deep cognitive block.
- Timezone/DST tests: ban static `EST`/`PST`/`GMT+5` in configs; test (a) spring-forward gap, (b) fall-back fold (**exactly 1** daily run!), (c) `+1 day` across DST keeps wall time, (d) `+2h` = `7,200s`, (e) `YYYY-MM-DD` round-trip in `UTC-12` & `UTC+14`.
- Cron lint: flag `^0 ` / `@daily` without jitter; require `.spec.timeZone`, `concurrencyPolicy != Allow` (or justified), `activeDeadlineSeconds`, `startingDeadlineSeconds ≥ 10`, idempotency key, `grace ≥ jitter + runtime + margin`.
