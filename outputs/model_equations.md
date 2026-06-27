# Model Equations

## Simple Regression Equations

### Model 1: Footfall

`monthly_sales = 446410.58 + 35.68*footfall`

Business reading:

- The intercept `446410.58` is the model's starting sales level when `footfall` is zero. In practice, that is a mathematical baseline rather than a realistic store scenario.
- The `footfall` coefficient `35.68` means that each additional customer visit is associated with about `35.68` more sales value on average.
- This model is useful because traffic is clearly linked to sales and the model fit is strong.

### Model 2: Marketing Spend

`monthly_sales = 560777.35 + 2.13*marketing_spend`

Business reading:

- The intercept `560777.35` is the baseline sales level when `marketing_spend` is zero. Again, this is mainly a model anchor.
- The `marketing_spend` coefficient `2.13` means every extra unit of marketing spend is associated with about `2.13` more sales value on average.
- This model is directionally useful, but it is much weaker than the footfall model, so marketing spend should not be treated as the single best sales predictor by itself.

## Multiple Regression Equation

`monthly_sales = 103558.53 + 1.23*marketing_spend + 27.11*footfall - 30937.30*avg_discount_pct + 3721.22*staff_count + 2785.92*inventory_availability_pct - 3524.84*competitor_distance_km + 14036.15*holiday_flag + 12753.27*customer_rating + 13670.89*region_North + 24922.29*region_South + 28392.34*region_West - 23957.29*store_type_High Street - 11865.73*store_type_Mall - 42601.35*store_type_Residential`

## Coefficient Explanation In Business Language

- `Intercept = 103558.53`
  This is the model starting point for the reference store profile. It is not a literal expected store result on its own, but it helps anchor the full equation.

- `marketing_spend = 1.23`
  Higher marketing spend is associated with higher sales, even after controlling for traffic, staffing, inventory, region, and store type. This supports marketing as a useful lever, but not the strongest one.

- `footfall = 27.11`
  More customer visits are strongly associated with higher monthly sales. This is the clearest and most practical demand driver in the model.

- `avg_discount_pct = -30937.30`
  Heavier discounting is associated with lower sales after controlling for the other factors. In business terms, this suggests stores may be discounting more when underlying demand is weaker, so discounting should not be over-read as a clean growth driver.

- `staff_count = 3721.22`
  More staff is associated with higher sales. This suggests staffing helps support conversion, service quality, and store execution.

- `inventory_availability_pct = 2785.92`
  Better inventory availability is associated with higher sales. This is a strong operational signal that stock readiness matters.

- `competitor_distance_km = -3524.84`
  This coefficient is negative in the fitted data, which is harder to interpret cleanly in business terms. It may reflect local market structure or store placement patterns rather than a simple competitive rule.

- `holiday_flag = 14036.15`
  Holiday periods are associated with higher sales, which is consistent with seasonal demand uplift.

- `customer_rating = 12753.27`
  Better customer ratings are associated with higher sales, which fits the idea that customer experience and sales quality often move together.

## Dummy Variable Explanation

Dummy variables were created so categorical store attributes could be included in the multiple regression.

### Region Dummies

- `region_North = 13670.89`
- `region_South = 24922.29`
- `region_West = 28392.34`

Reference category:

- `East`

Business meaning:

- These coefficients compare each region against `East`.
- For example, `region_South = 24922.29` means South stores are associated with about `24,922.29` higher monthly sales than East stores, holding the other variables constant.

### Store Type Dummies

- `store_type_High Street = -23957.29`
- `store_type_Mall = -11865.73`
- `store_type_Residential = -42601.35`

Reference category:

- `Airport`

Business meaning:

- These coefficients compare each store type against `Airport`.
- For example, `store_type_Residential = -42601.35` means Residential stores are associated with lower monthly sales than Airport stores, after controlling for the other variables.

### Why A Reference Category Was Used

- One category from each categorical variable was intentionally omitted.
- This avoids redundancy and the dummy variable trap.
- The omitted category becomes the reference point for business comparison.

## Final Model Selected

The final model selected is the **multiple regression model**.

## Reason For Selecting The Final Model

- It explains the most sales variation with `R-squared = 0.855`.
- It uses multiple business levers together instead of relying on one variable only.
- It includes both operational and commercial drivers.
- It includes dummy variables for store context, which makes the results more realistic for decision-making.
- It gives leadership a better basis for prioritizing traffic generation, staffing, inventory, and segment-specific actions.

In business terms, this is the most useful model because leadership decisions are never based on one factor alone. The multiple regression gives the most balanced view of what appears to matter for monthly sales.
