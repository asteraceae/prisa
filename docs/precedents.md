# Precedents: what changing the price has achieved elsewhere

Web research, 22 November 2026, done to judge whether a day-by-day fare calendar makes sense and how big its price steps need to be. The conclusions that shaped the scheme are in [scheme.md](scheme.md); the measured shifts plotted in the notebooks are in `data/reference/precedents.csv`.

Earlier research (5 November 2026), not repeated in the table below:

- **London, Off-peak Fridays trial 2024**: peak fares removed on Fridays for three months. No noticeable change in peak journeys; the official report concludes other things than price decide which weekday people travel. The only evaluated *day-level* change, and a null result. [TfL report](https://content.tfl.gov.uk/offpeakfridaystrialreport2.pdf)
- **Singapore, free pre-peak travel 2013**: 7-8% of morning-peak commuters moved.
- **Melbourne, Early Bird**: free travel before 7:00 took 1.2-1.5% off the peak.
- **JR East, off-peak commuter pass**: about 10% cheaper, reached under half of its 5% target.
- **Venice 2024**: day-tripper fee on 29 listed days. **Paris 2024**: EUR 4 single ticket during the Olympics while passes stayed unchanged (pricing by title, as here). **Kyoto**: resident / non-resident bus fare planned for 2027.
- **EU law**: the Court of Justice struck down resident-only museum discounts in Italy (C-388/01). Pricing by *title* (anyone may buy a pass) avoids pricing by *residence*.

**Provenance tags used on every number**

- **[M]** measured or official: operator, government, regulator or peer-reviewed evaluation.
- **[P]** reported by press or a third-party guide, not checked against an official document.
- **[E]** my own estimate or arithmetic from other numbers in this file.
- **[U]** could not be verified in this research (recalled from background knowledge, or sources conflict).



---

## 1. Comparison table

| # | Scheme | Place | Year | Time unit | Who it targets | Price differential (% of base) | Measured effect | Cost / revenue | Source |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Cinque Terre Express A/B/C fare calendar | Liguria, IT | 2016–, three bands since 2024 | **Day** (calendar published per season) plus evening band | Non-resident visitors; residents ride free on passes | €5 / €8 / €10 single [M]: +60% and +100% over the low band [E] | No official ridership or flow evaluation found. Political backlash cut "red" €10 days from 104 to 35 in 2025 [P] | Revenue not published; a "€10M" figure is disputed [P] | [Trenitalia](https://www.trenitalia.com/en/services/travel-around-5-terre.html), [La Nazione](https://www.lanazione.it/la-spezia/cronaca/tariffe-dei-treni-alle-cinque-bccaa301), [Il Post](https://www.ilpost.it/2024/04/04/proteste-rincari-biglietto-cinque-terre/) |
| 2 | Venice access fee | Venice, IT | 2024, 2025, 2026 | **Day** (29 / 54 / 60 listed days) | Day-trippers only | €5 flat (2024); €5 early vs €10 late (2025–26) = +100% for late booking [M] | 2024: phone data showed about 7,000–10,000 more entries per day than comparable 2023 days [P, opposition citing city data]. 2025: paying day-trippers per fee day 13,046 vs 16,676 in 2024 [M], not like-for-like. 2026: city claims lower crowding on busiest days, no figures [P] | 2024: 485,062 payers, about €2.4M. 2025: 723,497 payers, €5.42M. 2026: 650–680k payers, over €5M (preliminary) [M/P] | [Euronews](https://www.euronews.com/2025/09/08/venices-daytripper-fee-raised-5-million-in-2025-but-did-it-curb-overtourism), [InTrieste](https://intrieste.com/2026/07/29/venice-day-tripper-fee-raises-more-than-e5-million-as-city-reports-early-signs-of-reduced-crowding/), [Al Jazeera](https://www.aljazeera.com/news/2024/7/14/venice-entry-tax-failed-to-deter-tourists-critics-say) |
| 3 | JR seasonal reserved-seat fee calendar | Japan (all JR) | Decades old; 4th tier added 2022 (JR East/West/Hokkaido) and 2023 (Central/West/Shikoku/Kyushu) | **Day** (annual calendar) | All reserved-seat riders | −¥200 / 0 / +¥200 / +¥400 on a ¥530 fee [M]. About 1.4% to 2.7% of a Tokyo–Osaka fare, 4% top-to-bottom [E] | No published measurement found | Not published | [JR East 2021 release](https://www.jreast.co.jp/press/2021/20211005_ho04.pdf), [Traffic News](https://trafficnews.jp/post/111411), [Jiji](https://sp.m.jiji.com/english/show/22751) |
| 4 | SNCF "calendrier voyageurs" (blue/white/red days) | France | 1979 to about 2014 | **Day**, later day-part | Discount-card holders, leisure | 50% off on about 240 "blue" days/yr for card holders [M]; 2008 reform raised some trips 33–50% [P, parliamentary question] | No quantified shift found | — | [Assemblée nationale Q28213](https://questions.assemblee-nationale.fr/dyn/13/questions/QANR5L13QE28213.pdf), [Déplacements Pros](https://www.deplacementspros.com/Quand-la-SNCF-bidouille-en-toute-discretion-son-calendrier-voyageur_a29622.html) |
| 5 | Renfe "días azules" | Spain | 1980s–90s | **Day** (calendar printed in timetable) | All long-distance riders | Discount size not verified [U] | None found | — | [Renfe guide Sept 1985 (index)](https://timetableworld.com/PDF/FFE/FFE-1985-09.pdf) |
| 6 | Opal off-peak and Friday–Sunday pricing | Sydney, AU | Off-peak 30%; Friday added Oct 2023 | Hour + **day of week** | All Opal users | 30% off fares; daily cap $9.65 Fri–Sun vs $19.30 Mon–Thu = −50% [M] | No published evaluation of the Friday change found. Fridays were 25% below pre-pandemic CBD trips at launch [M] | Not published | [TfNSW fares](https://transportnsw.info/tickets-fares/fares/adult-opal-fares), [NSW Gov](https://www.nsw.gov.au/media-releases/cheaper-public-transport-on-fridays) |
| 7 | Free morning off-peak rides + rebates | Singapore, North East Line | Dec 2025– | Hour | Commuters at 6 NEL stations + LRT | **100%** (free before 7:30 and 9:00–9:45) plus 80% bus rebate [M] | **About 8% of NEL commuters shifted out of 7:30–9:00** (6% in first weeks) [M] | Cost not disclosed | [LTA, 4 Mar 2026](https://www.lta.gov.sg/content/ltagov/en/newsroom/2026/3/news-releases/8-percent-nel-commuters-shift-out-morning-peak-travel.html) |
| 8 | MTR Early Bird Discount | Hong Kong | 2014– | Hour | Commuters exiting 29 core stations 7:15–8:15 | 25% [M] | Statistically significant but small; significant on only 14% of discounted OD pairs [M, Anupriya et al. 2020]. Roughly 3% fewer peak-hour exits [U, Halvorsen et al., figure recalled] | — | [MIT DSpace](https://dspace.mit.edu/handle/1721.1/120164), [Imperial](https://spiral.imperial.ac.uk/entities/publication/efb6e5be-e3af-4c40-88be-8292b7c51a4c) |
| 9 | ScotRail peak fares removal pilot | Scotland | Oct 2023 – Sep 2024 | Hour | All rail users | About 17% average cut in peak fares [M] | Demand +6.8% (pessimistic case +2.4%); about 4M extra trips in 9 months; no significant car shift; some off-peak riders moved **into** the peak [M] | £25–30M/yr, up to £40M; BCR 1.2–1.5 [M] | [Transport Scotland](https://www.transport.gov.scot/publication/scotrail-peak-fares-removal-pilot-final-evaluation-report-august-2024/summary) |
| 10 | WMATA "peak-of-the-peak" surcharge | Washington DC | 2010 – about 2012 | Hour | Rail riders 7:30–9:00, 16:30–18:00 | +$0.20, roughly 4–10% of the then fares [E] | "No significant shift of ridership to other periods" [M, WMATA 2011 review, quoted second-hand] | — | [Progressive Railroading](https://www.progressiverailroading.com/passenger_rail/news/WMATA-implements-peak-of-the-peak-pricing--24194), [GGWash](https://ggwash.org/post/5024/wmata-budget-deep-dive-part-4-a-better-fare-increase) |
| 11 | WMATA simplification | Washington DC | June 2023 | Hour / day of week | All | Weekday peak fare abolished; $2 flat weekends and after 21:30 [M] | No evaluation isolating the fare effect found | — | [WMATA](https://wmata.com/changes) |
| 12 | NS peak surcharge ("spitsheffing") | Netherlands | Proposed 2023 for 2026; dropped Nov 2023 | Hour | Peak rail riders | +€1.50 to +€2.50 per peak trip, funding cheaper off-peak for "80% of tickets" [P] | Never implemented | — | [DutchNews](https://www.dutchnews.nl/2023/11/ns-drops-peak-period-ticket-price-hike-admits-lack-of-support), [Treinreiziger](https://www.treinreiziger.nl/ns-schrapt-plannen-spitsheffing-gewoon-geen-draagvlak-voor/amp/) |
| 13 | NS PrijsTijd Deals at peak edges | Netherlands | Aug 2026– | Train-specific, bought a day ahead | Flexible riders without employer passes | About 30% average at peak edges; up to 60% in quietest hours [P] | None yet. Earlier NS trial: one fifth **said** they would move for a discount [P, stated intention] | — | [DutchNews](https://www.dutchnews.nl/2026/08/ns-offers-cheaper-tickets-to-ease-busy-morning-trains/) |
| 14 | BART Perks I and II | San Francisco Bay Area | 2016–17, 2018–19 | Hour | Enrolled commuters | Phase II: about $1 of points per shifted trip [M] | Phase I: about 10% of participants' peak-hour trips shifted. Phase II (randomised): share of travel in incentivised periods up 6–20% relative [M] | Phase I: $10 incentive ($23 all-in) per shifted trip; Phase II: about $1. A 5% crowding cut would need 30–75k enrolled users [M] | [BART/FTA report](https://www.bart.gov/sites/default/files/docs/Perks%20Phase%20II%20-%20FTA%20Final%20Report.pdf), [SFCTA](https://www.sfcta.org/BART-perks) |
| 15 | INSINC / Travel Smart Rewards | Singapore | 2012–2019 | Hour | Enrolled commuters | Raffle points, no fare change | About 7.5% reduction in participants' share of peak trips [M, as cited in the BART report] | Study cost about S$400k [P] | [BART report p. citing INSINC](https://www.bart.gov/sites/default/files/docs/Perks%20Phase%20II%20-%20FTA%20Final%20Report.pdf), [Stanford paper](https://dcmpx.remotevs.com/edu/stanford/web/PL/~balaji/papers/13INSINC.pdf) |
| 16 | Spitsmijden road rewards | Netherlands | 2006– | Hour | Enrolled car commuters | €3–7 per avoided peak trip [M] | Peak driving fell while paid; **reverted when rewards ended**; €4 judged sufficient [M]. Exact % not verified here [U] | — | [Ben-Elia & Ettema](https://trid.trb.org/View/1105048), [VU](https://research.vu.nl/en/publications/the-spitsmijden-experiment-a-reward-to-battle-congestion/) |
| 17 | Real-time crowding information | Stockholm metro | 2015 pilot | Minute | Boarding passengers | No price | 4.3 percentage points fewer boardings in the most crowded car; about 25% noticed and found it useful [M] | — | [Zhang, Jenelius & Kottenhoff 2017](https://link.springer.com/article/10.1007/s12469-016-0150-y) |
| 18 | Mount Fuji Yoshida trail fee + cap + night gate | Yamanashi, JP | 2024 (¥2,000), 2025 (¥4,000) | Season, daily cap | Climbers (visitors) | New ¥2,000 fee; then +100% | 2024: Yoshida 114,857 vs 137,236 = **−16%**; all trails −8% [M]. 2025 at double the fee: all trails 100% of 2024 [M]; Yoshida 121,068 [P, counter gaps] | — | [Env. Ministry 2024](https://www.env.go.jp/park/fujihakone/data/files/fujihakone_shosai_R6.pdf), [2025](https://www.env.go.jp/park/fujihakone/data/files/fujihakone_shosai_R7.pdf) |
| 19 | Roman Baths variable pricing | Bath, UK | 2019– | **Day / season** tiers | Paying visitors | Headline peak price +60% [M, council case study] | Fewer visitors in peak summer, more in winter and spring; satisfaction held. No percentages published [M, qualitative] | — | [LGA case study](https://www.local.gov.uk/case-studies/variable-pricing-heritage-attractions) |
| 20 | Louvre non-EEA price | Paris | Jan 2026 | None (by nationality) | Non-European visitors | €32 vs €22 = +45% [M] | Demand effect not yet published | +€17.5M/yr expected [P] | [Euronews](https://www.euronews.com/2026/01/14/paris-louvre-leads-french-museums-in-raising-entry-fees-for-non-europeans) |
| 21 | Paris fare reform | Île-de-France | Jan 2025 | None | Occasional users vs subscribers | Single €2.50 (2026: €2.55); airport €13 (2026: €14); Liberté+ €2.04 = 20% cheaper for locals with an account [M] | No demand evaluation found | — | [IDFM](https://www.iledefrance-mobilites.fr/en/actualites/simplification-tarifs-transports-ile-de-france), [RATP 2026](https://www.bonjour-ratp.fr/en/actualites/articles/tarifs-forfaits-navigo-2026/) |
| 22 | Barcelona status quo | Barcelona | 2026 | None | De facto: visitors on singles and airport tickets | Single €2.90 vs €1.30/trip on T-casual = **+123%** [E from M]; airport ticket €5.90 = +103% over a single [P] | None measured | — | [Ara](https://en.ara.cat/society/transport-prices-comuns-and-government-agree-to-maintain-discounts-in-catalonia_1_5593574.html), [TMB](https://tmb.cat/en/barcelona-fares-metro-bus/aeroport-ticket) |
| 23 | US time-of-day fares (review) | USA | 1970s–80s | Hour | All | Typically 10–15 **cents**, sometimes 35 cents | "Only marginally successful"; off-peak riders more price-sensitive than peak riders [M] | Mostly inconsequential | [US DOT 1984](https://rosap.ntl.bts.gov/view/dot/30219) |
| 24 | Rejsekort off-peak discount | Denmark | 2016– | Hour + weekends | All card users | 20% off outside 07–11 and 13–18 weekdays, all weekend [M] | No evaluation found | — | [Rejsekort](https://www.rejsekort.dk/Artikler/Spar-20_-paa-rejser-udenfor-myldretiden?sc_lang=en) |
| 25 | Swiss Saver Day Pass | Switzerland | 2017– | **Day**, quota-based | Leisure travellers | From CHF 29 with Half Fare (CHF 52 without), rising in steps as each day's quota sells; sold up to 6 months ahead [M] | No load-shift figure found | — | [SBB](https://www.sbb.ch/en/offers/saver-day-pass) |

---

## 2. Notes per scheme

### 2.1 Day-level calendars in transport (closest analogues)

**Cinque Terre Express (the closest match to the proposal).**
- Regional trains between Levanto and La Spezia. From 14 March to 1 November 2026 the single fare is €5 (band A), €8 (band B) or €10 (band C), set per day on a published "Calendario A-B-C" [M]. Trains after 19:30 are always band A [M]. In winter the ordinary regional tariff applies.
- Residents and second-home owners get 100% free monthly/annual passes on the stretch; Ligurian under-19s travel free to school [P]. So the structure is exactly "visitors pay by calendar, residents untouched".
- A third-party guide says band C covers July, August, all weekends and holidays [P, unverified]. I could not retrieve the official 2026 calendar or count days per band [U].
- Politics: the 2024 increase (day ticket €19.50–32.50) caused protests from residents' committees, town councils and the opposition [P]. For 2025 the region cut €10 "red" days from 104 to 35 [P]. Riomaggiore lobbied against evening surcharges [P].
- **No official before/after on passengers, flows or revenue was found.** A "€10M" Trenitalia takings figure is contested by the regional government's own party as outdated [P]. Treat the scheme as a design and political precedent, not as evidence of effect.
- Sources: [Trenitalia](https://www.trenitalia.com/en/services/travel-around-5-terre.html), [Il Post](https://www.ilpost.it/2024/04/04/proteste-rincari-biglietto-cinque-terre/), [La Nazione](https://www.lanazione.it/la-spezia/cronaca/tariffe-dei-treni-alle-cinque-bccaa301).

**JR seasonal reserved-seat fees.**
- Reserved-seat fee of ¥330 / ¥530 / ¥730 / ¥930 (off-peak / regular / peak / super-peak), i.e. −200 / 0 / +200 / +400 yen [M]. Non-reserved fares never vary [P].
- Super-peak tier introduced April 2022 by JR East, Hokkaido and West, and April 2023 by JR Central, West, Shikoku and Kyushu; in 2023 it was extended to Green cars and sleepers [M]. The spread between cheapest and dearest day widened from ¥400 to ¥600 [P].
- Stated aim: let people pay less by moving a day or two away from Golden Week, Obon and New Year [M]. Calendars differ between JR companies [P], which commentators flag as confusing.
- Size: against a Tokyo–Shin-Osaka reserved fare of roughly ¥14,700 [U, recalled], +¥400 is about 2.7% and the full spread about 4% [E].
- **No published measurement of any shift was found.** At 1–4% of the fare this is a signalling and revenue device, not a demand lever.
- Sources: [JR East 2021](https://www.jreast.co.jp/press/2021/20211005_ho04.pdf), [JR East 2022](https://www.jreast.co.jp/press/2022/20221026_ho03.pdf), [Toyo Keizai](https://toyokeizai.net/articles/-/639276?display=b), [Tokyo Cheapo](https://tokyocheapo.com/travel/transport/how-much-does-it-cost-to-ride-the-shinkansen).

**SNCF blue/white/red calendar and Renfe "días azules".**
- France ran a published colour calendar from 1979: blue = quiet, white = peak, red = super-peak. Card discounts of 50% applied only on blue days, about 240 a year [M, parliamentary records].
- The 2008 reform added daily peak windows; MPs complained of 33–50% rises for occasional travellers [P]. By 2014 SNCF was reclassifying trains without notice and moving to yield management [P].
- Renfe printed a "calendario de días azules" with associated discounts in its 1985 timetable [M, index only]. Discount size and end date not verified [U].
- Relevance: Spain and France have both run day-colour calendars before and both replaced them with per-train yield pricing. I found no evaluation of either.
- Sources: [AN Q28213](https://questions.assemblee-nationale.fr/dyn/13/questions/QANR5L13QE28213.pdf), [AN Q8492](https://questions.assemblee-nationale.fr/dyn/9/questions/QANR5L9QE8492.pdf), [Renfe 1985 guide](https://timetableworld.com/PDF/FFE/FFE-1985-09.pdf).

**Sydney Opal.**
- 30% off outside peak hours and all day Friday, weekends and holidays; daily cap $9.65 Friday–Sunday vs $19.30 Monday–Thursday [M].
- The Friday extension (16 Oct 2023) aimed to refill offices: Friday CBD trips were about 500,000, 25% under pre-pandemic [M]. It was paid for by removing the half-price-after-8-trips reward [M].
- During COVID the off-peak discount was temporarily 50% to spread loads [M].
- **No published evaluation of either measure was found**; IPART's 2024 patronage paper does not isolate it. The same design in London (already known) produced no measurable effect.
- Sources: [TfNSW](https://transportnsw.info/tickets-fares/fares/adult-opal-fares), [NSW Gov](https://www.nsw.gov.au/media-releases/cheaper-public-transport-on-fridays), [IPART patronage paper](https://www.ipart.nsw.gov.au/sites/default/files/cm9_documents/Information-Paper-Patronage-August-2024.PDF).

**Swiss Saver Day Pass.** Day-specific national pass from CHF 29 (with Half Fare) or CHF 52, sold in quotas from 6 months to 1 day ahead; price steps up as quotas sell [M]. It is the nearest thing to a day-priced pass, but it is quota-driven, not a fixed calendar, and I found no load-shift figure. [SBB](https://www.sbb.ch/en/offers/saver-day-pass), [BLS](https://bls.ch/en/fahren/fahrausweise/billette/spartageskarte).

### 2.2 Hour-level urban schemes (new numbers only)

**Singapore North East Line, 2026 (new).** Free first rail leg before 7:30 or 9:00–9:45 from six stations, plus 80% bus rebates. About 6% shifted in early January and nearly 8% by February 2026; about 2,100 commuters a day use the bus rebates; load at Kovan fell by the equivalent of two trains [M]. Cost not published. This matches the 7–8% from the 2013 free-travel scheme: **a 100% discount buys about 8%**. [LTA](https://www.lta.gov.sg/content/ltagov/en/newsroom/2026/3/news-releases/8-percent-nel-commuters-shift-out-morning-peak-travel.html).

**Hong Kong MTR Early Bird.** 25% off for exits 7:15–8:15 at 29 stations since Sept 2014 [M]. Difference-in-differences on smart-card data: statistically significant but small; significant on only 14% of OD pairs [M]. A later 18-month panel found 19% of adopters changed time to collect the discount without leaving the peak hour [M]. Another model estimate: a 30% discount diverts under 1% of peak-hour trips [M, model]. The commonly quoted "about 3%" from Halvorsen et al. could not be re-checked (server rate-limited) [U]. [Imperial](https://spiral.imperial.ac.uk/entities/publication/efb6e5be-e3af-4c40-88be-8292b7c51a4c), [MIT](https://dspace.mit.edu/handle/1721.1/120164).

**ScotRail.** Removing peak fares (average −17%) raised demand 6.8%, mostly existing rail users; no significant car shift; cost £25–40M a year; benefits skewed to higher incomes [M]. Survey evidence shows some travellers moved from off-peak **into** the peak [M]. This is the mirror image of the proposal and shows a 17% differential does move some timing. The Scottish Government later abolished peak fares permanently [U, recalled; not re-verified here]. [Transport Scotland](https://www.transport.gov.scot/publication/scotrail-peak-fares-removal-pilot-final-evaluation-report-august-2024/summary).

**Washington Metro.** The 20-cent peak-of-the-peak surcharge (2010) produced no significant shift [M, quoted second-hand]. In June 2023 WMATA removed weekday peak fares entirely and kept a $2 flat weekend/late fare; a concept for $2.50 is under discussion for FY2028 [M]. Off-peak ridership is at 89% of 2019, credited mainly to frequency, not fares [P]. Elimination year of the surcharge not verified [U]. [WMATA](https://wmata.com/changes), [GGWash](https://ggwash.org/view/104361/moving-past-the-commute-how-wmatas-off-peak-improvements-reshape-regional-transportation).

**Netherlands.** NS proposed +€1.50–2.50 on peak trips to fund cheaper off-peak travel; dropped in November 2023 because "there is simply no support": MPs, the cabinet and passenger groups objected that workers cannot choose their hours [P]. In August 2026 NS came back with discounts only: advance-purchase PrijsTijd Deals averaging 30% at the peak edges (up to 60% off-peak). Rover expects limited reach because employer-paid pass holders see no price [P]. [DutchNews 2023](https://www.dutchnews.nl/2023/11/ns-drops-peak-period-ticket-price-hike-admits-lack-of-support), [DutchNews 2026](https://www.dutchnews.nl/2026/08/ns-offers-cheaper-tickets-to-ease-busy-morning-trains/).

**Other.** Denmark's Rejsekort gives 20% off-peak including all weekend [M]; Bogotá's peak/off-peak fares cut the peak-to-off-peak ratio about 9% [M, as cited]; Beijing's pre-7:00 discount failed because the window was too early [M, as cited]. No evaluation found for Stockholm, Copenhagen or German urban fares. Renfe/AVE, DB and SNCF long-distance all use per-train yield pricing rather than a calendar; not researched further.

### 2.3 Visitor-targeted and peak-day charges

**Venice 2025 and 2026 (new numbers).**
- 2025: 54 days (April–July), €5 if booked 4+ days ahead, €10 otherwise. 723,497 payers, €5,421,425 [M]. 49% paid the €10 rate [M]. Peak day 2 May: 24,951 payers [M]. 445,000 checks, 2,500 non-payers [M]. Il Sole 24 Ore gives 762,476 payments [P, conflicting].
- Paying day-trippers per fee day: 13,046 (2025) vs 16,676 (2024), about −22% [M/E]. Not like-for-like: 2025 added quieter days, and it counts payers, not arrivals.
- 2024: opposition councillor, citing the city's phone-cell data, reported about 7,000–10,000 more entries a day than on comparable 2023 days (for example 70,000 on 19 May 2024 vs 65–66,000) [P].
- 2026: 60 days (3 April – 26 July, 8:30–16:00). 650–680k payers, over €5M [P, preliminary]. Day one: 13,117 payers, 60% at €10 [P]. The city says crowding on the busiest days fell "compared with previous years" but published no figures [P].
- The new mayor proposes up to €30–50 on the busiest days from 2027 [P]. That is the city's own admission that €5–10 is too little to deter.
- Half of visitors paying the late rate shows that **advance-booking price signals are widely missed or ignored by visitors**.
- Sources: [Euronews](https://www.euronews.com/2025/09/08/venices-daytripper-fee-raised-5-million-in-2025-but-did-it-curb-overtourism), [Il Sole 24 Ore](https://en.ilsole24ore.com/art/tourism-venice-entrance-fee-beats-squatting-AINErYbB), [Il Post](https://www.ilpost.it/2026/06/19/venezia-contributo-ingresso-ticket-simone-venturini-sindaco-50-euro/), [Sky TG24](https://tg24.sky.it/economia/2026/04/04/nuovo-contributo-accesso-venezia-come-funziona).

**Mount Fuji.** 2024: ¥2,000 fee, 4,000/day cap and a 16:00–03:00 gate on the Yoshida trail. Yoshida climbers fell 16% (137,236 to 114,857); all trails −8% [M]. 2025: fee doubled to ¥4,000 and extended to all four trails; total climbers were 100% of 2024 (about 205,000) [M]. The first package (mostly the gate and cap) worked; doubling the price changed nothing. [Environment Ministry 2024](https://www.env.go.jp/park/fujihakone/data/files/fujihakone_shosai_R6.pdf), [2025](https://www.env.go.jp/park/fujihakone/data/files/fujihakone_shosai_R7.pdf).

**Paris after the 2025 reform.** Flat €2.50 single (now €2.55), €2.00 bus (now €2.05), airports €13 (now €14); the carnet was abolished [M]. Locals with a Liberté+ account pay €2.04, about 20% less [M]. Paris Visite day pass €30.60 [M]. No formal visitor surcharge, but occasional users pay more through product design. No demand evaluation found.

**Kyoto (update only).** Still not final: ordinance to the city assembly in November 2026, national approval pending; residents ¥200, non-residents ¥350–400, with the mayor reportedly floating ¥360 [P, single source]. [Nation](https://www.nationthailand.com/news/world/40071765).

**Attractions with date-based prices.**
- Roman Baths, Bath: variable pricing since 2019, peak price up over 60%, later a "super-peak" tier. Fewer visitors in summer, growth in winter and spring, satisfaction maintained [M, qualitative; no percentages].
- Ski resorts: choice-experiment and field studies find revenue gains of 0.5–7.5% and a Swiss case of +1.5% revenue with slightly fewer skier-days [M]. Attendance-shift sizes are not clearly reported.
- Disney: 3 tiers (2016), fully date-based (2018), stated aim to "spread attendance". No independent measurement found [U].
- Louvre: €32 for non-EEA visitors from 14 Jan 2026 (+45%), expected +€17.5M a year [M/P]. Versailles and others followed.
- Sagrada Família: flat €26, no date variation found [P]. Alhambra: no dynamic pricing found [U]. Park Güell: see Barcelona.

**Others.** Dubrovnik charges per ship (about €5,300 for 3,000+ passengers) and limits to 2 ships a day; the fee "has not reduced calls", the slot limit does the work [P]. Amsterdam's cruise day-visitor tax rose €8 to €11 to €14 to €14.50; no effect data found [P]. Machu Picchu, Bruges, Hallstatt: nothing quantified found.

### 2.4 Incentives and information instead of price

- **BART Perks.** Phase I (2016–17): about 10% of participants' peak-hour trips shifted, at $10 in incentives ($23 all-in) per shifted trip [M]. Phase II (2018–19, randomised control): targeted offers of about $1 raised the share of travel in incentivised periods by 6–20% relative; shift-later offers worked better than shift-earlier; cost about $1 per shifted trip [M]. Scaling to a 5% system crowding cut would need 30,000–75,000 enrolled riders [M]. [Report](https://www.bart.gov/sites/default/files/docs/Perks%20Phase%20II%20-%20FTA%20Final%20Report.pdf).
- **INSINC, Singapore.** Raffle-style rewards; 87.6% of participants preferred the raffle to a fixed payout [M]; about 7.5% cut in the share of peak trips among participants [M, via BART report]. [Paper](https://dcmpx.remotevs.com/edu/stanford/web/PL/~balaji/papers/13INSINC.pdf).
- **Spitsmijden.** €3–7 per avoided peak car trip; responsiveness flattened above about €4; behaviour **reverted when payments stopped** [M]. The widely quoted "about half of peak trips avoided" was not re-verified [U]. [Tinbergen/VU](https://research.vu.nl/en/publications/the-spitsmijden-experiment-a-reward-to-battle-congestion/), [Kumar et al.](https://www.caee.utexas.edu/prof/bhat/ABSTRACTS/IncentiveInterventionImpacts.pdf).
- **Crowding information alone.** Stockholm metro pilot: 4.3 percentage points fewer boardings in the most crowded car, 4.1 more in the next car; about 25% of passengers noticed, understood and valued it [M]. This is a within-train effect, not a change of day or hour. Vancouver app data: higher shown crowding lowers the chance a route is chosen [M, no % retrieved]. Dutch randomised tourist experiment: recommendations for less-visited attractions significantly shifted movement away from busy areas [M, no % retrieved]. UK online experiment: most commuters are crowding-averse, but a flexible subgroup still does not switch [M].
- **Not found:** any field measurement of Google "popular times", Tokyo or NS crowding forecasts changing the **day** of travel [U].
- **Barcelona bus 116** (information removal, 2024): removing the line from Google and Apple Maps emptied it of tourists, residents called it effective [P]; a year later tourists had shifted to lines V19 and 24 [P]. Information moves visitors fast, and displaces rather than removes them. [Euronews](https://www.euronews.com/2024/04/19/we-need-to-eliminate-references-to-it-online-barcelona-bus-route-taken-off-maps-to-deter-t), [Xataka](https://www.xatakandroid.com/navegacion-y-mapas/barcelona-borran-linea-bus-google-para-evitar-a-turistas-no-salio-como-ciudad-esperaba).

### 2.5 Barcelona itself

**2026 ATM fares (in force 15 January 2026), zone 1.**

| Ticket | 2025 | 2026 | Change | Tag |
|---|---|---|---|---|
| Bitllet senzill | €2.65 | €2.90 | +9.4% | [M via Ara/3Cat] |
| T-casual (10 trips) | €12.55 | €13.00 | +3.6% | [M via Ara] |
| T-usual (30 days, with 50% subsidy) | €22.00 | €22.80 | +3.6% | [M via Ara] |
| T-jove (90 days) | €44.00 | €45.50 | +3.4% | [M via Ara] |
| Airport metro ticket | — | €5.90 | — | [P; one TMB page still shows €5.70] |
| Hola Barcelona 48 / 72 / 96 / 120 h | — | €20.50 / €30 / €39 / €48 | — | [P, third-party guide; official page not retrieved] |
| Fira Gran Via supplement | €2.50 | €3.30 | +32% | [P] |

- Average rise 3.5%; the single ticket rose almost three times as much [M]. The ATM's stated reason is general operating costs; **I found no official statement that the single was raised because tourists use it** [U].
- The 50% subsidy on T-usual and T-jove continues; one press report says confirmed to 2028 [P]. It costs about €110M a year [P].
- **No 2027 ATM fare table has been announced** as far as I could find [U].
- T-dia, T-familiar and T-grup 2026 prices were not retrieved [U].
- **Existing implicit visitor differentials** [E]: a single costs 123% more per trip than a T-casual trip (€2.90 vs €1.30); a T-usual holder making 44 trips a month pays about €0.52 a trip, so the single is already about 5.6 times a resident's marginal price. The airport ticket is 103% above a single and T-casual is not valid at airport stations, but Hola Barcelona is.
- **Tourist tax.** Municipal surcharge €5 a night from April 2026, rising €1 a year to €8 in 2029 [P]. Cruise day-visitor surcharge €5 (2026), planned €12 (2027) to €24 (2030), total with the regional part up to €30; initially approved by the city on 25 Sept 2026 [M/P]. Barcelona is already using steep, pre-announced, visitor-only price ladders outside transport.
- **Park Güell.** Adult ticket reportedly €10 to €18 on 1 Jan 2026 [P]. Removed from the Gaudir Més resident programme on 27 March 2026 because about 400,000 people held the card against about 195,000 genuine city registrations, with 240,000 free entries in 2025 [P]. Lesson: any resident exemption gets gamed unless tied to verified residence.
- No formal proposal for visitor-differentiated or day-variable public transport fares in Barcelona was found [U].
- Sources: [Ara](https://en.ara.cat/society/transport-prices-comuns-and-government-agree-to-maintain-discounts-in-catalonia_1_5593574.html), [3Cat](https://www.3cat.cat/3catinfo/com-queden-les-tarifes-del-transport-public-per-al-2026-a-barcelona-tarragona-lleida-i-girona/noticia/3386238/), [TMB airport ticket](https://tmb.cat/en/barcelona-fares-metro-bus/aeroport-ticket), [VilaWeb](https://www.vilaweb.cat/noticies/barcelona-apuja-taxa-creueristes-escala-24-euros-2030/), [Ara, Park Güell](https://en.ara.cat/society/barcelona-puts-brake-the-pickpocketing-of-tourists-to-enter-parc-guell-for-free-and-this-will-affect-barcelona-residents_1_5691065.html).

---

## 3. How big were the differentials, and what moved people?

Ordered by size of differential. "Shift" means share of targeted trips that changed time.

| Differential | Scheme | Shift observed | Tag |
|---|---|---|---|
| 1–4% | JR seasonal fee | None published | [E]/[U] |
| 4–10% | WMATA 20-cent surcharge | No significant shift | [M] |
| about 10% | JR East off-peak pass (known) | Under half of 5% target | known |
| "nominal" (10–15 cents) | US 1970s–80s differentials | Marginal | [M] |
| 17% | ScotRail peak removal | Demand +6.8%, some retiming into peak | [M] |
| 20% | Rejsekort | Not evaluated | [U] |
| 25% | MTR Early Bird | Small; significant on 14% of OD pairs | [M] |
| 30% | Opal off-peak / Friday; NS deals | Not evaluated | [U] |
| 50% (cap) | Opal Fri–Sun cap | Not evaluated | [U] |
| 60–100% | Cinque Terre B and C vs A | Not evaluated; strong political reaction | [U] |
| 100% (free) | Singapore 2013 and 2026 | 7–8% | [M] |
| +100% (new fee doubled) | Fuji 2025 | 0% further change | [M] |
| +100% late-booking penalty | Venice €10 vs €5 | About half pay the penalty anyway | [M] |

**Reading of the evidence** (my synthesis, [E]):

- Below about 10% of the fare, no scheme shows a measurable shift.
- At 17–30%, effects exist but are small: low single digits of trips, concentrated in flexible users near the boundary of the window.
- Even a 100% discount moves only about 8% of commuters. There is a ceiling set by who is flexible, not by price.
- I found **no study that states a formal minimum noticeable differential**. The practical threshold implied by the cases is roughly 20–30% to be noticed at all, and much more to matter.
- Discounts are consistently more effective, and far more politically survivable, than surcharges (US review; NS 2023 vs 2026; Singapore; WMATA).
- For visitors, absolute euros matter more than percentages. €5 against a trip budget of hundreds did nothing visible in Venice in 2024; the city is now discussing €30–50.

**Simplicity and advance publication.**

- Schemes with staying power use **three or four levels**: JR (4), Cinque Terre (3), SNCF (3), Roman Baths (3–4). None uses continuous day-by-day prices on a fixed calendar; continuous prices appear only with quotas and booking (Swiss, AVE, TGV).
- Calendars are published **a season or a year ahead** (JR annually, Cinque Terre per season, Venice months ahead). SNCF lost trust when it began reclassifying days without notice.
- Advance publication does not mean people read it: 49% of Venice payers in 2025 and 60% on day one of 2026 paid the late rate.
- Calendars that differ between operators (JR companies) are a recognised source of confusion. One calendar for the whole integrated system is the norm elsewhere.
- No experimental evidence on the optimal number of price levels was found [U].

---

## 4. Lessons for a day-by-day calendar fare in Barcelona

1. **There is no evaluated precedent for exactly this.** A day-priced calendar on urban pay-per-trip tickets exists in one place, the Cinque Terre Express, and nobody has published its effect. Every evaluated transport scheme prices by hour, and every evaluated day-level scheme is an entry fee. Any Barcelona scheme would be the first measured one, so it should be designed as an experiment with a control.

2. **Expect a small effect.** The best-evidenced hour-level results are 1–3% for 25–30% discounts and about 8% for free travel. Shifting a trip by a day is harder than shifting it by 30 minutes, and visitors have fixed flights and hotel nights. A realistic prior for trips moved between days is low single digits, and possibly zero.

3. **The differential would need to be large, and it mostly already is.** A single is already 123% dearer per trip than a T-casual and over five times a T-usual holder's marginal trip. Visitors already tolerate that. A further ±10–20% on a €2.90 ticket (30–60 cents) is inside the range where WMATA, JR and Venice saw nothing. Cinque Terre's +60% and +100% steps are the scale that at least gets noticed.

4. **Day passes blunt the signal.** A visitor holding a 72-hour Hola Barcelona card faces zero marginal price per day. The calendar only bites on singles, T-casual trips and the purchase decision for a one-day pass. T-casual is also the ticket infrequent residents use, so a surcharge on it hits locals. NS and Rover make the same point about pass holders.

5. **Prefer discounts on quiet days to surcharges on busy days.** Surcharges died politically in the Netherlands (2023) and were cut by two thirds in Liguria within a year (104 to 35 red days). Discount-only versions survive (NS 2026, Singapore, Sydney). The cost is revenue: London spent £24M and ScotRail £25–40M a year for little shift. *(Scheme v2 departs from this on purpose: discounts alone gave no reason to leave a busy day, so the busiest 15% of days are +50% on pay-per-trip tickets, with passes untouched. See [scheme.md](scheme.md).)*

6. **Induced and perverse effects are real.** Cheap days create new trips rather than moved ones (London, 42% induced; ScotRail's growth was mostly existing users travelling more and some moving into the peak).

7. **Non-price levers did more than price in the tourism cases.** Fuji's gate and daily cap cut the Yoshida trail 16%; doubling the fee then did nothing. Dubrovnik's two-ship limit works; its fee does not. Removing bus 116 from maps cleared the bus almost overnight. If the goal is saturated days, capacity rules and information are better evidenced than a fare calendar.

8. **Information is cheap and works on visitors, but it displaces.** Bus 116 pushed tourists onto V19 and 24. A published "quiet day / busy day" calendar may do much of the work without any price change. A trial arm with the calendar but no price difference would separate the two effects; I found no existing study that does.

9. **Keep it to three levels on one calendar, published a season ahead, and do not change it.** That is what JR, Cinque Terre and the old SNCF calendar converge on. Assume half of visitors will not see it before they travel (Venice).

10. **Resident protection must rest on verified residence.** Park Güell's resident scheme had twice as many cardholders as residents. Leaving T-usual and T-jove untouched is the cleanest route and avoids the C-388/01 problem, because the distinction is by product, not by residence.

11. **Targeted rewards are the cost-efficient alternative.** BART Phase II moved trips for about $1 each with personalised offers; Singapore's raffles reached 7.5%. These need an account and an app, which fits T-mobilitat but not anonymous visitors.

---

## 5. Gaps and things I could not verify

- Official Cinque Terre 2026 A/B/C calendar, days per band, and any ridership or revenue data.
- Any measured demand effect of the JR seasonal fees, the Sydney Friday fares, the Rejsekort discount, or Disney's date tiers.
- Halvorsen et al.'s exact Hong Kong figure (source rate-limited); the Spitsmijden percentage; the INSINC figure at source.
- Venice 2026 final official report and the city's crowding data.
- Official TMB/ATM 2026 table for Hola Barcelona, T-dia, T-familiar, T-grup and the airport ticket (€5.90 vs €5.70 conflict); the ATM's reasoning for the larger rise in the single ticket; any 2027 fares.
- Whether ScotRail's permanent abolition of peak fares has a follow-up evaluation.
- Stockholm, German urban, Korean and Taiwanese weekday/weekend fares: nothing usable found.
- Machu Picchu, Bruges, Hallstatt, Alhambra: nothing quantified found.
