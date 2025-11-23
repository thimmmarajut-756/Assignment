-- Yearly totals & YoY growth
WITH yearly AS (
  SELECT CAST(strftime('%Y', DATE) AS INTEGER) AS yr,
         SUM([TOTAL VALUE_INR]) AS total_value,
         SUM([DUTY PAID_INR]) AS total_duty,
         SUM([Grand_Total_INR]) AS grand_total
  FROM trade_data
  GROUP BY yr
)
SELECT
  yr,
  total_value,
  LAG(total_value) OVER (ORDER BY yr) AS prev_total_value,
  ROUND( (total_value - LAG(total_value) OVER (ORDER BY yr)) * 100.0 / NULLIF(LAG(total_value) OVER (ORDER BY yr),0), 2) AS yoy_total_value_pct,
  total_duty,
  ROUND( (total_duty - LAG(total_duty) OVER (ORDER BY yr)) * 100.0 / NULLIF(LAG(total_duty) OVER (ORDER BY yr),0),2) AS yoy_duty_pct,
  grand_total,
  ROUND( (grand_total - LAG(grand_total) OVER (ORDER BY yr)) * 100.0 / NULLIF(LAG(grand_total) OVER (ORDER BY yr),0),2) AS yoy_grandtotal_pct
FROM yearly
ORDER BY yr;

-- Pareto Top 25 HSN and Others
WITH hsn_sum AS (
  SELECT [HS CODE] AS hsn_code, SUM([TOTAL VALUE_INR]) AS value_sum
  FROM trade_data GROUP BY hsn_code
),
ranked AS (
  SELECT hsn_code, value_sum, ROW_NUMBER() OVER (ORDER BY value_sum DESC) AS rn FROM hsn_sum
),
top25 AS (SELECT * FROM ranked WHERE rn <= 25),
others AS (SELECT 'Others' AS hsn_code, SUM(value_sum) AS value_sum FROM ranked WHERE rn > 25),
all_top AS (SELECT * FROM top25 UNION ALL SELECT * FROM others),
total AS (SELECT SUM(value_sum) AS grand FROM ranked)
SELECT a.hsn_code, a.value_sum, ROUND(a.value_sum / t.grand * 100,2) AS pct_of_total
FROM all_top a CROSS JOIN total t
ORDER BY value_sum DESC;

-- Supplier activity: first & last year, status
SELECT [IEC] AS supplier,
       MIN(CAST(strftime('%Y', DATE) AS INTEGER)) AS first_year,
       MAX(CAST(strftime('%Y', DATE) AS INTEGER)) AS last_year,
       CASE WHEN MAX(CAST(strftime('%Y', DATE) AS INTEGER)) = 2025 THEN 'Active-2025' ELSE 'Churned' END AS status,
       SUM([TOTAL VALUE_INR]) AS total_value
FROM trade_data
GROUP BY [IEC]
ORDER BY total_value DESC;

-- Model level: quantity and avg price per year
SELECT COALESCE([Model Name],'Unknown') AS model_name,
       CAST(strftime('%Y', DATE) AS INTEGER) AS yr,
       SUM(COALESCE(QUANTITY,0)) AS total_qty,
       ROUND(AVG([UNIT PRICE_INR]),2) AS avg_unit_price_inr
FROM trade_data
GROUP BY model_name, yr
ORDER BY model_name, yr;

-- Flag anomalous duty structures (duty > 30% of total value)
SELECT *, ROUND([DUTY PAID_INR] * 100.0 / NULLIF([TOTAL VALUE_INR],0), 2) AS duty_pct
FROM trade_data
WHERE [TOTAL VALUE_INR] > 0 AND ([DUTY PAID_INR] * 1.0 / [TOTAL VALUE_INR]) > 0.30
ORDER BY duty_pct DESC;
