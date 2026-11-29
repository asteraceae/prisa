# PRISA data model

Generated from `src/prisa/schemas.py` by `uv run python -m prisa.uml`. Do not edit by hand.

`#` marks primary-key columns, `?` nullable ones.

## Geography and hotspots

```mermaid
classDiagram
  direction LR
  class Zones {
    <<dimension>>
    #string zone_id
    +ZoneLevel level
    +string name
    +string municipality_code
    +int? district_code
    +int? barri_number
    +float64? area_km2
    +boolean? in_amb
    +string? atm_fare_zone
  }
  class Districts {
    <<dimension>>
    #int district_code
    +string name
    +float64? area_km2
  }
  class ZonePopulation {
    <<dimension>>
    #string zone_id
    #int year
    +int population
  }
  class ZoneAccommodation {
    <<dimension>>
    #string zone_id
    #int year
    +int? hotel_beds
    +int? tourist_flat_beds
  }
  class Hotspots {
    <<dimension>>
    #string hotspot_id
    +string name
    +HotspotType type
    +int? barri_number
    +string? zone_id
    +float64? lat
    +float64? lon
    +int? annual_visitors
    +int? visitors_year
    +string? source
  }
  class BarriGeometry {
    <<dimension>>
    #string zone_id
    +string wkt_wgs84
    +float64 centroid_lat
    +float64 centroid_lon
  }
  Districts "1" --> "*" Zones : contains barris
  Zones "1" --> "*" ZonePopulation : per year
  Zones "1" --> "*" ZoneAccommodation : per year
  Zones "1" --> "*" Hotspots : located in
  Zones "1" --> "1" BarriGeometry : boundary
```

## Transport network (supply)

```mermaid
classDiagram
  direction LR
  class Zones {
    <<dimension>>
    #string zone_id
    +ZoneLevel level
    +string name
    +string municipality_code
    +int? district_code
    +int? barri_number
    +float64? area_km2
    +boolean? in_amb
    +string? atm_fare_zone
  }
  class Stations {
    <<dimension>>
    #string station_id
    +string name
    +TransportMode mode
    +string operator
    +float64 lat
    +float64 lon
    +string zone_id
  }
  class Lines {
    <<dimension>>
    #string line_id
    +string code
    +TransportMode mode
    +string operator
    +string vehicle_type
  }
  class LineStops {
    <<dimension>>
    #string line_id
    #int direction
    #int sequence
    +string station_id
  }
  class VehicleTypes {
    <<dimension>>
    #string vehicle_type
    +TransportMode mode
    +int? capacity_seated
    +int capacity_total
    +float64? capacity_basis_ppm2
    +float64? standing_area_m2
    +string source
  }
  class ServiceByDaytype {
    <<dimension>>
    #string line_id
    #string station_id
    #int direction
    #DayType day_type
    +int departures
    +int departures_peak_hour
    +int peak_hour
  }
  class ServiceDaily {
    <<dimension>>
    #date day
    #string line_id
    #string station_id
    #int direction
    +int departures
    +int? departures_peak_hour
  }
  class ModeShare {
    <<dimension>>
    #Segment segment
    #string mode
    +float64 share
    +boolean assumption
    +string source
  }
  Zones "1" --> "*" Stations : located in
  Lines "1" --> "*" LineStops : ordered stops
  Stations "1" --> "*" LineStops
  VehicleTypes "1" --> "*" Lines : runs
  Lines "1" --> "*" ServiceDaily : departures
  Stations "1" --> "*" ServiceDaily
  Lines "1" --> "*" ServiceByDaytype : departures
```

## Calendar and context

```mermaid
classDiagram
  direction LR
  class CalendarDays {
    <<dimension>>
    #date day
    +int year
    +int month
    +int dow
    +boolean is_weekend
    +boolean public_holiday
    +string? holiday_name
    +string? holiday_scope
    +boolean school_holiday
    +boolean is_bridge_day
  }
  class Events {
    <<dimension>>
    #string event_id
    +string name
    +EventType type
    +date start_day
    +date end_day
    +string? zone_id
    +int? expected_attendance
    +string? source
  }
  class WeatherDaily {
    <<dimension>>
    #date day
    +float64? precip_mm
    +float64? tmax_c
    +float64? tmin_c
  }
  class Zones {
    <<dimension>>
    #string zone_id
    +ZoneLevel level
    +string name
    +string municipality_code
    +int? district_code
    +int? barri_number
    +float64? area_km2
    +boolean? in_amb
    +string? atm_fare_zone
  }
  CalendarDays "1" --> "*" Events : during
  CalendarDays "1" --> "1" WeatherDaily
  Zones "0..1" --> "*" Events : venue
```

## Observed demand

```mermaid
classDiagram
  direction LR
  class Zones {
    <<dimension>>
    #string zone_id
    +ZoneLevel level
    +string name
    +string municipality_code
    +int? district_code
    +int? barri_number
    +float64? area_km2
    +boolean? in_amb
    +string? atm_fare_zone
  }
  class CalendarDays {
    <<dimension>>
    #date day
    +int year
    +int month
    +int dow
    +boolean is_weekend
    +boolean public_holiday
    +string? holiday_name
    +string? holiday_scope
    +boolean school_holiday
    +boolean is_bridge_day
  }
  class TripFlows {
    <<fact>>
    #date day
    #string origin_zone_id
    #string dest_zone_id
    #Segment segment
    +int trips
    +boolean censored
    #SourceFile source
  }
  class PresenceDaily {
    <<fact>>
    #date day
    #string zone_id
    #Segment segment
    #VisitorType visitor_type
    +int visitors
  }
  class PresenceMonthly {
    <<fact>>
    #int year
    #int month
    #string zone_id
    #Segment segment
    #VisitorType visitor_type
    +int visitors
  }
  class OvernightStays {
    <<fact>>
    #int year
    #int month
    #int week
    +string period
    #string zone_id
    #Segment segment
    #int nights
    +int visitors
  }
  class VisitorOrigin {
    <<fact>>
    #int year
    #int month
    #string zone_id
    #Segment segment
    #VisitorType visitor_type
    +string? origin_code
    #string origin_name
    +int visitors
  }
  class VisitorProfile {
    <<fact>>
    #int year
    #int month
    #string zone_id
    #Segment segment
    #VisitorType visitor_type
    #string gender
    #string age_band
    #string income_level
    +int visitors
  }
  class Ridership {
    <<fact>>
    #date period_start
    #string period
    #string statistic
    #string? line_id
    #string? station_id
    +float64 passengers
    +string source
  }
  class OccupancyObservations {
    <<fact>>
    #date observed_at
    #string line_id
    #string vehicle_id
    +string? station_id
    +float64 occupancy_pct
    +string source
  }
  class OccupancyHourly {
    <<derived>>
    #string line_id
    #string day_type
    #int hour
    +float64 mean_occupancy_pct
    +float64 p90_occupancy_pct
    +int observations
    +int days
    +date first_day
    +date last_day
  }
  class ExternalFlows {
    <<fact>>
    #date day
    #int? hour
    #string origin_ext_zone
    #string dest_ext_zone
    #string? residence
    +string? activity_dest
    +float64 trips
    #string source
  }
  class ZoneCrosswalk {
    <<dimension>>
    #string ext_zone
    #string source
    #string zone_id
    +float64 weight
  }
  class HourlyProfile {
    <<derived>>
    #string source
    #Scope scope
    #int? district_code
    #DayType day_type
    #Traveller traveller
    #int hour
    +float64 share
    +float64 trips
    +int n_days
  }
  Zones "1" --> "*" TripFlows : origin / destination
  CalendarDays "1" --> "*" TripFlows
  Zones "1" --> "*" PresenceDaily
  Zones "1" --> "*" PresenceMonthly
  Zones "1" --> "*" OvernightStays
  Zones "1" --> "*" VisitorOrigin
  Zones "1" --> "*" VisitorProfile
  Zones "1" --> "*" ZoneCrosswalk : maps
  ZoneCrosswalk "*" --> "*" ExternalFlows : re-zones
  OccupancyObservations "*" --> "*" OccupancyHourly : summarised
```

## Daily summaries, pressure, saturation and forecasts

```mermaid
classDiagram
  direction LR
  class Zones {
    <<dimension>>
    #string zone_id
    +ZoneLevel level
    +string name
    +string municipality_code
    +int? district_code
    +int? barri_number
    +float64? area_km2
    +boolean? in_amb
    +string? atm_fare_zone
  }
  class TripFlows {
    <<fact>>
    #date day
    #string origin_zone_id
    #string dest_zone_id
    #Segment segment
    +int trips
    +boolean censored
    #SourceFile source
  }
  class PresenceDaily {
    <<fact>>
    #date day
    #string zone_id
    #Segment segment
    #VisitorType visitor_type
    +int visitors
  }
  class BarriDay {
    <<derived>>
    #date day
    #string zone_id
    +float64 trips_in
    +float64 trips_in_international
    +float64 trips_in_national
    +float64 trips_in_regional
    +float64 trips_in_resident
    +float64 trips_out
    +float64? visitors
    +float64? visitors_international
    +float64? visitors_national
    +float64? visitors_regional
    +float64? tourists
    +float64? day_trippers
  }
  class CityDay {
    <<derived>>
    #date day
    +float64 visitors
    +float64 visitors_international
    +float64 visitors_national
    +float64 visitors_regional
    +float64 tourists
    +float64 day_trippers
    +float64 trips_internal
    +float64 trips_into_city
    +float64 trips_out_of_city
    +float64 trips_internal_visitor
  }
  class ServiceByDaytype {
    <<dimension>>
    #string line_id
    #string station_id
    #int direction
    #DayType day_type
    +int departures
    +int departures_peak_hour
    +int peak_hour
  }
  class TransitLoad {
    <<derived>>
    #date day
    #string zone_id
    #float64 standing_density
    +float64 demand
    +float64 places
    +float64 peak_demand
    +float64 peak_places
    +float64 ratio_daily
    +float64 ratio_peak_hour
  }
  class PressureComponents {
    <<derived>>
    #date day
    #string zone_id
    #string component
    +float64 raw
    +float64 normalised
  }
  class PressureIndex {
    <<derived>>
    #date day
    #string zone_id
    #string weights_id
    +float64 value
  }
  class ModelRuns {
    <<derived>>
    #string run_id
    +date created_at
    +string target
    +date train_from
    +date train_to
    +string features
    +string metrics
  }
  class Forecasts {
    <<derived>>
    #string run_id
    #date day
    #string zone_id
    +float64 predicted
    +float64? lower
    +float64? upper
  }
  Zones "1" --> "*" TripFlows : origin / destination
  Zones "1" --> "*" PresenceDaily
  TripFlows "*" --> "*" BarriDay : M1 + M3
  PresenceDaily "*" --> "*" BarriDay : T5
  TripFlows "*" --> "*" CityDay : M1, M2
  PresenceDaily "*" --> "*" CityDay : T2
  BarriDay "*" --> "*" PressureComponents : density, arrivals, anomaly
  BarriDay "*" --> "*" TransitLoad : boardings
  ServiceByDaytype "*" --> "*" TransitLoad : places
  TransitLoad "*" --> "*" PressureComponents : transit load
  BarriDay "*" --> "*" ModelRuns : training data
  CityDay "*" --> "*" ModelRuns : training data
  PressureComponents "*" --> "*" PressureIndex : weighted
  ModelRuns "1" --> "*" Forecasts : produces
  PressureIndex "*" --> "*" ModelRuns : training target
  Zones "1" --> "*" PressureIndex
```

## Pricing and simulation

```mermaid
classDiagram
  direction LR
  class Forecasts {
    <<derived>>
    #string run_id
    #date day
    #string zone_id
    +float64 predicted
    +float64? lower
    +float64? upper
  }
  class FareProducts {
    <<dimension>>
    #string product_id
    +string name
    +FareKind kind
    +int? trips_included
    +int? validity_days
    +float64 price_eur
    #date valid_from
    +boolean requires_id
    +float64 amplitude
    +boolean is_reference
    +string source
  }
  class FareCalendars {
    <<derived>>
    #string calendar_id
    +int year
    +string scheme_id
    +string source
    +float64 min_factor
    +float64 max_factor
    +date created_at
  }
  class DailyFares {
    <<derived>>
    #string calendar_id
    #date day
    +float64 expected_pressure
    +int level
    +float64 price_factor
    +string? tier
  }
  class Scenarios {
    <<derived>>
    #string scenario_id
    +string name
    +float64 elasticity
    +float64 shift
    +float64 flexible
    +float64 information
  }
  class SimulationResults {
    <<derived>>
    #string scenario_id
    #string calendar_id
    #date day
    #string zone_id
    +float64 baseline_pressure
    +float64 simulated_pressure
    +float64 trips_shifted
    +float64? revenue_delta_eur
  }
  Forecasts "*" --> "*" FareCalendars : priced from
  FareCalendars "1" --> "*" DailyFares
  FareProducts "*" --> "*" DailyFares : price x (1 - discount)
  Scenarios "1" --> "*" SimulationResults
  FareCalendars "1" --> "*" SimulationResults
```

## Table reference

### `zones` (dimension)

One row per barri of Barcelona and per municipality of the province.

| column | type | notes |
|---|---|---|
| `zone_id` (key) | string | 9-digit barri code (080190103) or 5-digit INE municipality code (08019) |
| `level` | ZoneLevel |  |
| `name` | string |  |
| `municipality_code` | string | 5-digit INE code, leading zero kept |
| `district_code` | Int64, nullable | 1-10, Barcelona barris only |
| `barri_number` | Int64, nullable | official 1-73 numbering, Barcelona barris only |
| `area_km2` | float64, nullable |  |
| `in_amb` | boolean, nullable | member of the Àrea Metropolitana de Barcelona |
| `atm_fare_zone` | string, nullable | ATM integrated fare zone |

Sources: Open Data BCN, INE, AMB, ATM

### `districts` (dimension)

| column | type | notes |
|---|---|---|
| `district_code` (key) | Int64 |  |
| `name` | string |  |
| `area_km2` | float64, nullable |  |

Sources: Open Data BCN

### `zone_population` (dimension)

| column | type | notes |
|---|---|---|
| `zone_id` (key) | string |  |
| `year` (key) | Int64 |  |
| `population` | Int64 | registered residents (padró) |

Sources: Open Data BCN, Idescat

### `zone_accommodation` (dimension)

Tourist bed capacity per barri. Tourist flats (HUT) are published per barri; hotel places only per district, so hotel_beds is null until geocoded.

| column | type | notes |
|---|---|---|
| `zone_id` (key) | string |  |
| `year` (key) | Int64 |  |
| `hotel_beds` | Int64, nullable |  |
| `tourist_flat_beds` | Int64, nullable | HUT places |

Sources: Open Data BCN habitatges-us-turistic, Observatori del Turisme

### `hotspots` (dimension)

| column | type | notes |
|---|---|---|
| `hotspot_id` (key) | string |  |
| `name` | string |  |
| `type` | HotspotType |  |
| `barri_number` | Int64, nullable | official 1-73; null for city-wide (Bus Turístic) |
| `zone_id` | string, nullable | resolved from barri_number via data/reference/barri_crosswalk.csv |
| `lat` | float64, nullable |  |
| `lon` | float64, nullable |  |
| `annual_visitors` | Int64, nullable |  |
| `visitors_year` | Int64, nullable |  |
| `source` | string, nullable |  |

Sources: Observatori del Turisme a Barcelona

### `stations` (dimension)

| column | type | notes |
|---|---|---|
| `station_id` (key) | string | operator prefix + GTFS stop_id, e.g. tmb:1.126 |
| `name` | string |  |
| `mode` | TransportMode |  |
| `operator` | string |  |
| `lat` | float64 |  |
| `lon` | float64 |  |
| `zone_id` | string | barri or municipality the stop falls in (spatial join) |

Sources: GTFS feeds

### `lines` (dimension)

| column | type | notes |
|---|---|---|
| `line_id` (key) | string | operator prefix + GTFS route_id |
| `code` | string | public name: L5, H12, V15, 116, T4, S1, R2... |
| `mode` | TransportMode |  |
| `operator` | string |  |
| `vehicle_type` | string | default vehicle; joins vehicle_types |

Sources: GTFS feeds

### `line_stops` (dimension)

| column | type | notes |
|---|---|---|
| `line_id` (key) | string |  |
| `direction` (key) | Int64 | GTFS direction_id |
| `sequence` (key) | Int64 |  |
| `station_id` | string |  |

Sources: GTFS feeds

### `vehicle_types` (dimension)

Capacity at a chosen density = seated + standing area x people per m2 (see saturation.capacity_at). We run 4 (European planning standard) and 6 (crush).

| column | type | notes |
|---|---|---|
| `vehicle_type` (key) | string | e.g. bus_12m, bus_18m, metro_l1, tram_citadis |
| `mode` | TransportMode |  |
| `capacity_seated` | Int64, nullable |  |
| `capacity_total` | Int64 | seated + standing as published |
| `capacity_basis_ppm2` | float64, nullable | standing density behind capacity_total, if stated |
| `standing_area_m2` | float64, nullable | floor area for standing; lets capacity be computed at any density |
| `source` | string |  |

### `service_daily` (dimension)

Expanded from GTFS calendars: how many vehicles actually pass each stop each day.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `line_id` (key) | string |  |
| `station_id` (key) | string |  |
| `direction` (key) | Int64 |  |
| `departures` | Int64 | scheduled vehicle departures that day |
| `departures_peak_hour` | Int64, nullable | departures in that stop's busiest hour |

Sources: GTFS feeds

### `mode_share` (dimension)

Default mode split per segment. EMEF counts walks of 5 minutes or less, which barri-to-barri phone trips mostly miss, so walking is likely overstated for our data. No weekend survey exists.

| column | type | notes |
|---|---|---|
| `segment` (key) | Segment |  |
| `mode` (key) | string | a TransportMode, or walk / bike / car_moto / taxi_vtc / other |
| `share` | float64 | fraction of the segment's weekday trips; sums to 1 per segment |
| `assumption` | boolean | true where the cell is our assumption, not a published figure |
| `source` | string |  |

Sources: EMEF 2024, Ajuntament PMU 2030, OTB perfil turistes 2024

### `calendar_days` (dimension)

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `year` | Int64 |  |
| `month` | Int64 |  |
| `dow` | Int64 | 0 = Monday |
| `is_weekend` | boolean |  |
| `public_holiday` | boolean |  |
| `holiday_name` | string, nullable |  |
| `holiday_scope` | string, nullable | national / catalan / local |
| `school_holiday` | boolean |  |
| `is_bridge_day` | boolean | working day squeezed between a holiday and a weekend |

### `events` (dimension)

| column | type | notes |
|---|---|---|
| `event_id` (key) | string |  |
| `name` | string |  |
| `type` | EventType |  |
| `start_day` | datetime64[ns] |  |
| `end_day` | datetime64[ns] |  |
| `zone_id` | string, nullable | venue barri; null for city-wide events |
| `expected_attendance` | Int64, nullable |  |
| `source` | string, nullable |  |

### `weather_daily` (dimension)

Rain moves walkers onto transit; heat moves people to beaches.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `precip_mm` | float64, nullable |  |
| `tmax_c` | float64, nullable |  |
| `tmin_c` | float64, nullable |  |

Sources: AEMET OpenData

### `trip_flows` (fact)

All three mobility files in one table. Intra-zone trips are not in the data.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `origin_zone_id` (key) | string |  |
| `dest_zone_id` (key) | string |  |
| `segment` (key) | Segment |  |
| `trips` | Int64 |  |
| `censored` | boolean | published as 0 because the true count was below 15 |
| `source` (key) | SourceFile |  |

Sources: Telefónica Smart Steps

### `presence_daily` (fact)

T2 visitantes_unicos_municipio_date_dt and T5 visitantes_unicos_barrio_date_dt. A tourist here stayed at least one night in the month the day belongs to.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string | municipality (T2) or barri (T5) |
| `segment` (key) | Segment |  |
| `visitor_type` (key) | VisitorType |  |
| `visitors` | Int64 | unique visitors that day |

Sources: Telefónica Smart Steps

### `presence_monthly` (fact)

T1 visitantes_unicos_municipio_yearmon and T4 visitantes_unicos_barrio_yearmon. Never compare with the sum of daily values.

| column | type | notes |
|---|---|---|
| `year` (key) | Int64 |  |
| `month` (key) | Int64 |  |
| `zone_id` (key) | string | municipality (T1) or barri (T4) |
| `segment` (key) | Segment |  |
| `visitor_type` (key) | VisitorType |  |
| `visitors` | Int64 | unique visitors that month |

Sources: Telefónica Smart Steps

### `overnight_stays` (fact)

T3 pernoctaciones_semana. Length of stay = how many days a visitor could shift a trip.

| column | type | notes |
|---|---|---|
| `year` (key) | Int64 |  |
| `month` (key) | Int64 |  |
| `week` (key) | Int64 | week number as published |
| `period` | string | the week's date range as published |
| `zone_id` (key) | string | municipality only |
| `segment` (key) | Segment | international or national only |
| `nights` (key) | Int64 | nights spent in the municipality that week |
| `visitors` | Int64 | visitors who spent that many nights |

Sources: Telefónica Smart Steps

### `visitor_origin` (fact)

T6 visitantes_regionales_barrio_yearmon, T7 visitantes_nacionales_barrio_yearmon, T8 visitantes_internacionales_barrio_yearmon.

| column | type | notes |
|---|---|---|
| `year` (key) | Int64 |  |
| `month` (key) | Int64 |  |
| `zone_id` (key) | string | barri |
| `segment` (key) | Segment | regional (T6), national (T7) or international (T8) |
| `visitor_type` (key) | VisitorType | regional visitors are always day trippers |
| `origin_code` | string, nullable | INE municipality code; only published for regional visitors |
| `origin_name` (key) | string | municipality, province or country of residence; ANONYMISED for pooled groups |
| `visitors` | Int64 |  |

Sources: Telefónica Smart Steps

### `visitor_profile` (fact)

T9 visitantes_sociodemografico_barrio_yearmon. Lets the fairness analysis ask who the discount would reach (e.g. low-income visitors).

| column | type | notes |
|---|---|---|
| `year` (key) | Int64 |  |
| `month` (key) | Int64 |  |
| `zone_id` (key) | string | barri |
| `segment` (key) | Segment |  |
| `visitor_type` (key) | VisitorType |  |
| `gender` (key) | string | f / m / ANONYMISED |
| `age_band` (key) | string | 18-29 ... 70-99 / ANONYMISED |
| `income_level` (key) | string | Bajo / Medio / Medio-Alto / Alto / ANONYMISED |
| `visitors` | Int64 |  |

Sources: Telefónica Smart Steps

### `ridership` (fact)

Operator ridership at whatever grain is published (TMB: station x month, incl. average weekday; FGC: station x month; Renfe: station x 30 min, 2018). Ground truth for calibrating mode share.

| column | type | notes |
|---|---|---|
| `period_start` (key) | datetime64[ns] |  |
| `period` (key) | string | half_hour / hour / day / month / year |
| `statistic` (key) | string | total / avg_weekday / boardings / alightings |
| `line_id` (key) | string, nullable |  |
| `station_id` (key) | string, nullable |  |
| `passengers` | float64 | as published |
| `source` | string |  |

### `occupancy_observations` (fact)

Measured vehicle load. FGC Geotren publishes it live only, so we log it ourselves from now on; the only direct check on the saturation ratio.

| column | type | notes |
|---|---|---|
| `observed_at` (key) | datetime64[ns] | timestamp of the snapshot |
| `line_id` (key) | string |  |
| `vehicle_id` (key) | string |  |
| `station_id` | string, nullable | last/next stop at snapshot time |
| `occupancy_pct` | float64 | mean over cars, 0-100 |
| `source` | string |  |

Sources: FGC Geotren (CC BY 4.0)

### `external_flows` (fact)

Ministry of Transport (MITMA) big-data OD: hourly, Barcelona at district level only, Spanish residents only, daily to Jun 2025 then sample days. Gives the hourly profile Telefónica lacks.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `hour` (key) | Int64, nullable | 0-23; null where only daily totals exist |
| `origin_ext_zone` (key) | string | zone id in the source's own zoning |
| `dest_ext_zone` (key) | string |  |
| `residence` (key) | string, nullable | source's own residence/segment label |
| `activity_dest` | string, nullable | MITMA: casa / trabajo_estudio / frecuente / no_frecuente |
| `trips` | float64 |  |
| `source` (key) | string |  |

Sources: MITMA movilidad-opendata

### `zone_crosswalk` (dimension)

Maps another source's zoning onto our barris/municipalities.

| column | type | notes |
|---|---|---|
| `ext_zone` (key) | string |  |
| `source` (key) | string |  |
| `zone_id` (key) | string |  |
| `weight` | float64 | share of ext_zone that falls in zone_id (area or population) |

### `barri_day` (derived)

One row per barri per day, Jan 2023 - Aug 2025.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string |  |
| `trips_in` | float64 | trips ending in the barri, from other barris or municipalities |
| `trips_in_international` | float64 | trips arriving from international travellers |
| `trips_in_national` | float64 | trips arriving from national travellers |
| `trips_in_regional` | float64 | trips arriving from regional travellers |
| `trips_in_resident` | float64 | trips arriving from resident travellers |
| `trips_out` | float64 | trips starting in the barri |
| `visitors` | float64, nullable | non-resident unique visitors present (T5) |
| `visitors_international` | float64, nullable |  |
| `visitors_national` | float64, nullable |  |
| `visitors_regional` | float64, nullable |  |
| `tourists` | float64, nullable | stayed at least one night |
| `day_trippers` | float64, nullable |  |

### `city_day` (derived)

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `visitors` | float64 | non-resident unique visitors in Barcelona (T2) |
| `visitors_international` | float64 |  |
| `visitors_national` | float64 |  |
| `visitors_regional` | float64 |  |
| `tourists` | float64 |  |
| `day_trippers` | float64 |  |
| `trips_internal` | float64 | barri -> barri trips inside Barcelona (M1) |
| `trips_into_city` | float64 | trips from other municipalities into Barcelona (M2) |
| `trips_out_of_city` | float64 | trips from Barcelona to other municipalities (M2) |
| `trips_internal_visitor` | float64 | M1 trips by non-residents |

### `city_signals` (derived)

The two signals the fare follows. See prisa.signals.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `visitors_outside` | float64 | unique visitors from outside Catalonia in Barcelona (T2: international + national) |
| `transit_riders` | float64 | estimated TMB metro + bus riders: published monthly riders spread by Telefónica daily trips |
| `transit_places` | float64 | places offered that kind of day (GTFS timetable, 4 people/m2) |
| `transit_load` | float64 | transit_riders / transit_places: mean share of places used over the day |

### `pressure_components` (derived)

Long format, so new components can be added without a schema change.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string |  |
| `component` (key) | string | see prisa.pressure.COMPONENTS |
| `raw` | float64 |  |
| `normalised` | float64 | 0-1, comparable across components |

### `pressure_index` (derived)

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string |  |
| `weights_id` (key) | string | which weighting of the components produced this value |
| `value` | float64 | 0-1 |

### `saturation` (derived)

Load factor per stop and line: people passing / (vehicles x capacity).

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `station_id` (key) | string |  |
| `line_id` (key) | string |  |
| `direction` (key) | Int64 |  |
| `standing_density` (key) | float64 | people per m2 assumed for capacity: 4 or 6 |
| `mode` | TransportMode |  |
| `demand_daily` | float64 | estimated boardings |
| `capacity_daily` | float64 | departures x vehicle capacity |
| `ratio_daily` | float64 |  |
| `ratio_peak_hour` | float64, nullable | same ratio in the busiest hour |

### `transit_load` (derived)

Barri-level load index (prisa.saturation.transit_load): ranks days, not a measured occupancy.

| column | type | notes |
|---|---|---|
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string |  |
| `standing_density` (key) | float64 | people per m2 assumed for capacity: 4 or 6 |
| `demand` | float64 | estimated public-transport boardings in the barri |
| `places` | float64 | places offered by departures from the barri's stops |
| `peak_demand` | float64 |  |
| `peak_places` | float64 |  |
| `ratio_daily` | float64 |  |
| `ratio_peak_hour` | float64 |  |

### `model_runs` (derived)

| column | type | notes |
|---|---|---|
| `run_id` (key) | string |  |
| `created_at` | datetime64[ns] |  |
| `target` | string | what is predicted, e.g. pressure_index:default |
| `train_from` | datetime64[ns] |  |
| `train_to` | datetime64[ns] |  |
| `features` | string | JSON list |
| `metrics` | string | JSON dict |

### `forecasts` (derived)

| column | type | notes |
|---|---|---|
| `run_id` (key) | string |  |
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string |  |
| `predicted` | float64 |  |
| `lower` | float64, nullable |  |
| `upper` | float64, nullable |  |

### `fare_products` (dimension)

| column | type | notes |
|---|---|---|
| `product_id` (key) | string | e.g. single, t_casual, t_usual, t_jove, t_dia |
| `name` | string |  |
| `kind` | FareKind |  |
| `trips_included` | Int64, nullable | null = unlimited |
| `validity_days` | Int64, nullable |  |
| `price_eur` | float64 | zone 1 price |
| `valid_from` (key) | datetime64[ns] |  |
| `requires_id` | boolean | personal title tied to DNI/NIE |
| `amplitude` | float64 | share of the day's price change this title follows: 1 = all of it (single ticket), 0 = fixed (passes) |
| `is_reference` | boolean | the published fare that the calendar factors scale (passes never change; singles, T-casual and T-dia can go above it) |
| `source` | string |  |

### `fare_calendars` (derived)

| column | type | notes |
|---|---|---|
| `calendar_id` (key) | string |  |
| `year` | Int64 |  |
| `scheme_id` | string | the pricing rule: see prisa.pricing.SCHEMES |
| `source` | string | forecast (a published calendar) or observed (the calendar we would have run) |
| `min_factor` | float64 | lowest single-ticket price factor in the calendar |
| `max_factor` | float64 | highest single-ticket price factor in the calendar |
| `created_at` | datetime64[ns] |  |

### `daily_fares` (derived)

One price level per day for the whole city. Title price = published x (1 + amplitude x (price_factor - 1)).

| column | type | notes |
|---|---|---|
| `calendar_id` (key) | string |  |
| `day` (key) | datetime64[ns] |  |
| `expected_pressure` | float64 | 0-1 city pressure the price is set from |
| `level` | Int64 | 0 (very quiet) to 4 (very busy) |
| `price_factor` | float64 | single-ticket price / published price: below 1 on quiet days, above 1 on the busiest |
| `tier` | string, nullable | display level: Muy baja / Baja / Media / Alta / Muy alta |

### `scenarios` (derived)

| column | type | notes |
|---|---|---|
| `scenario_id` (key) | string |  |
| `name` | string |  |
| `elasticity` | float64 | rides made vs the price of the day (own-price elasticity) |
| `shift` | float64 | share of flexible rides that change day per 100% price gap |
| `flexible` | float64 | share of pay-per-trip rides that could be made another day |
| `information` | float64 | pull of the published level itself, as a price gap per level |

### `simulation_results` (derived)

| column | type | notes |
|---|---|---|
| `scenario_id` (key) | string |  |
| `calendar_id` (key) | string |  |
| `day` (key) | datetime64[ns] |  |
| `zone_id` (key) | string |  |
| `baseline_pressure` | float64 |  |
| `simulated_pressure` | float64 |  |
| `trips_shifted` | float64 |  |
| `revenue_delta_eur` | float64, nullable |  |

