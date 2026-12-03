# Sprint 1 data sources

| Indicator | Official identifier | Frequency and unit |
| --- | --- | --- |
| [Consumer Price Index (CPI)][cpi] | Table `18-10-0004-01`, WDS product ID `18100004` | Monthly, unadjusted index, `2002=100` for Canada all-items |
| [Labour Force Survey (LFS)][lfs] | Table `14-10-0287-01`, WDS product ID `14100287` | Monthly, units vary by series and statistic |
| [Target for the overnight rate][policy] | Valet series `V39079` | Business daily, percent |
| [US dollar exchange rate][fx] | Valet series `FXUSDCAD` | Business daily average, Canadian dollars per US dollar |

## Statistics Canada

Use `GET https://www150.statcan.gc.ca/t1/wds/rest/getFullTableDownloadCSV/{pid}/en` with the eight-digit product ID. Check that the JSON `status` is `SUCCESS`, then download the ZIP at the URL in `object`. Each English ZIP contains `{pid}.csv` and `{pid}_MetaData.csv`. Both tables are published monthly. The full downloads are updated at 08:30 ET on their scheduled release dates. [Web Data Service][wds] · [Full table CSV guide][csv] · [Release calendar][calendar]

| Field | Meaning |
| --- | --- |
| `REF_DATE` | Reference month in `YYYY-MM` format |
| `GEO`, `DGUID` | Geographic label and identifier |
| `VECTOR`, `COORDINATE` | Time series identifier and dimension-member coordinate. Within one snapshot, `VECTOR` and `REF_DATE` identify an observation. |
| `VALUE`, `DECIMALS` | Published value and precision. The decimal point is already applied. |
| `UOM`, `UOM_ID`, `SCALAR_FACTOR`, `SCALAR_ID` | Unit and scale, including counts reported in thousands |
| `STATUS`, `SYMBOL`, `TERMINATED` | Value availability or quality, provisional or revised value, and termination marker |

- **CPI.** The table adds `Products and product groups`. For the national headline index, select `GEO=Canada` and `Products and product groups=All-items`. The downloaded January 2025 row has `VECTOR=v41690973` and `VALUE=161.3`. This is an index level. Year-over-year inflation is derived from the index for the same month in the prior year. [CPI table][cpi] · [CPI methodology][cpi-method]
- **LFS.** The table adds `Labour force characteristics`, `Gender`, `Age group`, `Statistics` and `Data type`. For the headline national unemployment rate, select `GEO=Canada` and set those five fields to `Unemployment rate`, `Total - Gender`, `15 years and over`, `Estimate` and `Seasonally adjusted`, respectively. The downloaded January 2025 row has `VECTOR=v2062815` and `VALUE=6.7` percent. Seasonally adjusted LFS history can be revised, so retain each retrieved snapshot. [LFS table][lfs] · [LFS guide][lfs-guide]

Read the English data CSV as UTF-8 with optional BOM. Interpret a blank `VALUE` as missing and keep its flags. The LFS snapshot included blank values with `STATUS=..` (unavailable for the reference period) and `STATUS=x` (suppressed). A numeric value may also have a flag. Use the archive metadata to interpret it and preserve published zeros. [Full table CSV guide][csv]

## Bank of Canada

Use `GET https://www.bankofcanada.ca/valet/observations/{series}/json` with `start_date` and `end_date` in `YYYY-MM-DD` format for historical retrieval, or `recent=2` for a small live check. No API key is required. The response includes `terms.url`, `seriesDetail[series]` and `observations`. Each observation contains `d` (the date) and `{series}.v` (a decimal string). Parse values by series ID and use the supplied dates when ordering observations. [Valet API][valet] · [Valet how-to guide][valet-guide]

These example observations come from separate API responses.

```json
[
  {"d": "2025-01-30", "V39079": {"v": "3.00"}},
  {"d": "2025-01-30", "FXUSDCAD": {"v": "1.4414"}}
]
```

- **Policy rate.** Valet reports the overnight target as a business-daily series. The Bank has eight scheduled decision dates each year. Use the series observation date for the daily value. For example, the decision announced on January 29, 2025 first appeared as `3.00` on January 30 in the downloaded series. [Policy interest rate][policy] · [January 2025 decision][policy-example]
- **USD/CAD.** The value is the number of Canadian dollars per US dollar. The Bank publishes its indicative daily average by 16:30 ET on business days, with possible delays. [Daily exchange rates][fx]

Both series omitted weekend dates and returned `observations: []` with HTTP 200 for a weekend-only range. The HTTP response may be valid even when it contains no observations. Preserve gaps for weekends and holidays. If an observation has an absent, null or blank value, keep it missing and preserve the raw response. [Valet API][valet] · [FX publication background][fx-background]

## Licensing and attribution

- **Statistics Canada.** Follow the Open Licence's applicable notice for direct reproduction or a value-added product. Include the agency, table name and reference date or period in the notice. [Statistics Canada Open Licence][statcan-licence]
- **Bank of Canada.** Attribute the Bank, identify the series and indicate any changes. The terms require accurate reproduction and a notice to prospective buyers when using the content in a paid service. For example, `Source: Bank of Canada, Valet series FXUSDCAD (USD/CAD)`. [Bank of Canada Terms of Use][boc-terms]

## Access verification

Checked on December 3, 2026. Both WDS requests returned HTTP 200 with `status=SUCCESS`. The two returned ZIP URLs downloaded with HTTP 200. Both archives passed ZIP integrity checks, and the expected data and metadata files were opened. Both Valet endpoints returned HTTP 200 with series metadata and four numeric observations for January 28–February 2, 2025. Separate weekend-only requests returned HTTP 200 with an empty list.

| Source | Reproduce the request | Observed result |
| --- | --- | --- |
| CPI | [WDS lookup][cpi-wds], then [returned ZIP][cpi-zip] | `18100004.csv` and `18100004_MetaData.csv`, 1,156,923 data rows |
| LFS | [WDS lookup][lfs-wds], then [returned ZIP][lfs-zip] | `14100287.csv` and `14100287_MetaData.csv`, 5,484,510 data rows |
| Overnight target | [Valet historical request][policy-api] | Four observations, January 28–31 |
| USD/CAD | [Valet historical request][fx-api] | Four observations, January 28–31 |

US-004 and US-005 can use these endpoints to retrieve the original ZIP and JSON bytes for Bronze storage under US-006. Use a bounded Valet date range for backfills and stream the full Statistics Canada archives to avoid loading the expanded tables into memory.

[cpi]: https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000401
[cpi-method]: https://www.statcan.gc.ca/en/subjects-start/prices_and_price_indexes/consumer_price_indexes/faq
[lfs]: https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1410028701
[lfs-guide]: https://publications.gc.ca/collections/collection_2025/statcan/71-543-g2025001-eng.pdf#page=28
[policy]: https://www.bankofcanada.ca/core-functions/monetary-policy/key-interest-rate/
[policy-example]: https://www.bankofcanada.ca/2025/01/fad-press-release-2025-01-29/
[fx]: https://www.bankofcanada.ca/rates/exchange/daily-exchange-rates/
[fx-background]: https://www.bankofcanada.ca/rates/exchange/background-information-on-foreign-exchange-rates/
[wds]: https://www.statcan.gc.ca/en/developers/wds
[csv]: https://www.statcan.gc.ca/en/developers/csv/user-guide
[calendar]: https://www150.statcan.gc.ca/n1/dai-quo/cal1-eng.htm
[valet]: https://www.bankofcanada.ca/valet/docs
[valet-guide]: https://www.bankofcanada.ca/valet-api-how-to/
[statcan-licence]: https://www.statcan.gc.ca/en/terms-conditions/open-licence
[boc-terms]: https://www.bankofcanada.ca/terms/
[cpi-wds]: https://www150.statcan.gc.ca/t1/wds/rest/getFullTableDownloadCSV/18100004/en
[lfs-wds]: https://www150.statcan.gc.ca/t1/wds/rest/getFullTableDownloadCSV/14100287/en
[cpi-zip]: https://www150.statcan.gc.ca/n1/tbl/csv/18100004-eng.zip
[lfs-zip]: https://www150.statcan.gc.ca/n1/tbl/csv/14100287-eng.zip
[policy-api]: https://www.bankofcanada.ca/valet/observations/V39079/json?start_date=2025-01-28&end_date=2025-02-02
[fx-api]: https://www.bankofcanada.ca/valet/observations/FXUSDCAD/json?start_date=2025-01-28&end_date=2025-02-02
