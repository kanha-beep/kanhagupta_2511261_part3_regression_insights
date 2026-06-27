# Final Recommendation

## Key Finding

The factors most strongly associated with monthly sales are:

- `footfall`
- `marketing_spend`
- `staff_count`
- `inventory_availability_pct`

Among these, `footfall` is the strongest and most reliable business signal. The simple regression with footfall alone explains `73.6%` of sales variation, and footfall remains the strongest standardized driver in the multiple regression model as well.

## What Leadership Should Focus On

Leadership should focus on the variables that are both meaningful in the model and actionable in operations:

1. Increase qualified footfall.
   More visits are consistently associated with higher sales, so leadership should support local marketing, merchandising, and store traffic-building initiatives.

2. Protect inventory availability.
   Stock availability has a positive relationship with sales, which means demand cannot be fully captured if products are not available when customers arrive.

3. Allocate staff carefully.
   Higher staff counts are associated with stronger sales, suggesting that staffing supports service quality, conversion, and store execution.

4. Use marketing spend as a support lever.
   Marketing remains positive in both simple and multiple models, but it looks more useful when combined with the other drivers rather than on its own.

## What Should Not Be Over-Interpreted

Some variables should be treated more cautiously:

- `avg_discount_pct`
  The coefficient is negative in the multiple model, but this does not automatically mean discounts are always harmful. It may reflect stores discounting more when demand is already weak.

- `competitor_distance_km`
  The negative sign is harder to explain in a simple business story and may reflect local market structure rather than a direct competitive rule.

- some dummy variables
  Region and store-type coefficients are useful for comparison, but they should not be interpreted as fixed truths about every store in that segment.

## Recommended Business Action

The recommended action is to prioritize **traffic generation plus in-store conversion readiness**.

That means:

- invest in targeted marketing that brings the right shoppers into stores
- keep fast-moving inventory available
- place stronger staffing support in higher-opportunity stores
- use discounts selectively instead of as the primary growth strategy
- give extra attention to segments that already appear stronger in the data, such as Airport stores and the South region

## Risks And Limitations

Leadership should keep the following limitations in mind:

- the model does not capture every local event, execution issue, or competitor move
- some rows were excluded from the full model because of missing values
- regression results depend on the variables available in the dataset
- unusually high or low residual stores show that some store-month outcomes are driven by factors outside the model

## Why Regression Does Not Automatically Prove Causation

Regression shows **association**, not guaranteed causation.

That means:

- if two variables move together, regression can detect that relationship
- but regression alone cannot prove that one variable directly caused the other
- unmeasured factors may influence both the supposed driver and the sales outcome

For example, higher marketing spend may be associated with higher sales, but that does not prove spend alone caused the uplift. Strong stores may also receive more budget, better staffing, or better local execution at the same time.

## Evidence Supporting The Recommendation

The final recommendation is supported by the regression evidence:

- simple regression with `footfall`: `R-squared = 0.736`
- simple regression with `marketing_spend`: `R-squared = 0.167`
- multiple regression: `R-squared = 0.855`
- strongest standardized driver in the final model: `footfall`
- other practically important positive variables: `marketing_spend`, `staff_count`, and `inventory_availability_pct`

In business terms, the evidence supports a strategy centered on getting the right customers into stores, making sure product is available, and staffing stores well enough to convert demand into sales.
