# Power BI report and interpretation

The report home and all four analytical pages were reviewed in the owner's recording and supplied screenshots on **15 December 2026**. These actual report views replace the earlier documentation's proposed-page status. This review covers displayed results and navigation; it is not an independent audit of every measure or source workbook.

## Pages and screenshots

| Page | Purpose | Screenshot selection |
| --- | --- | --- |
| [Home](../assets/screenshots/home.png) | Navigation and stated data window | January 2023–October 2026, 46 months |
| [Market Overview](../assets/screenshots/market-overview.png) | Volume, comparable-month change and contributions by type | All displayed periods and vehicle types |
| [Models & Manufacturers](../assets/screenshots/models-manufacturers.png) | Rankings, registrations, growth and source coverage | Passenger cars, 2025, Volkswagen |
| [Vehicle Profiles](../assets/screenshots/vehicle-profiles.png) | Holder composition and vehicle mix; single-type technical profiles | Multiple vehicle types, all displayed periods |
| [Regional Market](../assets/screenshots/regional-market.png) | State map, rankings and trends | All displayed periods and types with a state breakdown |

All five screenshots were supplied by the project author. Their filter contexts differ, so figures must not be compared as if they were the same selection. The regional time series is horizontally scrollable; the capture shows the visible portion rather than every month label.

## Reading the numbers

- **Volume and growth have different period scopes.** Volume includes all selected months. The overview's changes use matching prior-year months only. In the full-window capture, 34 of 46 months have a matched comparison; +0.6% is not a single-year growth rate.
- **Incomplete prior-year coverage is explicit.** The broad profile and regional selections display coverage warnings. The recorded 2025 passenger-car walkthrough provides a narrower comparison example.
- **National and regional totals are not interchangeable.** The regional view lists types without a state breakdown. Source tables and available vehicle classes determine each denominator.
- **Registered holders are not necessarily buyers or end users.** Holder-group charts describe statistical registration categories.
- **Powertrain categories need their definitions.** Some source categories overlap. Read technical-profile shares with the stated source scope instead of adding them indiscriminately.
- **Registrations are not production, revenue or active fleet size.**

## Source attribution

Source: Kraftfahrt-Bundesamt (KBA), [FZ 8 monthly registration statistics](https://www.kba.de/DE/Statistik/Produktkatalog/produkte/Fahrzeuge/fz8/fz8_gentab.html). Data licence: [Datenlizenz Deutschland – Namensnennung – Version 2.0](https://www.govdata.de/dl-de/by-2-0). Extraction, calculations, selection, aggregation and visualization: AutoPulse DE / Amin Heidarkhanzadeh. These views are derived presentations. See [NOTICE](../NOTICE.md).

## Earlier synthetic illustration

The retained [analytics-preview.svg](../assets/analytics-preview.svg) contains fictional values for a style illustration. It is not a Power BI screenshot, a KBA dataset or evidence of German market findings. The real report gallery is linked above.
