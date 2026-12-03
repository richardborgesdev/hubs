# Timeline
Where my study time on GitHub went, from the first commit in 2019 until now, side by side with my career.

![Active days per area and quarter, with career phases and milestones](timeline.svg)

Each column is a quarter. Its height is the number of **active days**: days with at least one personal commit in that area. Hover a column, a career phase or a milestone (open the SVG) to see the numbers.

## Reading
- **2019–2020 · Web foundations.** freeCodeCamp's back end projects, then its front end curriculum and the AceleraDev Vue program. 2020 is still the busiest year, almost all web.
- **2021–2023 · Mobile.** Dart and Flutter take over from 2021-Q2 and stay for almost three years. Algorithms show up in 2021 with Code Wars.
- **2024–2025 · Back to web.** Vue 2 and 3 (Cod3r), then React (Academind). English starts in 2024-11, together with the move to specialist.
- **2025-Q4 onwards · Breadth.** After the move to architect, study spreads out: frontend architecture, Staff engineering, system design, AI, cloud and algorithms, while web keeps going.

## Active days per year
A day with commits in two areas counts in both, so a row's total can be higher than the days of the year with commits.

<!-- by-year:start -->
| Year | Web | Mobile | Backend | Algorithms | AI | English | Architecture & career | Other | Total |
|---|---|---|---|---|---|---|---|---|---|
| 2019 | 110 | · | 81 | 1 | · | · | · | · | 192 |
| 2020 | 286 | · | · | 3 | · | · | · | · | 289 |
| 2021 | 67 | 206 | · | 43 | · | · | · | 1 | 317 |
| 2022 | · | 217 | · | · | · | · | · | · | 217 |
| 2023 | 14 | 198 | · | · | · | · | · | · | 212 |
| 2024 | 216 | 7 | · | · | · | 1 | · | 1 | 225 |
| 2025 | 159 | · | · | · | · | 39 | 6 | 1 | 205 |
| 2026 | 59 | 1 | 1 | 9 | 47 | 4 | 49 | 19 | 189 |
<!-- by-year:end -->

## Milestones
<!-- milestones:start -->
| # | When | Milestone |
|---|---|---|
| 1 | 2019-04 | freeCodeCamp: APIs and Microservices (Express, MongoDB, information security) |
| 2 | 2019-08 | Vue workshop at Codecon |
| 3 | 2019-09 | freeCodeCamp: front end curriculum (until 2021-03) |
| 4 | 2019-09 | AceleraDev Vue + Java (Codenation) |
| 5 | 2020-03 | Code Wars (until 2021-04); volunteer mentor at Codenation (2020-03 to 2020-06) |
| 6 | 2020-07 | GitHub profile (`richardborgesdev`) |
| 7 | 2021-04 | `study-hub` starts: Dart language tour, Vue and Node.js (Erick Wendel) |
| 8 | 2021-11 | Aprenda Flutter (Cod3r) (until 2023-11) |
| 9 | 2023-11 | JavaScript and React Native (Cod3r) |
| 10 | 2024-01 | Vue 2 and Vue 3 (Cod3r) (until 2024-10) |
| 11 | 2024-10 | React (Academind) (until 2025-08) |
| 12 | 2024-11 | English: Busuu A1 to B2 and Duolingo (`english-hub`) |
| 13 | 2025-09 | Portfolio |
| 14 | 2025-11 | From Senior to Staff+ (LinuxTips) and frontend architecture |
| 15 | 2025-12 | Cloud with a frontend focus |
| 16 | 2026-01 | DSA, LeetCode and interview practice |
| 17 | 2026-03 | Claude Code 101 and Claude Code in Action (Anthropic) |
| 18 | 2026-04 | Contabilidade essencial (accounting) |
| 19 | 2026-07 | Understanding TypeScript (Academind) |
| 20 | 2026-11 | `hubs` starts: System Design (LinuxTips), Mastra, Notion Academy |
<!-- milestones:end -->

Before GitHub: postgraduate degree in Web Technologies and Innovation (Senac, 2016–2018) and BSc in Computer Science (UDESC, 2009–2013).

## Method
- **Source:** every branch and tag of my 65 personal repositories (all archived except `hubs`, `portfolio` and my profile), merges left out, only commits authored by me.
- **No double counting:** hubs imported into this repository with `git subtree` are counted once, in their original repository.
- **Area:** the area of the repository; in `hubs` and the old `study-hub`, the top-level folder each commit touched.
- **Not study:** the profile and portfolio repositories stay out of the columns and appear only as milestones.
- **Partial quarter:** the last quarter only goes up to the day the data was extracted.

## Files
| File | What it is |
|---|---|
| [`data/active-days.csv`](./data/active-days.csv) | One row per day, repository and area, with the number of commits |
| [`data/career.csv`](./data/career.csv) | Career phases drawn on top of the chart |
| [`data/milestones.csv`](./data/milestones.csv) | Courses and events, numbered on the chart |
| [`build.py`](./build.py) | Builds `timeline.svg` and the tables above (Python, standard library only) |

To update: edit the CSVs and run `python3 build.py`. `data/active-days.csv` comes from a private export of the commits (`python3 build.py --from-full <export.csv>`).
