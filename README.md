# WEF versus RTR models

One town economy, run as two worlds.

## Abstract

**Why.** Firms are moving toward selling everything as a rental or a subscription, the
"you will own nothing" world of a 2016 World Economic Forum essay. This project asks
whether such a world holds together, and how it compares with one where people may own
and repair their own things. It is a question, not a venture: the aim is a thesis
anyone can check and rerun.

**What.** One model town, written in plain Python, run as two worlds. In the WEF world
everything a person needs is rented from a firm. In the RTR (Right to Repair) world the
town is the same, but people may also buy or build a home, build and repair their own
appliances, let homes to others and run side hustles. Every week of every town is
recorded, so every figure can be traced back to a run.

**What we found.** 100 towns of each world were run for up to 60 years. All 100 WEF
towns failed, reaching nine in ten people unhappy between years 15 and 23. None of the
100 RTR towns failed. In both worlds firms' prices only rise. Renters pay those rising
prices, while owners pay only upkeep. The RTR towns still drift slowly the same way.

**When.** The 200 towns the thesis is built from were run on 23 November 2026, and the
thesis is dated the same day.

**The results.** The thesis, *Owning Nothing: Two Model Towns, One Rented and One
Owned*, and every town's charts page and town map are on
[Google Drive](https://drive.google.com/drive/folders/1oLqdc_tVi5_4jhdvBP8aX8E1_38TXKUI)
(see [The thesis](#the-thesis) below). All 200 towns can also be looked at online, in
3D and as charts and maps, with nothing to install: see
[See the towns online](#see-the-towns-online) below. Run the code to make the same
towns yourself.

**The question** (Jason, 12 November 2026): if companies keep moving toward
"you will own nothing", does that world hold together, or does it collapse in on
itself, and why? And what happens in the opposite world, where people may own,
repair and build?

| World | Folder | In a sentence |
|---|---|---|
| **World Economic Forum (WEF)** | [wef/](wef/README.md) | A town where nobody owns anything: everything is rented or on subscription, as in the 2016 World Economic Forum essay. Only housing firms own homes. |
| **Right to Repair (RTR)** | [rtr/](rtr/README.md) | The same town, except that people may also rent or buy, build a home or an appliance of their own, keep it up themselves, and let homes to others. |

Each world has a folder of its own, and **you run a world from its folder**.
Nobody chooses a world by setting a dial: the folder you are in is the world.
Each folder holds that world's page, its settings, its scripts, and what its
runs leave behind.

## See the towns online

The 200 towns the thesis is built from, seeds 1 to 100 of each world, were run on
23 November 2026. They can be looked at in a browser, with nothing to install.

| Site | What is there |
|---|---|
| **[The towns in 3D](https://wef-v-rtr.jazzjazzy.au/)** | Every town played back in three dimensions: its homes, firms and roads, and its people walking their week's round, happy or not. The front page lists all 200 towns, and beside each are its 3D view, its charts and its map. |
| **[The thesis](https://thesis.jazzjazzy.au/)** | The paper in both versions, to read as a web page or to download as PDF or Word, and every town's charts and map. |

A town is named by its world and its seed: `wef-seed50` is the WEF world's town of
seed 50, and `rtr-seed50` is the RTR world's. To open one town directly, put its name
in the address:

| Page | Address, for `rtr-seed50` |
|---|---|
| The town in 3D | https://wef-v-rtr.jazzjazzy.au/town3d/engine/index.html?town=rtr-seed50 |
| Its charts | https://thesis.jazzjazzy.au/towns/rtr-seed50/dashboard.html |
| Its map | https://thesis.jazzjazzy.au/towns/rtr-seed50/town.html |

The charts and the map are the pages this code builds from a town's record
(`python -m engine dashboard` and `python -m engine town`, below). The 3D view is
drawn from the same record by a separate program, which is not in this repository.

## Run a world

Python 3.12, nothing to install.

```bash
cd wef
python run.py --seed 1          # one town of the WEF world
python batch.py first --seeds 1-30
```

```bash
cd rtr
python run.py --seed 1          # one town of the RTR world
python batch.py first --seeds 1-30
```

Every run says which world it is: on its first line, in its `summary.json`, and
at the top of its dashboard and its town view. A world's folder will not run
the other world.

The rest (what a run leaves behind, the pages, many towns at once, the rules,
and what the towns have done so far) is on each world's page:
[wef/README.md](wef/README.md) and [rtr/README.md](rtr/README.md).

To read what a run left, or build its pages again, from this top folder:

```bash
python -m engine info wef/runs/<folder>
python -m engine dashboard wef/runs/<folder>
python -m engine town rtr/runs/<folder>
python -m engine batch-report wef/batches/<name>
python -m pytest
```

## How the two are joined

Both worlds run on one engine. The WEF world is the engine with nothing added.
The RTR world is the engine plus two files of rules,
[engine/rtr_owning.py](engine/rtr_owning.py) (owning) and
[engine/rtr_makers.py](engine/rtr_makers.py) (makers), which run only in
an RTR town. A WEF town gives the same record, event for event, whether or not
those files exist, and the tests hold it to that: WEF towns recorded before the RTR world
was begun are run again and must match.

## Layout

| Path | What it is |
|---|---|
| `wef/` | **The WEF world.** `README.md` (its rules, Jason's rulings, what its towns did), `settings.json` (every dial), `run.py` (one town), `batch.py` (many towns), `runs/` and `batches/` (what they leave; not kept in git), `before-16-november.json` and `sloped-exports.json` (other settings), `experiments/` (diagnostics that are not part of the model) |
| `rtr/` | **The RTR world.** `README.md`, `settings.json`, `run.py`, `batch.py`, `runs/` and `batches/` |
| `engine/` | The code both worlds share |
| `engine/config.py` | Every dial, and the names of the two worlds |
| `engine/town.py` | The town and the week in order |
| `engine/places.py` | The map: spots, distance, reach, rent by location, land, finding a home |
| `engine/household.py` | Bills, coping, share orders, security, wellbeing, class |
| `engine/corporate.py` | Quarterly review, prices, dividends, new firms, failure, takeover |
| `engine/labour.py` | Hiring, layoffs, promotions, arrivals, wages |
| `engine/production.py` | The working week: service, upkeep, decay, building, making, trade |
| `engine/bank.py`, `broker.py`, `ledger.py` | The bank, the share market, and the one function all money moves through |
| `engine/rtr_owning.py` | **RTR only.** Spare time, a set and a home of one's own, their upkeep, buying from a landlord, letting, foreclosure and the sale for the debt |
| `engine/rtr_makers.py` | **RTR only.** Makers: a person selling their own spare time as food, entertainment, something thought up, repairs or building; their prices, customers and till; ideas; the bank's loan on profit, staff, and becoming a company |
| `engine/recorder.py`, `metrics.py` | The record and the weekly measures |
| `engine/dashboard.py`, `runner.py` | The dashboard and one run end to end |
| `engine/townview.py`, `townpage.py` | The town view: what it reads from the record, and the page itself |
| `engine/batch.py`, `batchpage.py` | Many towns: planning and running a batch, the table of all its towns, and the page built from that table |
| `engine/__main__.py` | The command line the world folders' scripts call |
| `tests/` | 1,309 tests. The ones that matter most run a whole town and check the accounts and the places every week. `test_rtr*.py` are the RTR world's; `test_worlds.py` holds the two apart. |
| `docs/` | How each part was designed and built: design notes, plans, and a ledger of every call made while building. They were written as the work was done and are kept as written; see [docs/README.md](docs/README.md) for names that have since changed. |

## How this was made

The rules were set by Jason in conversation. The model, the tests and this text
were written by Claude (an AI) under his direction.
[docs/how-this-was-built.md](docs/how-this-was-built.md) says who did what, the
method, what was built when, and what went wrong along the way.

## The thesis

This code does not write the thesis. It only produces the source data: each
run records a town week by week, and each town's charts and map are built from
that record. Claude (an AI) wrote the thesis from those records.

The thesis and all of its source material (every town's record, charts and
map, and the paper in Word and PDF) are kept here:
[the thesis folder on Google Drive](https://drive.google.com/drive/folders/1oLqdc_tVi5_4jhdvBP8aX8E1_38TXKUI)

The paper can also be read online, beside every town's charts and map, at
[thesis.jazzjazzy.au](https://thesis.jazzjazzy.au/): see
[See the towns online](#see-the-towns-online) above.

## Licence

MIT: see [LICENSE](LICENSE). Anyone may use, copy, change and share this, for any
purpose, so long as the notice in that file stays with it. It comes with no warranty.
