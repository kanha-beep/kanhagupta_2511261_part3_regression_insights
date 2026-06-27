# Residual Analysis

## Summary

- Residual mean: -0.00
- Residual standard deviation: 39,138.19
- Residual range: -138,339.69 to 111,004.74
- Correlation between absolute residuals and fitted sales: 0.107

## Interpretation

- The residual mean is close to zero, which is expected for a well-fitted OLS model.
- The residual spread is moderate relative to average monthly sales, indicating the model captures most broad patterns.
- The absolute-residual versus fitted correlation is 0.107, which suggests no strong evidence of major heteroscedasticity.
- A few residuals remain large, so there are likely store-month effects not fully captured by the available variables.

## Largest Positive Residuals

These are the records where actual sales were higher than the model predicted.

| store_id | month | region | store_type | actual_sales | predicted_sales | residual |
| --- | --- | --- | --- | --- | --- | --- |
| STR-1058 | 2025-02-01 | East | High Street | 870,937.40 | 759,932.66 | 111,004.74 |
| STR-1028 | 2025-04-01 | East | Mall | 713,611.16 | 606,266.93 | 107,344.23 |
| STR-1073 | 2025-03-01 | East | Residential | 813,316.71 | 721,217.36 | 92,099.35 |
| STR-1026 | 2025-04-01 | East | Mall | 625,514.04 | 535,396.15 | 90,117.89 |
| STR-1051 | 2025-02-01 | East | Airport | 787,715.51 | 700,455.77 | 87,259.74 |

Business meaning:

- These stores likely benefited from favorable local conditions or execution strengths not fully captured by the model.
- Large positive residuals can reflect stronger merchandising, better manager execution, temporary local demand spikes, or unobserved promotional effects.

## Largest Negative Residuals

These are the records where actual sales were lower than the model predicted.

| store_id | month | region | store_type | actual_sales | predicted_sales | residual |
| --- | --- | --- | --- | --- | --- | --- |
| STR-1023 | 2025-02-01 | South | Mall | 627,171.90 | 765,511.59 | -138,339.69 |
| STR-1012 | 2025-01-01 | West | Residential | 595,467.60 | 713,205.60 | -117,738.00 |
| STR-1017 | 2025-03-01 | West | High Street | 685,379.08 | 801,190.58 | -115,811.50 |
| STR-1007 | 2025-02-01 | West | Mall | 800,451.94 | 916,050.77 | -115,598.83 |
| STR-1060 | 2025-01-01 | West | Mall | 721,079.35 | 808,712.85 | -87,633.50 |

Business meaning:

- These stores likely underperformed relative to what their observable drivers suggested.
- Large negative residuals can reflect execution issues, local competition shocks, stockouts not reflected in the inventory variable, staffing quality differences, or temporary disruptions.

## Under-Prediction vs Over-Prediction Pattern

- Top positive residual store-type mix: {'Mall': 2, 'High Street': 1, 'Residential': 1, 'Airport': 1}
- Top negative residual store-type mix: {'Mall': 3, 'Residential': 1, 'High Street': 1}
- The model does not appear to fail for only one single segment, but some store-month outcomes are clearly being driven by local factors beyond the available variables.
- Leadership should treat these residual outliers as candidates for follow-up store reviews rather than as noise to ignore.

## Conclusion

The regression assumptions look acceptable for business interpretation. The model is suitable for directional insight and prioritization, but leadership should avoid treating the coefficients as perfect causal effects.
