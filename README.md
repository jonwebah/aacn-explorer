# AACN Program Explorer

An interactive explorer of national enrollment data from the **American Association of Colleges of Nursing (AACN)** annual survey of baccalaureate and graduate nursing programs, fall 2002–2025. It's a companion to the [RN Survey Explorer](https://github.com/jonwebah/nssrn-survey-explorer).

You can chart, by program (entry-level BSN, RN-to-BSN, master's, DNP, PhD):
- **Measures:** enrollment, graduates, program counts, AACN's yearly % change, qualified applications turned away, the RN-to-BSN share of baccalaureate students and graduates, and survey coverage.
- **Views:** actual values, or cumulative growth since the first year in the chosen range.
- **Controls:** a year-range slider, a toggle for each program (or "only" one), and a log scale.

The page is one self-contained `index.html` with the data embedded. The same data is also in `data/aacn_national.csv`.

## Data
Every filled point appears in a free AACN publication: the "Annual State of the Schools" section of AACN annual reports (fall 2004–2021), the Highlights one-pagers (2022–2024), press releases and fact sheets. The `source` column names the document for each value.

Hollow points (`quality = E`) are estimates for RN-to-BSN enrollment in 2004, 2005, 2007 and 2015. AACN printed only a percent or student-count change for those years, so each estimate starts from a published count. The `source` column explains each one. Two entry-level BSN percent changes (`quality = C`) were read off an AACN chart.

Totals cover responding schools only (about 85–92%). AACN's percent changes compare only the schools that reported in both years. AACN does not survey ADN programs.

## Rebuild
```
cd tools
python3 build_data.py        # writes aacn_national_v4.csv
python3 build_site.py <path to nssrn index.html> page.html aacn_national_v4.csv ..
```
`build_site.py` reuses the RN Survey Explorer's page header and theme so the two sites match.
