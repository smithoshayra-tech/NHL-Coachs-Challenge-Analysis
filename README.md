# NHL Coach's Challenge: a business analyst case study

**[▶ Open the live dashboard](https://smithoshayra-tech.github.io/NHL-Coachs-Challenge-Analysis/dashboard/)** &nbsp;|&nbsp; **[📊 View the slides](docs/coach_challenge_ba_deck.pdf)** &nbsp;|&nbsp; [Download PowerPoint](docs/coach_challenge_ba_deck.pptx) &nbsp;|&nbsp; [Requirements](docs/requirements.md) &nbsp;|&nbsp; [Traceability matrix](docs/traceability_matrix.md)

Independent portfolio project by Sharon Smith. Not affiliated with or endorsed by the NHL.

**Question:** how could a video review be captured once, checked against Rule 38, and reported without cleanup?

| 1,300 | 68% | 70 of 385 | 247 |
|:---:|:---:|:---:|:---:|
| reviews, 2021-22 to 22 Dec 2026 | coach challenges that succeeded | failed challenges followed by a goal against in the penalty window | review codes found only in a secondary field |

![Success by challenge type](images/01_success_by_type.png)
![Cost of a failed challenge](images/03_cost_of_failure.png)

## What is here
| Deliverable | File |
|---|---|
| Requirements and stakeholder questions | [docs/requirements.md](docs/requirements.md) |
| Traceability matrix (requirement, rule, design, test) | [View](docs/traceability_matrix.md), [Excel](docs/traceability_matrix.xlsx) |
| Slide deck | [View PDF](docs/coach_challenge_ba_deck.pdf), [PowerPoint](docs/coach_challenge_ba_deck.pptx) |
| Findings, data quality and limits | [docs/findings.md](docs/findings.md) |
| Data dictionary and cleaning log | [docs/data_dictionary.md](docs/data_dictionary.md), [data/cleaning_log.csv](data/cleaning_log.csv) |
| Working prototype | [Live dashboard](https://smithoshayra-tech.github.io/NHL-Coachs-Challenge-Analysis/dashboard/) |

## Process: current and proposed
![As-is](images/05_process_as_is.png)
![To-be](images/06_process_to_be.png)

## A data quality trap
![Hidden codes](images/04_data_quality.png)

## Prototype
[![Entry checks](images/07_prototype_log.png)](https://smithoshayra-tech.github.io/NHL-Coachs-Challenge-Analysis/dashboard/)
[![Reporting](images/08_prototype_history.png)](https://smithoshayra-tech.github.io/NHL-Coachs-Challenge-Analysis/dashboard/)

## Run it again
```
git clone https://github.com/sportsdataverse/fastRhockey-nhl-data
python src/pipeline.py fastRhockey-nhl-data/nhl/pbp/parquet
python src/charts.py && python src/build_dashboard.py
node --test tests/test_rules.js
python tests/test_data.py
python tests/test_ui.py      # needs playwright
python src/build_docs.py     # needs openpyxl
node src/build_deck.js       # needs pptxgenjs
```
Needs pandas, pyarrow and matplotlib. The source data updates, so later runs can give different counts.

## Cleaning steps
Keep stoppage events with a review code in either reason field, decode initiator and type, remove duplicates by game, second and code, join the unsuccessful-challenge penalty and any goal at the same second, then check opponent goals in the penalty window. Row counts for each step are in the cleaning log.

## AI use
I built this with an AI assistant (Claude), which drafted the code, charts and documents. Test results come from running the code. The limits of what has been verified are listed in the findings.

## Data and licence
Play-by-play data from [SportsDataverse fastRhockey-nhl-data](https://github.com/sportsdataverse/fastRhockey-nhl-data), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The data was filtered and new fields were derived. Rules are cited from the NHL Official Rules 2026-27.
