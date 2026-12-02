-- Exact nearest-rank quantiles. Mean is an exact rational numerator / tx_count.
WITH ranked AS (
    SELECT blockchain, network, asset, source_unit, decimals, fee_method, amount,
           CAST(block_timestamp AS DATE) AS utc_date,
           ROW_NUMBER() OVER (
               PARTITION BY blockchain, network, CAST(block_timestamp AS DATE), fee_method
               ORDER BY amount, block_id, tx_id
           ) AS fee_rank,
           COUNT(*) OVER (PARTITION BY blockchain, network, CAST(block_timestamp AS DATE), fee_method) AS tx_count
    FROM fee_source
)
SELECT blockchain, network, utc_date, asset, source_unit, decimals, fee_method,
       COUNT(*) AS tx_count, CAST(SUM(amount) AS {{string}}) AS total_raw,
       CAST(MAX(CASE WHEN 2 * fee_rank >= tx_count AND 2 * (fee_rank - 1) < tx_count THEN amount END)
            AS {{string}}) AS p50_raw,
       CAST(MAX(CASE WHEN 10 * fee_rank >= 9 * tx_count AND 10 * (fee_rank - 1) < 9 * tx_count THEN amount END)
            AS {{string}}) AS p90_raw,
       CAST(SUM(CASE WHEN ABS(2 * fee_rank - tx_count - 1) <= 1 THEN amount END)
            AS {{string}}) AS median_numerator_raw,
       COUNT(CASE WHEN ABS(2 * fee_rank - tx_count - 1) <= 1 THEN 1 END) AS median_denominator,
       CAST(SUM(amount) AS {{string}}) AS mean_numerator_raw, COUNT(*) AS mean_denominator
FROM ranked
GROUP BY blockchain, network, utc_date, asset, source_unit, decimals, fee_method
