# Model Comparison

## Objective

Identify which factors are most strongly associated with `monthly_sales` across stores and compare multiple one-variable regressions against a broader multiple regression model.

## Models Tested

### 1. Simple Regression: Footfall

- Dependent variable: `monthly_sales`
- Predictor: `footfall`
- Equation: `monthly_sales = 446410.58 + 35.68*footfall`
- R-squared: 0.736
- Adjusted R-squared: 0.735
- RMSE: 53,373.74
- Coefficient: 35.68
- Approx. p-value: 0

Interpretation: footfall alone explains about 73.6% of sales variation, making it the strongest single-variable predictor in the dataset.

Business interpretation:

- Higher footfall is strongly associated with higher monthly sales.
- The variable looks very useful as a standalone business signal because both the fit and the coefficient significance are strong.

### 2. Simple Regression: Marketing Spend

- Dependent variable: `monthly_sales`
- Predictor: `marketing_spend`
- Equation: `monthly_sales = 560777.35 + 2.13*marketing_spend`
- R-squared: 0.167
- Adjusted R-squared: 0.165
- RMSE: 94,846.03
- Coefficient: 2.13
- Approx. p-value: 1.332e-15

Interpretation: marketing spend alone explains about 16.7% of sales variation. It is directionally useful, but much weaker than footfall as a single predictor.

Business interpretation:

- Higher marketing spend is associated with higher monthly sales.
- The variable appears useful, but it should be interpreted as a supporting lever rather than the best standalone predictor.

### 3. Multiple Regression

- Dependent variable: `monthly_sales`
- Predictors: marketing spend, footfall, average discount, staff count, inventory availability, competitor distance, holiday flag, customer rating, region, and store type
- Equation: `monthly_sales = 103558.53 + 1.23*marketing_spend + 27.11*footfall - 30937.30*avg_discount_pct + 3721.22*staff_count + 2785.92*inventory_availability_pct - 3524.84*competitor_distance_km + 14036.15*holiday_flag + 12753.27*customer_rating + 13670.89*region_North + 24922.29*region_South + 28392.34*region_West - 23957.29*store_type_High Street - 11865.73*store_type_Mall - 42601.35*store_type_Residential`
- R-squared: 0.855
- Adjusted R-squared: 0.848
- RMSE: 40,068.59

Interpretation: the multiple regression explains about 85.5% of sales variation and materially improves fit over the simple model.

## Required Comparison Table

| Model name | Variables used | R-squared | Significant variables | Business usefulness | Limitations |
| --- | --- | --- | --- | --- | --- |
| Simple regression: footfall | DV: monthly_sales; IV: footfall | 0.736 | footfall (p < 0.05) | Very useful as a fast traffic-based sales indicator | Does not control for marketing, staffing, inventory, region, or store type |
| Simple regression: marketing_spend | DV: monthly_sales; IV: marketing_spend | 0.167 | marketing_spend (p < 0.05) | Useful for directional budget discussion, but weaker than footfall | Cannot separate spend effects from store demand, operations, or segment mix |
| Multiple regression | DV: monthly_sales; IVs: marketing_spend, footfall, avg_discount_pct, staff_count, inventory_availability_pct, competitor_distance_km, holiday_flag, customer_rating, region dummies, store_type dummies | 0.855 | marketing_spend, footfall, staff_count, inventory_availability_pct, competitor_distance_km, holiday_flag, customer_rating, region_North, region_South, region_West, store_type_High Street, store_type_Residential | Best decision-making model because it combines operational and store-context drivers | Still does not capture every local event, execution issue, or competitor action |

## Correlation View

Top raw correlations with monthly sales:

| driver | correlation_with_monthly_sales |
| --- | --- |
| footfall | 0.858 |
| staff_count | 0.808 |
| marketing_spend | 0.409 |
| holiday_flag | 0.195 |
| inventory_availability_pct | 0.115 |
| customer_rating | -0.028 |
| avg_discount_pct | -0.091 |
| competitor_distance_km | -0.110 |

## Key Driver Takeaways

Standardized driver ranking from the multiple regression:

| term | standardized_beta |
| --- | --- |
| footfall | 0.652 |
| marketing_spend | 0.237 |
| staff_count | 0.176 |
| competitor_distance_km | -0.147 |
| inventory_availability_pct | 0.143 |
| customer_rating | 0.066 |
| holiday_flag | 0.052 |
| avg_discount_pct | -0.020 |

Practical reading:

- `footfall` is the clearest demand driver and remains the strongest signal even after controlling for other variables.
- `staff_count` and `marketing_spend` are also positively associated with higher sales.
- `avg_discount_pct` has a negative coefficient in the full model, suggesting heavier discounting may be reacting to weaker underlying demand instead of creating stronger net sales.
- `inventory_availability_pct` is positive, which supports the idea that stock health contributes to revenue capture.

## Recommendation On Model Choice

Use the **multiple regression** for business decisions because it captures operational, commercial, and store-context factors together and improves explanatory power beyond both simple models, especially versus the best one-variable fit of 0.736.
