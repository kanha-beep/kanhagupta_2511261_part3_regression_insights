# kanhagupta_11234_part3_regression_insights

This repository contains the completed submission for Part 3: Regression-Based Business Insights and Model Interpretation.

## Business Problem Summary

The business problem is to understand which factors appear most strongly associated with monthly sales across stores in a retail chain. Leadership wants to know whether actions such as increasing marketing spend, improving inventory availability, changing discount strategy, reallocating staff, or prioritizing certain store types and regions are likely to matter most.

## Dataset Description

The source dataset is `business_regression_data.xlsx` and contains monthly store-level observations. Each row represents one store in one month and includes commercial, operational, and store-context variables such as:

- `marketing_spend`
- `footfall`
- `avg_discount_pct`
- `staff_count`
- `inventory_availability_pct`
- `competitor_distance_km`
- `holiday_flag`
- `customer_rating`
- `region`
- `store_type`
- `monthly_sales`
- `monthly_profit`

## Dependent And Independent Variables

### Dependent Variable

- `monthly_sales`

### Independent Variables Considered

- `marketing_spend`
- `footfall`
- `avg_discount_pct`
- `staff_count`
- `inventory_availability_pct`
- `competitor_distance_km`
- `holiday_flag`
- `customer_rating`
- `region`
- `store_type`

### Variables Not Used As Drivers

- `store_id` was treated as an identifier, not a useful driver
- `monthly_profit` was not used as an independent variable because it is another business outcome rather than a clean sales driver

## Regression Approach

The regression approach used three stages:

1. Review and prepare the dataset.
2. Run at least two simple linear regression models with `monthly_sales` as the dependent variable.
3. Run one multiple regression model with several numerical drivers plus dummy variables for categorical factors.

The simple regression models used:

- `monthly_sales ~ footfall`
- `monthly_sales ~ marketing_spend`

The multiple regression model used:

- `monthly_sales ~ marketing_spend + footfall + avg_discount_pct + staff_count + inventory_availability_pct + competitor_distance_km + holiday_flag + customer_rating + region dummies + store_type dummies`

## Dummy Variable Approach

Categorical variables were converted into dummy variables for the multiple regression.

### Region

- dummy variables created: `region_North`, `region_South`, `region_West`
- reference category: `East`

### Store Type

- dummy variables created: `store_type_High Street`, `store_type_Mall`, `store_type_Residential`
- reference category: `Airport`

One category was dropped from each set so the regression would avoid perfect multicollinearity.

## Model Comparison Summary

### Simple Regression: Footfall

- strongest simple model
- `R-squared = 0.736`
- very useful as a direct traffic-based sales signal

### Simple Regression: Marketing Spend

- weaker simple model
- `R-squared = 0.167`
- useful directionally, but not strong enough on its own

### Multiple Regression

- best overall explanatory model
- `R-squared = 0.855`
- combines demand, operational, and store-context drivers

## Final Model Selected

The final model selected is the **multiple regression model**.

It was selected because it explains the most variation in monthly sales and is the most practical for leadership decision-making.

## Business Recommendation

The strongest sales associations come from:

- `footfall`
- `marketing_spend`
- `staff_count`
- `inventory_availability_pct`

Leadership should focus on:

- increasing qualified store traffic
- protecting inventory availability
- aligning staffing with store opportunity
- using marketing as a supporting lever
- applying discounts selectively instead of treating them as the main growth tool

## Assumptions And Limitations

- regression identifies association, not automatic causation
- some store-month outcomes are influenced by local factors not available in the dataset
- missing values caused a small number of rows to be excluded from the multiple regression
- some coefficients, especially discount and competitor-distance effects, require careful business interpretation
- results should guide prioritization, not be treated as perfect causal proof

## Screenshots Included

The repository includes the required evidence screenshots:

- `screenshots/simple_regression_output.png`
- `screenshots/multiple_regression_output.png`
- `screenshots/residuals_preview.png`
- `screenshots/model_comparison_preview.png`

## Repository Structure

```text
part3_regression_insights/
|-- data/
|   `-- business_regression_data.xlsx
|-- analysis/
|   |-- regression_workbook.xlsx
|   |-- model_comparison.md
|   `-- residual_analysis.md
|-- outputs/
|   |-- regression_summary.xlsx
|   |-- final_recommendation.md
|   `-- model_equations.md
|-- screenshots/
|   |-- simple_regression_output.png
|   |-- multiple_regression_output.png
|   |-- residuals_preview.png
|   `-- model_comparison_preview.png
`-- README.md
```
"# kanhagupta_2511261_part3_regression_insights" 
