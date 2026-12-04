# Cross-Country Inflation Analysis

A small Python project exploring annual consumer price inflation in eight selected countries from 1976 to 2025.

The project uses data from the World Bank's World Development Indicators (WDI), indicator **Inflation, consumer prices (annual %)** (`FP.CPI.TOTL.ZG`). It demonstrates a simple workflow for downloading public data, preparing it with Pandas, calculating descriptive statistics, and visualizing historical trends with Matplotlib.

## Project overview

The analysis covers:

- China
- Germany
- India
- Iran
- Japan
- South Korea
- Türkiye
- United States

The main questions are:

- How have annual consumer price inflation rates changed over time in these countries?
- How do the countries differ in their observed inflation rates?
- What do simple descriptive statistics show for each country?

This is a descriptive data-analysis project. It does not attempt to explain the causes of inflation or make forecasts.

## Data source

- **Provider:** World Bank, World Development Indicators
- **Indicator:** Inflation, consumer prices (annual %)
- **Indicator code:** `FP.CPI.TOTL.ZG`
- **Original source identified in the indicator metadata:** International Financial Statistics database, International Monetary Fund (IMF)
- **Period analyzed:** 1976–2025
- **Countries:** 8

The indicator measures the annual percentage change in the consumer price index. See the [World Bank indicator page](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG) and its [metadata](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/FP.CPI.TOTL.ZG).

The World Bank's data terms generally provide datasets under CC BY 4.0 unless an indicator is specifically identified otherwise. The indicator metadata lists CC BY 4.0. Please retain the source attribution when reusing the data. See the [World Bank data terms](https://data.worldbank.org/summary-terms-of-use) and [license information](https://datacatalog.worldbank.org/public-licenses).

## Requirements

- Python 3
- pandas
- matplotlib
- requests

## How to run the project

### 1. Clone or download the repository

```bash
git clone https://github.com/ehsanjokaar/cross-country-inflation-analysis.git
cd cross-country-inflation-analysis
```

### 2. Install the required packages

```bash
pip install -r requirements.txt
```

### 3. Download the data

Run the data-fetching script from the project root:

```bash
python scripts/fetch_data.py
```

The script retrieves the selected indicator for the eight countries from the World Bank API and saves the raw API response to:

```text
data/inflation_raw.json
```

If you already have this file, you can use it without downloading the data again.

### 4. Run the notebook

Open:

```text
notebooks/inflation_analysis.ipynb
```

Run the notebook cells in order. The notebook reads `data/inflation_raw.json`, prepares the data, calculates country-level descriptive statistics, and creates the charts and CSV summary in the `output/` directory.

## Analysis and outputs

The notebook produces:

1. **Combined line chart** — annual inflation rates for all selected countries in one figure.
2. **Country-by-country charts** — one subplot for each country, making individual trends easier to inspect.
3. **Country summary statistics** — number of valid observations, mean, median, minimum, maximum, and standard deviation for each country.

The summary table is saved as:

```text
output/country_summary_statistics.csv
```

The charts are saved as:

```text
output/inflation_trends_combined.png
output/inflation_trends_by_country.png
```

## Interpretation and limitations

The analysis provides a historical overview of annual consumer price inflation for the selected countries. The combined line chart shows differences in magnitude, while the country-by-country charts make individual patterns easier to inspect.

Keep the following limitations in mind:

1. **Missing values:** Some country-year observations have no reported inflation value. They are retained as missing and excluded from the relevant statistical calculations.
2. **Unequal coverage:** Country averages may be based on different numbers of observations. Check the `observations` column before comparing averages.
3. **Descriptive analysis:** The charts and statistics describe patterns; they do not identify causes or establish relationships between economic variables.
4. **Country comparability:** Differences in national economic conditions and measurement contexts are not examined in this project.
5. **Data revisions:** World Bank indicators can be updated. Re-running `fetch_data.py` later may produce updated values.

No missing values are filled, and no causal or predictive claims are made.

## Reproducibility

To reproduce the analysis:

1. Install the packages listed in `requirements.txt`.
2. Run `python scripts/fetch_data.py` to download or refresh the source data.
3. Open `notebooks/inflation_analysis.ipynb`.
4. Run all notebook cells in order.

The API data may change when the provider updates its database. Therefore, a later download may not produce exactly the same values as an earlier run.

## License and attribution

The original code in this repository is released under the MIT License. This license does not replace or override the terms that apply to the World Bank dataset.

Data source attribution:

> World Bank, World Development Indicators, “Inflation, consumer prices (annual %),” indicator `FP.CPI.TOTL.ZG`. Original source identified in the indicator metadata: International Financial Statistics database, International Monetary Fund (IMF).

Data are subject to the applicable [World Bank terms of use](https://data.worldbank.org/summary-terms-of-use) and the indicator's stated license.

## Author

**Ehsan Jokar**

GitHub: [@ehsanjokaar](https://github.com/ehsanjokaar)
