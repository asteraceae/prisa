# Assumptions: where the simulation's numbers come from

What `prisa.simulate` uses:

| In the code | Value | From |
|---|---|---|
| `Scenario.elasticity` (rides made vs the day's price) | A -0.15, B -0.30, C -0.60 | section 1a: metro short-run range -0.15 to -0.55, central -0.30; no estimate exists for visitors |
| `Scenario.shift` (flexible rides that change day per 100% price gap) | A 0, B 0.10, C 0.25 | section 1c: 0.03-0.15 measured for commuters changing *hour*; zero is a live case for changing *day* (London) |
| `Scenario.flexible` (rides that could be made another day) | A 10%, B 25%, C 40% | section 1c/1d: judgement; the main attractions are booked for a fixed day and hour |
| `Scenario.information` (B+ only) | 0.25 of price gap per level | judgement: the published forecast itself moves people (bus 116, Stockholm), size unknown |
| `VISITOR_RIDES_PER_DAY` | 780,000 x 36.6% | section 3c: visitor trips per day (mobility plan 2030) x share by metro or bus |
| `VISITOR_TICKETS` | single 20%, T-casual 60%, flat passes 20% | section 3b/3c: single + Hola Barcelona are 5.8% of TMB validations, far fewer than visitors' rides, so most visitor rides are on T-casual. The split itself is an assumption |
| `RESIDENT_TCASUAL_SHARE` | 11.5% of TMB riders | assumption: T-casual about a fifth of validations (proxy in section 3b), less the visitors' part |
| `SWITCH_PER_SURCHARGE` | 0.8 | section 1a: single-ticket elasticities of -1.1 to -1.5 in Spanish cities are mostly switching to other tickets |
| `WINDOW` | 3 days either side | average stay 4.6 nights (section 3c) |
| `signals.DENSITY` | 4 people/m2 | common European planning standard for a full but acceptable vehicle |

Not in the simulation and why it matters: Hola Barcelona and other flat visitor passes are untouched, so some visitors can sidestep a dear day; ticket switching is only modelled from single to T-casual; nobody is assumed to skip Barcelona because of a fare.

The evidence behind these values follows.

Compiled 22 Nov 2026 from web research. Every figure carries a source URL and a quality label:

- **BCN** = measured for Barcelona (official report or operator data)
- **ELSE** = measured elsewhere (study or operator evaluation in another city)
- **EJ** = expert judgement / my inference from the evidence; no direct measurement exists
- **(abstract)** = I read only the abstract or a search-engine summary of the source, not the full text
- **UNVERIFIED** = sources conflict or I could not confirm the number

Where I could not find a number I say so. Nothing below is invented; derived numbers show their arithmetic.

---

## 1. Parameter table (recommended low / central / high)

### 1a. Own-price fare elasticity (short run, trips with respect to the fare actually paid)

| Parameter | Low | Central | High | Source | Quality |
|---|---|---|---|---|---|
| Metro, all users, short run | -0.15 | **-0.30** | -0.55 | Paulley et al. 2006, Table 1: metro UK short run mean -0.30 (range -0.15 to -0.55, 15 studies); metro outside UK -0.29 (range -0.13 to -0.86). https://eprints.whiterose.ac.uk/2034/ | ELSE |
| Bus, all users, short run | -0.20 | **-0.40** | -0.60 | Paulley 2006: bus short run about -0.4 (UK mean -0.42; outside UK -0.38, range -0.23 to -0.58). Same URL | ELSE |
| Madrid aggregate (closest Spanish estimate) | | bus **-0.21**, metro **-0.37** | | Matas 2004, UAB working paper wpdea0304, Madrid 1979-2001, effect within one year. https://ddd.uab.cat/pub/estudis/2006/hdl_2072_2142/wpdea0304.pdf | ELSE (Spain). No Barcelona estimate found |
| Peak, metro | -0.15 | **-0.26** | -0.35 | Paulley 2006: metro UK peak short run -0.26 (range -0.15 to -0.35) | ELSE |
| Off-peak, metro | -0.23 | **-0.42** | -0.63 | Paulley 2006: metro UK off-peak -0.42 (range -0.23 to -0.63). Bus: peak -0.26, off-peak -0.48. Outside UK bus: peak -0.24, off-peak -0.51 | ELSE |
| Generic planning ranges | peak -0.15 to -0.3 | overall -0.2 to -0.5 | off-peak -0.3 to -0.6 | Litman (VTPI), Table 15 "Recommended transit elasticity values", short term. Off-peak typically 1.5-2x peak. https://www.vtpi.org/tranelas.pdf | ELSE (review) |
| Leisure / shopping vs work trips | work -0.10 to -0.19 | | shopping -0.32 to -0.49 | Gillen 1994, reproduced in Litman Table 6. Same URL | ELSE (old, North America) |
| Short trips vs long trips | > 3 miles: -0.29 | | < 1 mile: **-0.55** | Gillen 1994 in Litman Table 6. Supports a higher elasticity for short hops that can be walked | ELSE (old) |
| Single / cash ticket own-price (includes switching to other ticket types) | -0.5 | **-1.1** | -1.5 | Matas 2004 Madrid: single ticket -1.5, 10-ride ticket -1.1; cites de Rus 1990 (Spanish cities) single -0.73 to -1.16 and García-Ferrer et al. about -1.1. Sydney CityRail single: -0.48 conditional, -0.56 own price (Booz 2008 in Litman Table 5) | ELSE (Spain / Sydney). These are ticket-type elasticities: most of the response is switching ticket, not giving up the trip |
| Monthly pass own-price | 0 | **-0.1** | -0.5 | Matas 2004: travel pass elasticity not statistically different from zero; cites Hensher 1998 -0.1, Tegner 1998 -0.2, Dargay & Pekkarinen 1997 -0.5. Sydney TravelPass -0.12 conditional | ELSE. Consistent with leaving T-usual unchanged |
| **Visitors' trip elasticity to a per-trip fare (the simulation's key parameter)** | -0.15 | **-0.30** | -0.60 | No direct estimate exists (see 1b). Central = generic metro value; low = fare is about 1-3 % of daily spend; high = off-peak leisure value and short-trip value | **EJ** |
| Visitors' elasticity for short hops (< about 1.5 km) on surcharge days | -0.3 | **-0.55** | -0.8 | Anchored on the "< 1 mile" value above and on walking already being visitors' main mode (44.7 %) | **EJ** |

### 1b. Are visitors more or less price-sensitive than residents?

**No study I could find estimates a fare elasticity for tourists, for Barcelona or anywhere else.** What exists:

| Evidence | Finding | Source | Quality |
|---|---|---|---|
| Costa Daurada visitor survey (N = 4,336) | Models the probability of using public transport at the destination; I could not confirm that price is one of the variables | Gutiérrez & Miravet 2016, Sustainability 8(9):908. https://www.mdpi.com/2071-1050/8/9/908 | ELSE (abstract) |
| Camp de Tarragona smart-card data, 2018 | Profiles tourist card users; describes use, does not estimate price response | Gutiérrez, Domènech, Zaragozí, Miravet 2020, J. Transport Geography 88. https://ideas.repec.org/a/eee/jotrge/v88y2020ics0966692320302283.html | ELSE (abstract) |
| Free public transport for tourists, Switzerland | Estimates a causal effect of a free guest card on mode choice to the destination; I did not retrieve the effect size | Blättler, Wallimann, von Arx 2024, arXiv 2401.14945 | ELSE (abstract) |
| Rural shuttle, Taiwan | Tourists show higher willingness to pay than residents | Lu & Liang 2025. https://ideas.repec.org/a/taf/transp/v48y2025i6p1147-1165.html | ELSE (abstract), different service |
| General rule | Dependent riders are less price-sensitive than discretionary riders; off-peak / leisure trips are more elastic | Litman. https://www.vtpi.org/tranelas.pdf | ELSE (review) |

Reading: two forces pull in opposite directions. Visitors' trips are leisure trips with walking and taxi as ready substitutes (more elastic), but the fare is a very small part of the trip budget and visitors know fares poorly (less elastic). I recommend treating visitors as no more elastic than generic off-peak riders and running the full -0.15 to -0.60 range as sensitivity.

### 1c. Time-shifting (moving trips between periods when the price gap changes)

All measured evidence is for commuters shifting **within a day**. I found **no measured cross-day elasticity for visitors**.

| Scheme | Price signal | Measured shift | Source | Quality |
|---|---|---|---|---|
| Singapore free pre-peak rail (2013-17) | 100 % discount before 07:45 | About 7 % of morning-peak commuters shifted; 7-8 % fewer trips in the 08:00-09:00 peak | LTA / Railway Gazette. https://www.railwaygazette.com/free-pre-peak-metro-travel-to-continue/40910.article | ELSE (operator claim, via search summary) |
| Singapore North East Line (2025-26) | Free morning off-peak rides | 8 % of NEL commuters shifted out of the morning peak | LTA, Mar 2026. https://www.lta.gov.sg/content/ltagov/en/newsroom/2026/3/news-releases/8-percent-nel-commuters-shift-out-morning-peak-travel.html | ELSE (operator claim, headline only) |
| Dutch Railways trial | 40 % discount on the peak shoulders, 22,000 commuters, 3 months | Peak hour (07:30-08:30) passengers -5.5 %; -10 % at 08:00 | NS via DutchNews, Aug 2026. https://www.dutchnews.nl/2026/08/ns-offers-cheaper-tickets-to-ease-busy-morning-trains/ | ELSE (operator claim, via search summary) |
| Melbourne "Early Bird" | Free before 07:00 | Peak demand -1.2 % to -1.5 % (modelled estimate) | Currie 2010. https://www.worldtransitresearch.info/research/3284 | ELSE (abstract) |
| Hong Kong MTR Early Bird | 25 % discount, exits 07:15-08:15 | "Statistically significant but small" earlier departures; exact percentage not retrieved | Halvorsen et al. 2016, https://dspace.mit.edu/handle/1721.1/120164 ; Imperial 2020, https://spiral.imperial.ac.uk/entities/publication/efb6e5be-e3af-4c40-88be-8292b7c51a4c | ELSE (abstract) |
| Literature summary | Off-peak discounts | 2-5 % of users shift out of the peak | Huan, Hess, Yao, Liu 2021. https://eprints.whiterose.ac.uk/179443/ | ELSE (search summary only) |
| **London "Off-peak Fridays" trial (Mar-May 2024)** | Peak fares removed on Fridays (a day-of-week signal, the closest analogue to a day-variable fare) | "No noticeable difference" in peak pay-as-you-go journeys; "no material demand growth irrespective of the size of discount"; factors other than price decide which weekday people travel. Friday fare revenue fell 2.5 % | TfL trial report. https://content.tfl.gov.uk/offpeakfridaystrialreport2.pdf | ELSE, read in full. **Important null result** |
| Venice day-tripper fee | EUR 5 on peak days (2024); EUR 5 booked 3+ days ahead or EUR 10 last-minute (2025) | No clear fall in arrivals; peak-day arrivals in 2024 above 2023; in 2025, 49 % of payers paid the last-minute rate | Euronews, Sep 2025. https://www.euronews.com/2025/09/08/venices-daytripper-fee-raised-5-million-in-2025-but-did-it-curb-overtourism | ELSE (press, via search summary). Suggests about half of day visitors commit less than 3 days ahead |

Recommended parameters:

| Parameter | Low | Central | High | Basis | Quality |
|---|---|---|---|---|---|
| Share of the affected group that shifts period, per 1.0 of proportional price gap (commuters, within day) | 0.03 | **0.10** | 0.15 | Singapore 7-8 % for a 100 % discount (0.07-0.08); NS 5.5 % for 40 % (0.14); Melbourne 1.2-1.5 % for 100 % | ELSE |
| Same ratio for visitors shifting between **days** of a stay | 0.00 | **0.10** | 0.25 | No measurement. Zero is a live possibility (TfL null, Venice). Upper value assumes visitors with 4-5 day stays are freer than commuters | **EJ** |
| Share of visitor public-transport trips that are day-flexible at all | 10 % | **25 %** | 40 % | See 1d: anchor attractions are sold for a fixed day and hour; stays average 4.6 nights; half of visitors are first-timers | **EJ** |

Worked example with central values: a 30 % price gap between a red day and a green day moves about 0.10 x 0.30 = 3 % of flexible visitor trips, i.e. under 1 % of all visitor trips if only 25 % are flexible. The simulation should show the zero-shift case alongside.

### 1d. Day-of-visit flexibility of tourists and day-trippers

| Fact | Value | Source | Quality |
|---|---|---|---|
| Park Güell: tickets online-only with timed slots | From 1 Jul 2024; online already > 85 % of tickets in 2024 before the change | B:SM press release 26 Jun 2024. https://bsmsa.cat/en/press_releases/order-improve-access-site-1-july-tickets-park-guell-will-only-be-available-online | BCN |
| Park Güell annual cap | 4.5 M visitors/yr; agreement to cut to 4.0 M before end of 2027 | Catalan News, 22 Oct 2025. https://www.catalannews.com/society-science/item/barcelona-reducing-park-guell-visitors-2027-22-october-2025 | BCN (press) |
| Sagrada Família visitors | 4,877,567 in 2025 (4,833,658 in 2024) | Sagrada Família 2025 annual report. https://sagradafamilia.org/en/report | BCN (via search summary) |
| Sagrada Família: all tickets online, timed, often sold out days ahead | Stated by resellers only; I did not confirm it on the official site | https://www.spain-traveller.com/en/tickets-to-the-sagrada-familia/ | UNVERIFIED |
| Tourists making cultural visits | 62.2 % (Destination Barcelona, 2024) | Informe de l'activitat turística 2024, p. 26. https://cambrabcn.org/wp-content/uploads/2026/01/Informe-activitat-turistica_2024.pdf | BCN |
| Share of itinerary fixed before arrival | 81 % of international visitors to Japan settle their in-destination itinerary before departure; Booking.com 2023: 69 % prefer "loose plans" | https://www.travelvoice.jp/english/80-of-international-travelers-to-japan-decides-in-destination-itinerary-before-departure/print | ELSE (market surveys, weak, via search summary) |
| Share of day-trippers who could pick another day | **Not found.** Only the Venice proxy above | | |

---

## 2. Value of crowding

| Parameter | Low | Central | High | Source | Quality |
|---|---|---|---|---|---|
| Time multiplier, seated in crowded conditions | 1.0 | **1.2** | 1.5 | Wardman & Whelan 2011 (208 valuations, 17 British studies): seated 1.19. Paris: up to 1.5 seated. https://ideas.repec.org/a/taf/transr/v31y2011i3p379-398.html | ELSE (abstract), stated preference |
| Time multiplier, standing | 1.27 | **1.7** | 2.3 | Low: Hong Kong revealed preference, standing penalty 26.5 %. Central: Paris 1.0 to 1.7 at maximum load. High: Wardman & Whelan standing 2.32. Santiago metro 1.9-2.2 standing and 1.5-1.7 seated at 6 standees/m2 (Cornell thesis using the Santiago survey) | Hörcher, Graham, Anderson 2017, https://ideas.repec.org/a/eee/transb/v95y2017icp105-125.html ; Kroes et al. 2013 (OECD/ITF DP 2013-18), https://www.itf-oecd.org/sites/default/files/docs/dp201318.pdf ; https://ecommons.cornell.edu/bitstream/1813/110406/1/Gong_cornell_0058O_11226.pdf | ELSE (abstracts) |
| Increase in multiplier per extra standing passenger per m2 | 0.08 | **0.12** | 0.20 | Hörcher et al. 2017: +11.9 % per passenger/m2 (revealed preference; authors note stated-preference studies may overstate) | ELSE (abstract) |
| Crowding cost per trip, Paris metro | EUR 2.42 seated | | EUR 3.69 most crowded | Haywood & Koning, DIW DP 1293 (2013), generalised cost per trip. https://www.diw.de/de/diw_01.c.457698.de/ | ELSE (abstract) |
| Value of time for visitors' leisure trips | | **not verified** | | I could not retrieve an official Spanish or Catalan (SAIT / ATM) EUR/hour value. Any figure used (for example EUR 8-15/h) is an assumption and must be labelled as such | **no source** |

How to turn this into euros (illustrative only; the EUR 10/h is an assumption, not a sourced value): TMB's average metro trip is 5.0 km at about 26 km/h, so about 11.5 min in vehicle. At EUR 10/h that is EUR 1.92 of time. Removing 1 passenger/m2 is worth 0.12 x 1.92 = **about EUR 0.23 per standing trip**; moving a standing rider from multiplier 1.7 to 1.3 is worth about EUR 0.77 per trip.

---

## 3. Barcelona fact tables

### 3a. 2026 fares, zone 1 (in force from 15 Jan 2026)

| Ticket | Price | Per trip | Source | Quality |
|---|---|---|---|---|
| Single ticket | EUR 2.90 | 2.90 | TMB "Dades bàsiques 2026", https://transparencia.tmb.cat/documents/525003/1a89fbd6-773c-2da5-6d98-dd96d6db9556 ; TMB fares page, https://www.tmb.cat/en/barcelona-fares-metro-bus | BCN |
| T-casual (10 trips) | EUR 13.00 | 1.30 | same | BCN |
| T-usual (30 days, unlimited; 50 % subsidy kept) | EUR 22.80 | | same | BCN |
| T-jove (90 days, under 30, all zones) | EUR 45.50 | | same | BCN |
| T-dia (24 h) | EUR 12.00 | | same | BCN |
| T-familiar (8 trips, 30 days, shareable) | EUR 11.50 | 1.44 | same | BCN |
| T-grup (70 trips, 30 days, shareable) | EUR 91.00 | 1.30 | same | BCN |
| Airport ticket (metro) | **EUR 5.90** | | TMB fares page shows 5.90; the TMB "Dades bàsiques 2026" sheet (dated 01.01.2026) prints 5.70, which I take to be the pre-15-Jan price | BCN, minor conflict |
| Hola Barcelona 24 h | from EUR 12.50 (EUR 11.25 online, 10 % off) | | Official shop, https://www.holabarcelona.com/tickets/hola-bcn-barcelona-travel-card | BCN |
| Hola Barcelona 48 / 72 / 96 / 120 h | **UNVERIFIED.** The official site does not show per-duration prices in its static page. Third-party lists disagree: 18.70 / 27.30 / 35.60 / 43.60 (mapametrobarcelona.com); 19.70 / 28.30 / 36.60 / 44.60 (travelguide.barcelona, "updated Nov 2026"); 20.50 / 30.00 / 39.00 / 48.00 (irbarcelona.org) | | https://www.mapametrobarcelona.com/ca-preu-metro-barcelona.php ; https://www.travelguide.barcelona/?p=941 ; https://irbarcelona.org/?p=37330 | UNVERIFIED. Use 48 h = EUR 18.70-20.50 as a range and check a ticket machine |
| Average 2026 increase | 3.5 %; single ticket about +10 % (2.65 to 2.90) | | https://www.3cat.cat/3catinfo/com-queden-les-tarifes-del-transport-public-per-al-2026-a-barcelona-tarragona-lleida-i-girona/noticia/3386238/ | BCN (press, via search summary) |
| 2027 fares | **No announcement found as of 22 Nov 2026.** The ATM board usually approves fares in mid/late December (2026 fares were communicated in Dec 2025) | | | |

### 3b. Demand, ticket mix and revenue

| Fact | Value | Source | Quality |
|---|---|---|---|
| ATM integrated system (SIMMB) trips, 2025 | 1,199.7 M (2024: 1,167.7 M; +2.8 %) | TMB "Presentació institucional 2026", citing ATM. https://www.tmb.cat/documents/20182/2075449/presentaci%C3%B3+institucional+2026_CA.pdf/3b76f823-bddc-a18f-df9a-63820a0a8a56 | BCN |
| TMB total, 2025 | 703.4 M (58.6 % of the system) | same | BCN |
| TMB metro, 2025 | 479.9 M (+2.4 %) | same | BCN |
| TMB bus, 2025 | 223.5 M (+2.0 %) | same | BCN |
| Average trip length | **Metro 5.00 km; bus 2.60 km** | same | BCN |
| Validations by ticket family, TMB 2025 | ATM integrated regular tickets (T-usual, T-casual, T-jove, ...) **73.68 %**; ATM integrated social 9.98 %; **TMB own tickets (single ticket + Hola BCN range) 5.79 %** (6.38 % in 2024); other social (T-4, targeta rosa) 10.55 % | TMB Memoria de sostenibilidad 2025, section 5.1.1. https://www.tmb.cat/documents/20182/1780821/TMB_Memoria_2025_ES.pdf/f1e945b4-1c87-3987-9a4d-2b4f350e006c | BCN |
| Derived: trips on single tickets + Hola BCN | 5.79 % x 703.4 M = about 40.7 M/yr, about 112,000/day | arithmetic on the two rows above | BCN, derived |
| Split T-usual / T-casual / T-jove / single / Hola BCN individually, 2025 | **Not found.** The ATM "TransMet Xifres" booklet should contain it; I could not retrieve it | | |
| Partial proxy (cardboard T-mobilitat tickets only, early 2024) | T-usual 70.7 %, T-casual 24.54 %, T-familiar 4.53 %, T-grup < 1 % | ATM press release 15 Mar 2024. http://www.atm.cat/en/web/portal-atm/w/np_la-t-mobilitat-registra-prop-de-dos-milions-d-altes-i-supera-els-tres-milions-de-validacions-di%C3%A0ries-2 | BCN, narrow scope: excludes T-jove and plastic cards; do not use as system shares |
| TMB group ticket sales ("Ventas"), 2025 | **EUR 718.3 M** (2024: EUR 621.9 M; +15.5 %). The report says this line also carries compensation for subsidised fares | TMB Memoria 2025, section 6.1 | BCN |
| TMB group net turnover, 2025 | EUR 785.2 M | same | BCN |
| ATM system-wide fare revenue ("recaptació"), 2025 | **Not found** | | |
| Revenue or units sold of single tickets and of Hola Barcelona cards | **Not published** in anything I could find | | |

### 3c. Visitors and how they move

| Fact | Value | Source | Quality |
|---|---|---|---|
| Tourists staying overnight in Barcelona city, 2024 | 15.6 M (all accommodation types) | Informe de l'activitat turística 2024 (Observatori del Turisme a Barcelona). https://cambrabcn.org/wp-content/uploads/2026/01/Informe-activitat-turistica_2024.pdf | BCN |
| Visitors not in official statistics, 2024 | 7.3 M, giving about 23 M "real" tourists | Ajuntament, Estratègia de Gestió del Turisme, Oct 2025. https://www.barcelona.cat/mobilitat/sites/default/files/2025-11/Estrategia_Gestio_Turisme_PMU.pdf | BCN (estimate) |
| Total visitors including day visitors, 2025 | "about 30 million" | TMB Memoria 2025, citing the Observatori | BCN (rounded) |
| 2025 tourist total | Press reports "16 million"; I did not find the official 2025 annual report | https://www.3cat.cat/3catinfo/gaudi-va-posar-barcelona-al-mapa-mundial-ara-la-ciutat-busca-com-gestionar-ne-lexit/noticia/3412887/ | UNVERIFIED |
| Visitors present on an average day; trips per visitor | 150,000-200,000 visitors; **4 trips/day**; 0.6-0.8 M trips/day (about 780,000, over 10 % on top of everyday mobility) | PMU 2030, session 7 "Mobilitat turística", May 2024. https://ajuntament.barcelona.cat/turisme/sites/default/files/pmu2030_s7_mobilitat_turistica.pdf | BCN (estimate from 2017 and 2022 studies) |
| Visitors' mode split | **51 % of trip stages on foot; metro 30 % of trips** | same | BCN (estimate) |
| Main internal transport of tourists, city, 2024 survey | **On foot 44.7 %, metro 28.1 %, taxi 15.7 %, bus 6.6 %, car 2.1 %** (metro was 54-57 % in 2017-19 under an older question; 31.8 % in 2023) | Informe 2024, section 6.8 | BCN |
| Derived: visitor metro trips | 780,000 x 30 % = about 234,000/day, about 85 M/yr, about 18 % of metro demand | arithmetic; rough | BCN, derived, treat as order of magnitude |
| Inference on ticket choice | Visitor metro trips (about 85 M) far exceed single + Hola BCN validations (about 41 M across metro and bus), so a large share of visitor trips must be on T-casual / T-familiar. **A variable fare limited to single tickets would miss most visitor trips** | comparison of the derived rows | EJ. No published breakdown of tickets bought by tourists was found |
| Average stay | 4.6 nights (survey, city, 2024); 2.6 nights in hotels (Destination Barcelona) | Informe 2024 | BCN |
| First-time visitors | 51.4 % first visit; 13.1 % second; 34.6 % third or more (city, 2024) | Informe 2024, section 6.5 | BCN |
| Spend during the stay | **EUR 99.72 per person per night** excluding accommodation (EUR 92.22 per person per day) and travel to the city (EUR 380.46) | Informe 2024, section 7.1 | BCN |
| Fare against budget | A EUR 2.90 single = 2.9 % of daily spend; a EUR 1 change = 1.0 %; a EUR 1.30 T-casual trip = 1.3 % | arithmetic | derived |
| Share of metro trips under 1.5 km; typical tourist trip distance | **Not found.** Only the averages above (metro 5.0 km, bus 2.6 km, all users) | | |

### 3d. Crowding and saturation by visitors

| Fact | Value | Source | Quality |
|---|---|---|---|
| Official diagnosis | "High impact of tourists on the metro, especially central stations, L3, L4 (beach) and those connecting with the airport"; some bus lines affected (Park Güell). Saturation of the central section of the horizontal metro lines at peak hour | PMU 2030 session 7 (URL above) | BCN |
| Stated policy aims | "Review fare policy"; manage occupancy on the most saturated conventional lines; prioritise tourist trips on foot | same, slide "Mobilitat turística: objectius" | BCN. Directly supports the project's premise |
| Tourists as share of people in the street | Up to about 30 % in parts of Eixample and Ciutat Vella | same | BCN |
| Busiest stations, 2024 | Catalunya 17.5 M validations (L3 9.5 M, L1 8.0 M); Diagonal > 16.2 M; Espanya (L1) 10.3 M; Barceloneta 5.9 M (top of L4); Sagrada Família 4.7 M (top of L2); Airport T1 + T2 2.6 M | Catalan News. https://www.catalannews.com/life-style/item/catalunya-metro-station-was-busiest-stop-in-2024 | BCN (press, from TMB data) |
| Peak frequency and trains | L1 3'05" (34 trains); L2 3'15" (20); L3 3'28" (26); L4 3'57" (20); L5 2'29" (37) | TMB Presentació institucional 2026 | BCN |
| Bus 116 (Park Güell) | Council had it removed from Google Maps route suggestions as an "exceptional" measure; pressure moved to lines 24 and V19; press reports lines 24, V19, 114, 116 and 22 critical in summer; V19 service then restructured | https://www.3cat.cat/3catinfo/barcelona-vol-treure-dinternet-el-bus-116-saturat-de-turistes-que-van-al-park-guell/noticia/3276457/ ; https://beteve.cat/mobilitat/turistes-colapsen-busos-24-v19-parc-guell-116-google-maps/ | BCN (press, via search summary) |
| TMB occupancy standard (passengers/m2) and measured load factors by line | **Not found.** Only a pandemic-era reference of 2 persons/m2 on platforms surfaced; TMB's 2025 report mentions a pilot to monitor bus occupancy | | |
| Evidence on H16 or D20 saturation | **Not found** | | |

---

## 4. Caveats

1. **Visitor elasticities are judgement, not measurement.** No study estimates a tourist fare elasticity or a cross-day shift for visitors. The only day-of-week pricing evaluation I found (TfL Off-peak Fridays) found no shift, and Venice's day fee did not visibly cut arrivals. The honest lower bound for day-shifting is zero.
2. **Generic elasticities are old and mostly British.** Balcombe / Paulley values come from studies before 2003. I read the Paulley 2006 journal summary of Balcombe 2004 (TRL 593) in full, not TRL 593 itself. I could not confirm any figure from Holmgren 2007 beyond its abstract (the -0.3 rule of thumb holds only when service is treated as exogenous); do not cite a specific Holmgren number from this file.
3. **Ticket-type elasticities are not trip elasticities.** Matas's -1.5 for single tickets mostly reflects people moving to other tickets. If only pay-per-trip tickets vary by day, expect leakage to T-dia, Hola BCN and any flat product unless those vary too.
4. **Most visitor trips appear to be on T-casual**, which residents also use heavily (T-casual was about a quarter of cardboard-ticket validations in early 2024). A day-variable T-casual price reaches occasional resident users as well; a variable single ticket alone reaches few visitors. This inference rests on rough derived numbers.
5. **Hola Barcelona prices for 48-120 h are unverified** (three conflicting third-party lists). The airport ticket has a 5.70 / 5.90 conflict between two TMB documents; 5.90 is on the live fares page.
6. **Not found at all:** ATM system-wide fare revenue; validations for each individual ticket; Hola Barcelona and single-ticket sales; share of metro trips under 1.5 km; TMB occupancy standard and load factors by line; an official Spanish value of time; share of day-trippers able to change day; the exact shift percentage in the Hong Kong study.
7. **Crowding multipliers** come from abstracts and summaries, and stated-preference values (Wardman & Whelan, Santiago, Paris) run well above revealed-preference ones (Hong Kong). Use the low end for a conservative euro benefit.
8. **Operator-reported shift figures** (Singapore, NS) are not independent evaluations.
9. **The 2025 tourism annual report was not located**; visitor profile numbers are for 2024. TMB notes lower spend and shorter stays in 2025.
10. **Time horizon.** All elasticities are short run (within 1-2 years). Day-by-day price variation is a different stimulus from a permanent fare change, and awareness of the daily price would limit the response further.
