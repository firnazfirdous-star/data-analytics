# DAX Measures & Context Notes

Dataset: Power BI Sample – `financials` + `Calendar = CALENDARAUTO()`.

## 1. CALCULATE() Filter on a Measure
```dax
Total Sales = SUM(financials[Sales])

Canada Sales =
CALCULATE(
    [Total Sales],
    financials[Country] = "Canada"
)
```
Overrides the filter context on `Country` so `[Total Sales]` evaluates only for `"Canada"`.

## 2. YTD Sales with DATESYTD()
```dax
Sales YTD =
CALCULATE(
    [Total Sales],
    DATESYTD('Calendar'[Date])
)
```
Restricts evaluation to dates from the start of the year through the active date in `Calendar[Date]`.

## 3. Running Total with EARLIER() (Calculated Column)
```dax
Running Total Sales =
CALCULATE(
    SUM(financials[Sales]),
    FILTER(
        financials,
        financials[Date] <= EARLIER(financials[Date])
    )
)
```
Uses `EARLIER()` to capture the outer row's `Date` inside a calculated column's row context.

## 4. Profit Margin % (Calculated Column)
```dax
Profit Margin % =
DIVIDE(
    financials[Profit],
    financials[Sales]
)
```
Calculates row-level margin safely with `DIVIDE()` to avoid divide-by-zero errors.

## 5. Context Transition: Row Context vs. Filter Context
- **Row context:** Current-row pointer in calculated columns and iterators; does not filter related tables on its own.
- **Filter context:** Active filters from visuals, slicers, or `CALCULATE()` arguments.
- **Context transition:** `CALCULATE()` inside a row context turns that row's values into filter context so relationships and measures apply.