# H-1B and PERM visa sponsors, wages and hiring employers in Python

Python recipes for the US Department of Labor's H-1B (LCA) and PERM green card disclosures, kept by [SpecStream](https://specstream.ai/data/h1b-sponsors?src=gh-h1b-kit), the live web data engine. Each row is one employer, with its certified H-1B and PERM cases, top job titles, occupations and median offered wage, and the DOL source it was read from.

| Dataset | Rows on December 2, 2026 | Page |
|---|---|---|
| Employers with certified H-1B or PERM cases, decided October 1, 2022 to September 30, 2026 | 182,280 | [/data/h1b-sponsors](https://specstream.ai/data/h1b-sponsors) |
| PERM green card sponsors | 87,737 | [/data/h1b-sponsors/tier/perm-green-card-sponsors](https://specstream.ai/data/h1b-sponsors/tier/perm-green-card-sponsors) |
| Sponsors with a median offered wage of $100K or more | 73,610 | [/data/h1b-sponsors/tier/100k-plus-median-wage](https://specstream.ai/data/h1b-sponsors/tier/100k-plus-median-wage) |
| Employers hiring by occupation, state and city, from the same filings | 182,280 | [/data/hiring](https://specstream.ai/data/hiring) |

Each recipe prints its list's live count first, so you see today's number.

## Run

```bash
git clone https://github.com/specstream/h1b-visa-wages-dol-python
cd h1b-visa-wages-dol-python

python recipes/h1b_sponsors.py           # no key, no install
python recipes/perm_green_card.py
python recipes/high_wage_sponsors.py
python recipes/hiring_by_role.py
```

Without a key, each prints the 10 newest rows. Narrow any dataset by place, size, type or date:

```bash
python find_lists.py "sponsors texas"
#     16,281  $   242.81  /data/h1b-sponsors/state/texas
#      8,724  $   167.24  /data/h1b-sponsors/tier/fy2026-active-sponsors/texas
python find_lists.py "data scientists"
#     18,369  $   263.69  /data/hiring/occupation/15-2051-data-scientists
#      4,481  $   124.81  /data/hiring/occupation/15-2051-data-scientists/texas

python recipes/h1b_sponsors.py --list /data/h1b-sponsors/state/texas
python recipes/perm_green_card.py --list /data/h1b-sponsors/tier/perm-green-card-sponsors/texas
python recipes/high_wage_sponsors.py --list /data/h1b-sponsors/tier/100k-plus-median-wage/software-engineers
python recipes/hiring_by_role.py --list /data/hiring/occupation/15-2051-data-scientists/new-york
```

With a key, pull the rows and write a CSV:

```bash
export SPECSTREAM_API_KEY=your_key
python recipes/h1b_sponsors.py --rows --since 2026-09-01 --max-cents 0      # prices them, charges nothing
python recipes/h1b_sponsors.py --rows --since 2026-09-01 --max-cents 500 --csv rows.csv
```

## A weekly feed

```bash
# cron: every Monday at 8
0 8 * * 1  cd /path/to/h1b-visa-wages-dol-python && SPECSTREAM_API_KEY=... python recipes/high_wage_sponsors.py --list /data/h1b-sponsors/tier/100k-plus-median-wage/software-engineers --rows --new-only --max-cents 500 --csv weekly.csv
```

Each run takes only the employers your key has not had, so a recruiter or an immigration practice sees each new sponsor once.

## The rows, in code

```python
from specstream_lists import describe, sample, find_lists, rows, write_csv

describe("/data/h1b-sponsors")                    # rows, columns, period, last update
sample("/data/h1b-sponsors")                      # the 10 newest rows, free
rows("/data/h1b-sponsors", max_cents=0)           # prices the rows waiting, charges nothing
rows("/data/h1b-sponsors", max_cents=500, new_only=True)   # only the rows your key has not had
```

`specstream_lists.py` is one file, standard library only, Python 3.9+. `rows` reads `SPECSTREAM_API_KEY` (Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace)) and never spends more than `max_cents`. A row costs 5¢ the first time your account takes it, and a row it had comes again free. The same file also has `web_search()` and `extract()` for the live web.

## Prices

| | Price |
|---|---|
| Free sample and list search | free, no key |
| Rows by API | 5¢ a row the first time, free after |
| A whole list as CSV or Excel, from its page | 5¢ a row for the first 2,000 rows and 1¢ after |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |
| Free credit on sign-up | $2, which is 2,000 fast searches, no card |
| Fast web search / Extract API | $1 per 1,000 searches / $0.80 per 1,000 pages |

## Links

* Every H-1B list: [specstream.ai/data/h1b-sponsors](https://specstream.ai/data/h1b-sponsors)
* Hiring by role: [specstream.ai/data/hiring](https://specstream.ai/data/hiring)
* For recruiters: [specstream.ai/for/recruiters](https://specstream.ai/for/recruiters)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)

## Related data and plans

* Open samples with DOIs: [UK new companies 2026](https://zenodo.org/records/24810777), [industrial manufacturers in 45 countries](https://zenodo.org/records/24808956) and [chain store locations across 11 countries](https://zenodo.org/records/24814024)
* API reference, quickstarts and the MCP server: [specstream.ai/docs](https://specstream.ai/docs)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT. The data keeps the terms of its official source.
