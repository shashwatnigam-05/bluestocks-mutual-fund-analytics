 Day 4 – Financial Performance Analysis

 1. Objective

To evaluate mutual fund schemes using historical returns, risk-adjusted
performance, market sensitivity, expense ratios and fund house performance.

 2. Dataset

- Source: scheme_performance SQLite table
- Total schemes analysed: 40
- Missing values in the key financial metrics: 0

 3. Analysis Performed

1. Top 10 schemes by 3-year returns.
2. Top 10 schemes by Sharpe ratio.
3. Top 10 schemes by Alpha.
4. Schemes with the lowest expense ratios.
5. Category-wise financial performance.
6. Fund house performance comparison.
7. High-return and risk-adjusted scheme screening.

 4. Key Findings

 Three-year returns
- SBI Small Cap Fund – Regular Plan recorded the highest 3-year
  return at 23.39%.
- Small-cap schemes occupied 6 of the top 10 positions.
- Kotak Emerging Equity Fund recorded the highest excess return
  over its benchmark among the top 10 at 1.91 percentage points.

 Risk-adjusted performance
- ICICI Pru Liquid Fund recorded the highest Sharpe ratio at 7.68.
- The top three liquid funds had annualized standard deviation
  of 0.5%.
- Liquid funds showed stronger Sharpe ratios than the other
  categories in this dataset.

 Alpha and Beta
- HDFC Short Term Debt Fund recorded the highest alpha at 1.98.
- ICICI Pru Liquid Fund had a beta of 0.26.
- All 10 schemes in the alpha ranking had positive reported alpha.

 Expense ratio
- Nippon India Gilt Securities Fund had the lowest expense ratio
  at 0.55%.
- Lower expense ratios did not automatically correspond to
  higher returns.

 Category-wise performance
- Small Cap recorded the highest average 3-year return at 21.69%.
- Mid Cap followed at 16.59%.
- Large Cap recorded an average 3-year return of 12.99%.
- Liquid funds had an average Sharpe ratio of 6.33.

 Fund house comparison
- DSP Mutual Fund recorded the highest average 3-year return
  at 16.69%.
- Kotak Mahindra MF recorded the highest average alpha at 1.64.
- Aditya Birla Sun Life MF recorded an average Sharpe ratio of 2.34.

 Scheme screening
- No scheme satisfied both a 3-year return above 15% and
  a Sharpe ratio above 1.
- Relaxing the Sharpe threshold to 0.8 identified 15 schemes.
- SBI Small Cap Fund – Regular Plan led this shortlist with
  a 3-year return of 23.39%.

 5. Conclusion

The analysis shows differences in historical returns, risk,
expense ratios and risk-adjusted performance across mutual fund
schemes and fund houses.

Small-cap funds led the 3-year return rankings, while liquid funds
recorded the strongest Sharpe ratios. Fund performance should be
compared within relevant categories because risk profiles and
investment objectives differ.

 6. Limitations

- Results are based on the supplied dataset of 40 schemes.
- Historical returns do not predict future performance.
- Fund house averages are based only on the schemes represented
  in the dataset.
- Alpha and beta depend on the benchmark and calculation methodology.
- Some categories contain only one scheme.
- This analysis is for educational purposes and is not investment advice.