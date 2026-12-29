# PAT London Transport Intelligence

**Turning public transport data into actionable business intelligence**

An end-to-end data analytics and Power BI portfolio project by **PARTHA Analytics and Technology (PAT)**, using public Transport for London (TfL) passenger-journey data to investigate network demand, modal performance, post-pandemic recovery, seasonal patterns and data reliability.

![PAT London Transport Intelligence — 58.78 billion journeys analysed](assets/cover.png)

`Power BI` · `DAX` · `Power Query` · `SQL Server` · `Python` · `Data Modelling` · `Transport Analytics`

[Company website](https://parthanalytics.co.uk/) · [YouTube channel](https://www.youtube.com/@PARTHANALYTICS) · [LinkedIn](https://www.linkedin.com/company/partha-analytics-technology/) · [Full report (PDF)](assets/report/london_transport_intelligence_report.pdf)

---

## Executive summary

London's public transport network recovered substantially after the pandemic, but the latest complete financial year remained below the pre-pandemic benchmark. Demand is highly concentrated in buses and the Underground, while the expanded Elizabeth Line has changed the composition of reported journeys.

| KPI | Result |
|---|---:|
| Total reported journeys in the dataset | **58.78 billion** |
| Source coverage | FY 2010/11 – FY 2026/27 (partial) |
| Latest complete year (2025/26) | **3.53 billion** |
| Recovery vs FY 2018/19 | **88.28%** |
| FY 2025/26 year-on-year change | **−1.59%** |
| FY 2025/26 average journeys per day | **9.68 million** |
| Transport modes analysed | **7** |
| Overall source observation completeness | **97.82%** |
| FY 2026/27 YTD variance vs matched baseline | **+3.08 million (+0.14%)** |

![PAT project infographic summarising passenger trends, transport modes, demand planning and data quality](assets/summary.png)

*Promotional overview; the actual Power BI report pages and numerical tables below are the primary evidence.*

## Contents

- [Business problem](#business-problem)
- [Data and scope](#data-and-scope)
- [Power BI report](#power-bi-report)
- [Key findings and recommendations](#key-findings-and-recommendations)
- [Technical architecture](#technical-architecture)
- [Data model](#data-model)
- [DAX and analytical methodology](#dax-and-analytical-methodology)
- [Running the project](#running-the-project)
- [Limitations and interpretation](#limitations-and-interpretation)
- [About PAT](#about-pat)

## Business problem

Transport planning requires a reliable understanding of how many journeys are being made, which services carry the most demand, how travel patterns have evolved and whether current volumes are aligned with historical expectations. Raw reporting-period data is difficult to compare when period lengths differ, modes have incomplete historical coverage, or financial-year identifiers are inconsistent.

This project creates a single analytical view to help answer six questions:

1. How has network-wide passenger demand changed across financial years?
2. Which transport modes account for the largest proportion of reported journeys?
3. Where do seasonal demand patterns emerge?
4. How far has demand recovered relative to the pre-pandemic network?
5. Is current-year demand above or below a comparable seasonal baseline?
6. How complete and reliable is the underlying data?

The intended audiences are transport planners, operations teams, business intelligence analysts and other stakeholders exploring urban mobility.

## Data and scope

**Source:** Transport for London, via London Datastore — [Public Transport Journeys by Type of Transport](https://data.london.gov.uk/dataset/public-transport-journeys-by-type-of-transport-ep8ow).

| Attribute | Description |
|---|---|
| Observation grain | One reporting period × one transport mode |
| Coverage | FY 2010/11 through partial FY 2026/27 |
| Full-year comparison | 13 reporting periods per financial year |
| Mode categories | Bus, Underground, TfL Rail / Elizabeth Line, Overground, DLR, Tram and Cable Car |
| Observations | 1,512 period-mode records; 1,479 available, 33 missing |
| Analysis snapshot | December 2026 portfolio report |
| Source licence | Open Government Licence v2, as documented in the project |

Journey counts are not unique individuals, and reporting periods are not equivalent to calendar months. Figures reflect the supplied snapshot, not live TfL data.

## Power BI report

All six pages are shown below using images from the exported Power BI report. [Open the complete PDF](assets/report/london_transport_intelligence_report.pdf).

### 1. Executive overview

![Executive overview — annual demand trend, key metrics and modal journey volumes](assets/report/01-executive-overview.png)

The executive overview consolidates network-wide demand, year-on-year change, recovery towards the 2018/19 benchmark and a ranking of modes by passenger journeys.

- FY 2025/26 recorded **3.53 billion** journeys.
- The network reached **88.28%** of 2018/19 recorded demand.
- Journeys declined **1.59%** relative to the preceding full year.
- The annual series excludes partial FY 2026/27 from the full-year trend.

### 2. Transport modes

![Transport modes — yearly slicer, journey volumes and modal share](assets/report/02-transport-modes.png)

The transport modes page allows financial-year comparisons with a common filter context. FY 2025/26 is the default, with **100% recorded observation completeness** and approximately **9.68 million daily journeys**.

| Mode | FY 2025/26 journeys | Share of recorded journeys |
|---|---:|---:|
| Bus | 1,784,200,000 | 50.51% |
| Underground | 1,204,200,000 | 34.09% |
| TfL Rail / Elizabeth Line | 242,200,000 | 6.86% |
| Overground | 190,000,000 | 5.38% |
| DLR | 90,700,000 | 2.57% |
| Tram | 19,900,000 | 0.56% |
| Cable Car | 1,400,000 | 0.04% |
| **Total** | **3,532,600,000** | **100%** |

*Shares calculated from the report's exact totals and rounded independently. Bus and Underground together account for **84.59%**.*

### 3. Historical trends

![Historical trends — period-level demand and seasonality with weighted daily averages](assets/report/03-historical-trends.png)

This page analyses passenger volumes across the entire available reporting history, with filters for financial year and mode.

- **58.77693 billion** journeys are recorded across the source coverage.
- Daily demand is normalised using reporting-period lengths to avoid treating unequal periods as identical.
- The 2020/21 disruption stands out clearly in the time series.
- The seasonality chart separates reporting periods 01–13; the all-history view shows a comparatively low daily average in period 10.
- Early gaps in modal coverage can affect aggregate comparisons.

### 4. Pandemic and recovery

![Pandemic and recovery — pre-pandemic, pandemic-low and latest full-year comparison](assets/report/04-pandemic-recovery.png)

| Benchmark financial year | Reported journeys |
|---|---:|
| FY 2018/19 — pre-pandemic benchmark | 4,001,630,000 |
| FY 2020/21 — pandemic low | 1,287,370,000 |
| FY 2025/26 — latest complete year | 3,532,600,000 |

The pandemic-low year was **67.83% below** the pre-pandemic benchmark. By FY 2025/26, the remaining demand gap was **469.03 million journeys (−11.72%)**.

#### Recovery by transport mode

| Transport mode | FY 2018/19 | FY 2025/26 | Change |
|---|---:|---:|---:|
| TfL Rail / Elizabeth Line | 55,300,000 | 242,200,000 | +337.97% |
| Cable Car | 1,330,000 | 1,400,000 | +5.26% |
| Overground | 189,500,000 | 190,000,000 | +0.26% |
| Underground | 1,384,700,000 | 1,204,200,000 | −13.04% |
| Bus | 2,220,400,000 | 1,784,200,000 | −19.65% |
| DLR | 121,600,000 | 90,700,000 | −25.41% |
| Tram | 28,800,000 | 19,900,000 | −30.90% |
| **Network** | **4,001,630,000** | **3,532,600,000** | **−11.72%** |

> The TfL Rail / Elizabeth Line comparison is not like-for-like: service expansion changed the scope of the category. Its growth cannot be attributed solely to recovery in demand. Other modes may also have experienced service changes.

### 5. Demand planning

![Demand planning — actual versus seasonal baseline and reporting-period variance](assets/report/05-demand-planning.png)

The planning baseline is the mean of the equivalent reporting period in FY 2023/24, FY 2024/25 and FY 2025/26. The YTD comparison uses only periods with recorded FY 2026/27 actuals (01–08 in this snapshot).

| FY 2026/27 YTD measure | Result |
|---|---:|
| Actual journeys | 2.19230 billion |
| Matched seasonal baseline | approximately 2.18922 billion |
| Absolute variance | +3.08 million |
| Percentage variance | +0.14% |

Overall passenger demand was closely aligned with the historical seasonal baseline. The page also visualises positive and negative deviations at reporting-period level, supporting further investigation rather than relying solely on a cumulative number.

The baseline is a transparent planning reference, **not a trained machine-learning forecast**. Period length can influence comparisons based on reported totals.

### 6. Data quality and audit

![Data quality and audit — observation completeness, source ID corrections and day-count discrepancies](assets/report/06-data-quality-audit.png)

| Audit metric | Result |
|---|---:|
| Source-mode observations | 1,512 |
| Available observations | 1,479 |
| Missing observations | 33 |
| Overall completeness | 97.82% |
| Corrected source period IDs | 13 |
| Source day-count discrepancies | 6 |

Original and corrected period identifiers are retained so corrections remain traceable. Period days are derived from published dates, and differences from the source day count are flagged. Some records have both types of exception: the counts should not simply be added together.

The page displays completeness by transport mode and by reporting year alongside a detailed audit table.

---

## Key findings and recommendations

| Insight supported by the report | Potential business application |
|---|---|
| Demand remains 469.03 million journeys below FY 2018/19 | Track recovery regularly and investigate the drivers of the remaining gap. |
| Bus and Underground account for 84.59% of FY 2025/26 journeys | Prioritise detailed capacity and service-demand monitoring for the two largest modes. |
| Network demand fell 1.59% year-on-year | Monitor whether the fall persists; investigate by mode and period rather than assuming a cause. |
| Recovery varies significantly by mode | Develop mode-specific performance comparisons, accounting for network and timetable changes. |
| YTD demand is 0.14% above the matched baseline | Use period-level variance alerts as a starting point for demand planning. |
| 33 observations are missing; source metadata also contains anomalies | Maintain validation rules, completeness reporting and an auditable record of corrections. |

These are analytical opportunities, not evidence of operational changes or realised cost savings. Additional capacity, service frequency, reliability, revenue and cost data would be required for resource-allocation decisions.

## Technical architecture

The project combines data preparation, a relational warehouse, a semantic model and a business-facing dashboard.

```mermaid
flowchart LR
    A["TfL / London Datastore"] --> B["Source preparation and quality checks"]
    B --> C["SQL Server: PAT_TransportDW"]
    C --> D["Power Query: import and audit fields"]
    D --> E["Power BI semantic model"]
    E --> F["DAX measures"]
    F --> G["Six analytical report pages"]
```

| Technology | Role |
|---|---|
| Python | Data preparation and transformation in the project workflow |
| SQL Server | Relational warehouse for periods, modes and passenger-journey facts |
| Power Query (M) | Read-only imports and derived reporting labels/audit status |
| Power BI Desktop | Semantic modelling and interactive visual reporting |
| DAX | KPI calculations, time comparisons, completeness and planning baselines |
| Power BI Project (PBIP) | Source-controlled report and model definitions |

The supplied final PBIP contains the report and model definitions, not the original ETL scripts or a restored SQL database.

## Data model

A star schema separates reporting-calendar and transport-mode attributes from passenger-journey observations. The model uses two one-direction dimension-to-fact relationships.

```mermaid
erDiagram
    DimReportingPeriod ||--o{ FactPassengerJourneys : PeriodKey
    DimTransportMode ||--o{ FactPassengerJourneys : ModeKey
    DimReportingPeriod {
        int PeriodKey PK
        string PeriodID
        string SourcePeriodID
        string FinancialYear
        int ReportingPeriod
        date PeriodStart
        date PeriodEnd
        int DaysInPeriod
        int SourceDaysInPeriod
        string AuditStatus
    }
    DimTransportMode {
        int ModeKey PK
        string TransportMode
    }
    FactPassengerJourneys {
        int FactKey PK
        int PeriodKey FK
        int ModeKey FK
        decimal JourneysMillions
        int Journeys
        boolean DataAvailable
    }
```

| Table | Purpose |
|---|---|
| `DimReportingPeriod` | Fiscal year, period number, date boundaries and original versus corrected metadata |
| `DimTransportMode` | Seven transport-mode categories |
| `FactPassengerJourneys` | Journey totals and availability flags at period-mode grain |

## DAX and analytical methodology

The semantic model contains **44 DAX measures**, including display-specific measures. Selected calculations from the model:

```dax
Reported Journeys =
SUM(FactPassengerJourneys[Journeys])

Journeys (billions) =
DIVIDE([Reported Journeys], 1000000000)

Recovery Rate =
DIVIDE([Latest Full FY Journeys], [Pre-pandemic Journeys])

Latest FY YoY =
DIVIDE(
    [Latest Full FY Journeys] - [Previous Full FY Journeys],
    [Previous Full FY Journeys]
)

Reporting Completeness =
DIVIDE([Available Observations], [Fact Observations])
```

**Daily demand:** Reported journeys divided by the actual number of calendar days for periods with available observations.

```dax
Average Daily Journeys =
DIVIDE(
    [Reported Journeys],
    SUMX(
        FILTER(
            VALUES(DimReportingPeriod[PeriodKey]),
            CALCULATE([Available Observations]) > 0
        ),
        CALCULATE(MAX(DimReportingPeriod[DaysInPeriod]))
    )
)
```

**Demand planning:** Each current-year period is compared with the mean of the corresponding period in the three preceding full financial years. The matched baseline sums only periods with an available current-year actual.

```dax
Planning Baseline =
AVERAGEX(
    {"23/24", "24/25", "25/26"},
    VAR FY = [Value]
    RETURN
        CALCULATE(
            [Reported Journeys],
            REMOVEFILTERS(DimReportingPeriod[FinancialYear]),
            DimReportingPeriod[FinancialYear] = FY
        )
)

Matched planning baseline =
SUMX(
    FILTER(
        VALUES(DimReportingPeriod[ReportingPeriod]),
        NOT ISBLANK(CALCULATE([FY 26/27 Actual]))
    ),
    CALCULATE([Planning Baseline])
)

Planning Variance % =
DIVIDE([Planning Variance], [Matched planning baseline])
```

These explicit definitions distinguish cumulative reported journeys, weighted daily demand, full-year recovery and matched-period variance.

## Running the project

### Repository structure

The following layout combines the final PBIP project with this documentation and its supplied assets:

```text
PAT-London-Transport-Intelligence/
├── README.md
├── README.txt
├── PAT_Transport.pbip
├── PAT_Transport.Report/
├── PAT_Transport.SemanticModel/
└── assets/
    ├── cover.png
    ├── summary.png
    └── report/
        ├── 01-executive-overview.png
        ├── 02-transport-modes.png
        ├── 03-historical-trends.png
        ├── 04-pandemic-recovery.png
        ├── 05-demand-planning.png
        ├── 06-data-quality-audit.png
        └── london_transport_intelligence_report.pdf
```

### Open the static report

For a quick portfolio review, use the six screenshots above or [download the complete exported report](assets/report/london_transport_intelligence_report.pdf). Power BI Desktop is not required to view the PDF.

### Open and refresh the interactive report

1. Obtain the final PBIP project archive and extract it into a local folder, retaining the report and semantic-model sibling folders.
2. Open `PAT_Transport.pbip` in Power BI Desktop on Windows.
3. Ensure the SQL Server database contains `dbo.DimReportingPeriod`, `dbo.DimTransportMode`, and `dbo.FactPassengerJourneys`.
4. Update the SQL Server and database names in Power Query data-source settings/queries to match your environment. The original model targets the author's local `PAT_TransportDW` database.
5. Select an appropriate authentication method for your authorised SQL Server instance, then refresh the model.
6. Review the KPI values and export fresh PDF/screenshots if needed.

The PBIP uses read-only SQL imports and does not include credentials or cached data. A local database with the compatible schema and underlying data is required for refresh. There is no need to rerun ETL on a database that already contains the validated tables.

## Limitations and interpretation

- This is an independent analytical case study, not an official TfL dashboard or a live feed.
- FY 2026/27 is partial; comparisons with full historical years use matched periods where appropriate.
- Historical coverage varies by mode. Missing observations are not assumed to be zero passenger demand.
- The Elizabeth Line expansion means historical modal comparisons are not completely like-for-like.
- Seasonal baselines use the three preceding financial years; they do not provide confidence intervals or measure causal effects.
- The project measures reported demand, not unique passengers, fare revenue, service reliability, available capacity or profit.
- The PDF and screenshots are the supplied export taken before final cosmetic polishing of the PBIP; the final project notes state that the underlying measures and findings were unchanged. Refreshing and exporting the final PBIP locally is required to capture the final visual styling.

## Data attribution

Source: Transport for London, via London Datastore, [Public Transport Journeys by Type of Transport](https://data.london.gov.uk/dataset/public-transport-journeys-by-type-of-transport-ep8ow). Source data used under the Open Government Licence v2 as documented in the project. See the source's applicable terms for reuse.

The project is an independent PAT portfolio demonstration and is not affiliated with, endorsed by or commissioned by Transport for London.

## About PAT

**PARTHA Analytics and Technology (PAT)** — *We create business value from data.*

We focus on business intelligence, Power BI reporting, data analytics, data engineering, analytics consulting and outsourcing, alongside professional training and mentoring.

Developed by **Debodip Chowdhury**, with an MSc in Financial Technology with Data Science and Microsoft PL-300 and DP-600 certifications.

- Website: [parthanalytics.co.uk](https://parthanalytics.co.uk/)
- YouTube: [PARTHA Analytics and Technology](https://www.youtube.com/@PARTHANALYTICS)
- LinkedIn: [PARTHA Analytics and Technology](https://www.linkedin.com/company/partha-analytics-technology/)
- GitHub: [debodip-cloud](https://github.com/debodip-cloud)
- Portfolio: [Debodip Chowdhury](https://debodip-cloud.github.io/Debodip.github.io/)

---

**PARTHA Analytics and Technology | Business Intelligence • Analytics • Data Value**
