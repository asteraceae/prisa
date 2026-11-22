# The scheme (v2, November 2026)

PRISA is a fare calendar for Barcelona public transport: every day of the year has one of five congestion levels and one of four prices, published a year ahead. This page says what the scheme is, why it changed, and what is assumed. Results are not here: they come from confidential data and live in the executed notebooks (`outputs/notebooks/`).

## The rules

| Level | Share of days | Single ticket (2.90) | T-casual, per trip (1.30) | T-dia (12.00) | Airport ticket, T-usual, T-jove |
|---|---|---|---|---|---|
| Muy baja | 10% | 1.45 (half price) | 0.98 | 9.00 | unchanged |
| Baja | 20% | 2.15 (-25%) | 1.14 | 10.50 | unchanged |
| Media | 40% | 2.90 | 1.30 | 12.00 | unchanged |
| Alta | 15% | 2.90 | 1.30 | 12.00 | unchanged |
| Muy alta | 15% | 4.35 (+50%) | 1.63 | 15.00 | unchanged |

- **One level per day for the whole city**, set a year ahead from the forecast and not changed afterwards.
- **The smaller the ticket, the bigger the swing.** Each title follows a share of the single ticket's change (`amplitude` in `data/reference/fare_products.csv`): single 100%, T-casual and T-dia 50%, personal passes 0%.
- **You pay the price of the day you validate**, not the day you bought the ticket.
- **Residents are protected by the pass, not by an ID check.** T-usual never changes, and it beats the cheapest T-casual trip of the year from about two dozen trips a month. Anyone can buy it, so the scheme prices by title and not by residence.
- **The airport ticket is fixed**: the day you land is not a choice.

## What the level follows

Two signals, each forecast for 2027 (`prisa.signals`, `prisa.forecast`):

1. **Visitors from outside Catalonia** in the city (Telefónica tourism data). They are the people who pay per trip.
2. **Public transport load**: estimated TMB riders / places offered. TMB publishes riders per month and per average working day; each month's riders are spread over its days in proportion to that day's Telefónica trips. Places come from the timetable.

Pressure is the mean of the two, each as a percentile: half the day's rank within the year, half its rank within its month. The days are then cut into levels with a fixed share of the year each, so the number of dear days is a decision and not a side effect.

## Why it changed

The first scheme (kept in the code as `v1` for comparison) gave up to 30% off, never charged more, treated every pay-per-trip title the same, and followed all visitors plus all trips inside the city. Reassessing it turned up four problems:

1. **It followed the wrong people.** "All visitors" includes everyone from the rest of Catalonia who comes in to work or study, and "all trips" is mostly residents. Those travellers hold passes and never see a pay-per-trip price; the people who do pay per trip are visitors from further away.
2. **It ignored how full transport is**, although that is what the S in PRISA stands for.
3. **Discounts alone don't relieve busy days.** A cheaper quiet day gives nobody a reason to leave a busy one unless the gap is large, and precedents show small differences do nothing measurable while even free travel moves under a tenth of peak travel ([precedents.md](precedents.md)). Notebook 05 compares the calendar with and without its dear days.
4. **It could not say how it would be proven right or wrong.**

So the new scheme follows visitors and load, has large steps on small tickets, has a few dear days that pay for part of the cheap ones, and comes with the experiment that would measure it (`prisa.pilot`).

## What the precedents changed in the design

| Evidence | Design choice |
|---|---|
| Differences under 10% of the fare show no measurable effect (Washington, JR) | Steps of 25% and 50% on the single ticket |
| Surcharge days are what gets a scheme withdrawn (Dutch railways 2023; Cinque Terre cut its dearest days from 104 to 35) | Dear days limited to 15% of the year, about Venice's 54-60 fee days; passes never touched |
| Lasting calendars have three or four prices and are published a season or a year ahead | Four prices, one calendar, a year ahead |
| Resident exemptions get gamed (Park Güell) and are legally exposed (C-388/01) | Price by title; no resident check |
| Most visitor rides are on T-casual, not single tickets | T-casual varies too, by half as much |
| The only day-level trial (London) found no shift | Scenario A assumes nobody changes day; the pilot is part of the proposal |

## What is assumed, and what could be wrong

- **How people react is assumed, not measured** ([assumptions.md](assumptions.md)). The simulation gives a range; the pilot design says how long a randomised trial needs to tell the scenarios apart.
- **One price for the whole city** cannot follow a single place. A day can be quiet city-wide and packed at Park Güell; the app shows each hotspot's own forecast next to the price, and that information may matter more than the price.
- **Visitor passes** (Hola Barcelona) are left fixed, so they are a way round a dear day. Pricing them by their first day is the natural next step.
- **Transport load is estimated**, not measured: daily riders are spread from monthly totals, and the timetable used has no summer variant. Daily validations by title from ATM would replace this (`docs/data-requests.md`).
- **The 2027 level is held at 2025's.** The calendar needs the order of the days, not the totals.
- **Pay-per-trip visitors are a small part of the load.** Even a fare that works well moves total crowding on the fullest days only a little. The honest claim is "fewer visitors on the days and tickets where they concentrate", not "an end to crowding".

## The app

`frontend/` shows the calendar to travellers (same design as before, new prices). It is installable on a phone: served over http(s) it registers a service worker and works offline. `data/sample.js` is synthetic and committed; `data/calendar.js` is the real calendar and is git-ignored, so a public deployment shows the sample unless the real file is deliberately published.
