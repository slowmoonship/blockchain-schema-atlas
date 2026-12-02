-- Synthetic input only. Canonical expectations are in data/cross_platform/samples.
WITH
btc_blocks AS (
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST(840000 AS INT64) AS block_height, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(5 AS INT64) AS reported_tx_count
),
eth_blocks AS (
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST(19695390 AS INT64) AS block_height, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(6 AS INT64) AS reported_tx_count, CAST(20 AS INT64) AS base_fee_per_gas
),
sol_blocks AS (
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST(260000101 AS INT64) AS slot, CAST(260000001 AS INT64) AS block_height, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(3 AS INT64) AS reported_tx_count
),
btc_transactions AS (
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-coinbase' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(TRUE AS BOOL) AS is_coinbase, CAST(1 AS INT64) AS input_count, CAST(1 AS INT64) AS output_count, CAST(NULL AS STRING) AS input_raw, CAST('312500130' AS STRING) AS output_raw, CAST(NULL AS STRING) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-regular' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOL) AS is_coinbase, CAST(1 AS INT64) AS input_count, CAST(2 AS INT64) AS output_count, CAST('4000' AS STRING) AS input_raw, CAST('3890' AS STRING) AS output_raw, CAST('110' AS STRING) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-small' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOL) AS is_coinbase, CAST(1 AS INT64) AS input_count, CAST(1 AS INT64) AS output_count, CAST('1000' AS STRING) AS input_raw, CAST('980' AS STRING) AS output_raw, CAST('20' AS STRING) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-missing' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOL) AS is_coinbase, CAST(1 AS INT64) AS input_count, CAST(1 AS INT64) AS output_count, CAST(NULL AS STRING) AS input_raw, CAST('60' AS STRING) AS output_raw, CAST(NULL AS STRING) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-zero' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOL) AS is_coinbase, CAST(1 AS INT64) AS input_count, CAST(1 AS INT64) AS output_count, CAST('20' AS STRING) AS input_raw, CAST('20' AS STRING) AS output_raw, CAST('0' AS STRING) AS reported_fee_raw
),
btc_transaction_inputs AS (
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-coinbase' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vin, CAST(NULL AS STRING) AS spent_tx_id, CAST(NULL AS INT64) AS spent_vout, CAST(NULL AS STRING) AS value_raw, CAST([] AS ARRAY<STRING>) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-regular' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vin, CAST('spent-1' AS STRING) AS spent_tx_id, CAST(0 AS INT64) AS spent_vout, CAST('4000' AS STRING) AS value_raw, CAST([CAST('btc-script-a' AS STRING)] AS ARRAY<STRING>) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-small' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vin, CAST('spent-2' AS STRING) AS spent_tx_id, CAST(1 AS INT64) AS spent_vout, CAST('1000' AS STRING) AS value_raw, CAST([CAST('btc-script-c' AS STRING)] AS ARRAY<STRING>) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-missing' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vin, CAST('spent-3' AS STRING) AS spent_tx_id, CAST(1 AS INT64) AS spent_vout, CAST(NULL AS STRING) AS value_raw, CAST([] AS ARRAY<STRING>) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-zero' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vin, CAST('spent-4' AS STRING) AS spent_tx_id, CAST(0 AS INT64) AS spent_vout, CAST('20' AS STRING) AS value_raw, CAST([] AS ARRAY<STRING>) AS addresses
),
btc_transaction_outputs AS (
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-coinbase' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vout, CAST('312500130' AS STRING) AS value_raw, CAST([CAST('btc-miner' AS STRING)] AS ARRAY<STRING>) AS addresses, CAST('pubkeyhash' AS STRING) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-regular' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vout, CAST('3500' AS STRING) AS value_raw, CAST([CAST('btc-script-a' AS STRING)] AS ARRAY<STRING>) AS addresses, CAST('pubkeyhash' AS STRING) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-regular' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS vout, CAST('390' AS STRING) AS value_raw, CAST([CAST('btc-script-b' AS STRING)] AS ARRAY<STRING>) AS addresses, CAST('pubkeyhash' AS STRING) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-small' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vout, CAST('980' AS STRING) AS value_raw, CAST([CAST('btc-script-b' AS STRING), CAST('btc-script-c' AS STRING)] AS ARRAY<STRING>) AS addresses, CAST('multisig' AS STRING) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-missing' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vout, CAST('60' AS STRING) AS value_raw, CAST([] AS ARRAY<STRING>) AS addresses, CAST('unknown' AS STRING) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS STRING) AS block_id, CAST('btc-zero' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS vout, CAST('20' AS STRING) AS value_raw, CAST([] AS ARRAY<STRING>) AS addresses, CAST('nulldata' AS STRING) AS script_type
),
eth_transactions AS (
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-success' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS tx_index, CAST('eth-a' AS STRING) AS from_address, CAST('eth-b' AS STRING) AS to_address, CAST('1000000000000000001' AS STRING) AS value_raw, CAST(2 AS INT64) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-failed' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS tx_index, CAST('eth-a' AS STRING) AS from_address, CAST('eth-b' AS STRING) AS to_address, CAST('12' AS STRING) AS value_raw, CAST(2 AS INT64) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-creation' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(2 AS INT64) AS tx_index, CAST('eth-b' AS STRING) AS from_address, CAST(NULL AS STRING) AS to_address, CAST('1' AS STRING) AS value_raw, CAST(2 AS INT64) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-blob' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(3 AS INT64) AS tx_index, CAST('eth-a' AS STRING) AS from_address, CAST('eth-b' AS STRING) AS to_address, CAST('0' AS STRING) AS value_raw, CAST(3 AS INT64) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-no-receipt' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(4 AS INT64) AS tx_index, CAST('eth-b' AS STRING) AS from_address, CAST('eth-a' AS STRING) AS to_address, CAST('50' AS STRING) AS value_raw, CAST(2 AS INT64) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-uint256' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(5 AS INT64) AS tx_index, CAST('eth-a' AS STRING) AS from_address, CAST('eth-b' AS STRING) AS to_address, CAST('115792089237316195423570985008687907853269984665640564039457584007913129639935' AS STRING) AS value_raw, CAST(2 AS INT64) AS transaction_type
),
eth_receipts AS (
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-success' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS status, CAST(21000 AS INT64) AS gas_used, CAST(30 AS INT64) AS effective_gas_price, CAST(NULL AS STRING) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-failed' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS status, CAST(42000 AS INT64) AS gas_used, CAST(25 AS INT64) AS effective_gas_price, CAST(NULL AS STRING) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-creation' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS status, CAST(45000 AS INT64) AS gas_used, CAST(40 AS INT64) AS effective_gas_price, CAST('eth-new-contract' AS STRING) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-blob' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS status, CAST(21000 AS INT64) AS gas_used, CAST(30 AS INT64) AS effective_gas_price, CAST(NULL AS STRING) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-uint256' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS status, CAST(NULL AS INT64) AS gas_used, CAST(NULL AS INT64) AS effective_gas_price, CAST(NULL AS STRING) AS contract_address
),
eth_logs AS (
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-success' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(7 AS INT64) AS log_index, CAST('eth-token' AS STRING) AS address, CAST('0x01' AS STRING) AS data, CAST([CAST('0xtransfer-fixture' AS STRING), CAST('0xfrom' AS STRING), CAST('0xto' AS STRING)] AS ARRAY<STRING>) AS topics, CAST(FALSE AS BOOL) AS removed
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-success' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(8 AS INT64) AS log_index, CAST('eth-token' AS STRING) AS address, CAST('0x' AS STRING) AS data, CAST([CAST('0xtransfer-fixture' AS STRING), CAST('0xfrom' AS STRING), CAST('0xto' AS STRING), CAST('0xindex' AS STRING)] AS ARRAY<STRING>) AS topics, CAST(FALSE AS BOOL) AS removed
    UNION ALL
    SELECT CAST('eth-block' AS STRING) AS block_id, CAST('eth-success' AS STRING) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(9 AS INT64) AS log_index, CAST('eth-token' AS STRING) AS address, CAST('0x' AS STRING) AS data, CAST([] AS ARRAY<STRING>) AS topics, CAST(TRUE AS BOOL) AS removed
),
sol_transactions AS (
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-success' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS tx_index, CAST('5000' AS STRING) AS reported_fee_raw, CAST('fixture_ok' AS STRING) AS provider_status, CAST(NULL AS STRING) AS provider_error
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-failed' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS tx_index, CAST('9000' AS STRING) AS reported_fee_raw, CAST('fixture_err' AS STRING) AS provider_status, CAST('fixture error' AS STRING) AS provider_error
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-third' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(2 AS INT64) AS tx_index, CAST(NULL AS STRING) AS reported_fee_raw, CAST(NULL AS STRING) AS provider_status, CAST(NULL AS STRING) AS provider_error
),
sol_instructions AS (
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-success' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS provider_index, CAST(NULL AS INT64) AS provider_parent_index, CAST('fixture-system' AS STRING) AS program_id
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-success' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS provider_index, CAST(0 AS INT64) AS provider_parent_index, CAST('fixture-inner' AS STRING) AS program_id
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-failed' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS provider_index, CAST(NULL AS INT64) AS provider_parent_index, CAST('fixture-system' AS STRING) AS program_id
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-third' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS provider_index, CAST(NULL AS INT64) AS provider_parent_index, CAST('fixture-vote-like' AS STRING) AS program_id
),
sol_balance_changes AS (
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-success' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS balance_offset, CAST('sol-a' AS STRING) AS address, CAST('1000000001' AS STRING) AS pre_raw, CAST('999995000' AS STRING) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-success' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS INT64) AS balance_offset, CAST('sol-b' AS STRING) AS address, CAST('1230' AS STRING) AS pre_raw, CAST('1231' AS STRING) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-success' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(2 AS INT64) AS balance_offset, CAST('sol-c' AS STRING) AS address, CAST('100' AS STRING) AS pre_raw, CAST('100' AS STRING) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-failed' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS balance_offset, CAST('sol-a' AS STRING) AS address, CAST('999995000' AS STRING) AS pre_raw, CAST('999986000' AS STRING) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS STRING) AS block_id, CAST('sol-third' AS STRING) AS tx_id, CAST(260000101 AS INT64) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS INT64) AS balance_offset, CAST('sol-missing' AS STRING) AS address, CAST(NULL AS STRING) AS pre_raw, CAST('1' AS STRING) AS post_raw
),
eth_native_movements AS (
SELECT t.block_id, t.tx_id, t.block_timestamp, t.from_address,
       COALESCE(t.to_address, r.contract_address) AS to_address, t.value_raw AS amount_raw
FROM eth_transactions AS t
JOIN eth_receipts AS r USING (block_id, tx_id)
WHERE r.status = 1 AND t.value_raw IS NOT NULL AND t.value_raw <> '0'
),
common_blocks AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, block_id, block_height,
           CAST(NULL AS INT64) AS slot, block_timestamp, reported_tx_count
    FROM btc_blocks
    UNION ALL
    SELECT 'eth', 'mainnet', block_id, block_height, NULL, block_timestamp, reported_tx_count FROM eth_blocks
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, block_height, slot, block_timestamp, reported_tx_count FROM sol_blocks
),
common_transactions AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, block_id, tx_id, block_timestamp,
           CAST(NULL AS INT64) AS tx_index, 'not_applicable' AS execution_status,
           CASE WHEN is_coinbase THEN 'coinbase' WHEN NOT is_coinbase THEN 'regular' ELSE 'unknown' END AS tx_kind
    FROM btc_transactions
    UNION ALL
    SELECT 'eth', 'mainnet', t.block_id, t.tx_id, t.block_timestamp, t.tx_index,
           CASE r.status WHEN 1 THEN 'success' WHEN 0 THEN 'failure' ELSE 'unknown' END,
           'external'
    FROM eth_transactions AS t
    LEFT JOIN eth_receipts AS r USING (block_id, tx_id)
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, tx_id, block_timestamp, tx_index,
           'unknown', 'vote_classification_unknown'
    FROM sol_transactions
),
btc_io_rows AS (
    SELECT block_id, tx_id, 'input' AS side, vin AS position, value_raw FROM btc_transaction_inputs
    UNION ALL
    SELECT block_id, tx_id, 'output', vout, value_raw FROM btc_transaction_outputs
),
btc_io_totals AS (
    SELECT block_id, tx_id, side, COUNT(*) AS row_count,
           SUM(SAFE_CAST(value_raw AS BIGNUMERIC)) AS total
    FROM btc_io_rows
    GROUP BY block_id, tx_id, side
    HAVING COUNT(*) = COUNT(DISTINCT position)
       AND COUNT(*) = COUNT(CASE WHEN REGEXP_CONTAINS(value_raw, '^(0|[1-9][0-9]{0,37})$') THEN
                                       SAFE_CAST(value_raw AS BIGNUMERIC) END)
       AND MIN(position) = 0 AND MAX(position) = COUNT(*) - 1
),
fee_source AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, t.block_id, t.tx_id, t.block_timestamp,
           'BTC' AS asset, 'satoshi' AS source_unit, 8 AS decimals, 'input_minus_output' AS fee_method,
           i.total - o.total AS amount,
           CAST(NULL AS BIGNUMERIC) AS base_component, CAST(NULL AS BIGNUMERIC) AS priority_component
    FROM btc_transactions AS t
    JOIN btc_io_totals AS i ON i.block_id = t.block_id AND i.tx_id = t.tx_id AND i.side = 'input'
    JOIN btc_io_totals AS o ON o.block_id = t.block_id AND o.tx_id = t.tx_id AND o.side = 'output'
    WHERE NOT t.is_coinbase AND i.row_count = t.input_count AND o.row_count = t.output_count
      AND i.total >= o.total AND o.total >= 0
      AND REGEXP_CONTAINS(t.input_raw, '^(0|[1-9][0-9]{0,37})$')
      AND REGEXP_CONTAINS(t.output_raw, '^(0|[1-9][0-9]{0,37})$')
      AND i.total = SAFE_CAST(t.input_raw AS BIGNUMERIC)
      AND o.total = SAFE_CAST(t.output_raw AS BIGNUMERIC)
    UNION ALL
    SELECT 'eth', 'mainnet', r.block_id, r.tx_id, t.block_timestamp,
           'ETH', 'wei', 18, 'execution_gas_excludes_blob',
           CAST(r.gas_used AS BIGNUMERIC) * CAST(r.effective_gas_price AS BIGNUMERIC),
           CASE WHEN b.base_fee_per_gas BETWEEN 0 AND r.effective_gas_price
                THEN CAST(r.gas_used AS BIGNUMERIC) * CAST(b.base_fee_per_gas AS BIGNUMERIC) END,
           CASE WHEN b.base_fee_per_gas BETWEEN 0 AND r.effective_gas_price
                THEN CAST(r.gas_used AS BIGNUMERIC) *
                     (CAST(r.effective_gas_price AS BIGNUMERIC) - CAST(b.base_fee_per_gas AS BIGNUMERIC)) END
    FROM eth_receipts AS r
    JOIN eth_transactions AS t USING (block_id, tx_id)
    LEFT JOIN eth_blocks AS b ON b.block_id = t.block_id
    WHERE r.gas_used >= 0 AND r.effective_gas_price >= 0
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, tx_id, block_timestamp,
           'SOL', 'lamport_candidate', 9, 'reported_fee_unit_unverified',
           SAFE_CAST(reported_fee_raw AS BIGNUMERIC), NULL, NULL
    FROM sol_transactions
    WHERE REGEXP_CONTAINS(reported_fee_raw, '^(0|[1-9][0-9]{0,19})$')
      AND SAFE_CAST(reported_fee_raw AS BIGNUMERIC) BETWEEN 0 AND CAST('18446744073709551615' AS BIGNUMERIC)
),
common_transaction_fees AS (
    SELECT blockchain, network, block_id, tx_id, block_timestamp, asset, source_unit,
           decimals, fee_method, CAST(amount AS STRING) AS amount_raw,
           CAST(base_component AS STRING) AS execution_base_fee_raw,
           CAST(priority_component AS STRING) AS execution_priority_fee_raw
    FROM fee_source
),
common_execution_events AS (
    SELECT 'eth' AS blockchain, 'mainnet' AS network, block_id, tx_id, block_timestamp,
           'evm_log' AS event_type, log_index AS provider_index,
           CAST(NULL AS INT64) AS provider_parent_index, address AS program_or_contract
    FROM eth_logs WHERE removed = FALSE
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, tx_id, block_timestamp, 'sol_instruction_row',
           provider_index, provider_parent_index, program_id
    FROM sol_instructions
),
common_asset_movements AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, o.block_id, o.tx_id, t.block_timestamp,
           o.vout AS evidence_index,
           CASE WHEN t.is_coinbase THEN 'coinbase_output' ELSE 'utxo_output_created' END AS movement_type,
           'output_row' AS evidence_type, 'retained_outputs' AS coverage_scope,
           'Includes possible change and unspendable outputs; no sender or payment inference.' AS limitations,
           'BTC' AS asset, 'satoshi' AS source_unit, 8 AS decimals,
           CAST(SAFE_CAST(o.value_raw AS BIGNUMERIC) AS STRING) AS amount_raw,
           CAST(NULL AS STRING) AS from_address, CAST(NULL AS STRING) AS to_address,
           CAST(NULL AS STRING) AS subject_address
    FROM btc_transaction_outputs AS o
    JOIN btc_transactions AS t USING (block_id, tx_id)
    WHERE t.is_coinbase IS NOT NULL AND REGEXP_CONTAINS(o.value_raw, '^(0|[1-9][0-9]{0,37})$')
      AND SAFE_CAST(o.value_raw AS BIGNUMERIC) >= 0
    UNION ALL
    SELECT 'eth', 'mainnet', block_id, tx_id, block_timestamp, 0,
           'external_value_committed', 'transaction_and_receipt', 'successful_external_value',
           'Excludes internal, system and token movements; includes successful creations if destination is known.',
           'ETH', 'wei', 18, amount_raw, from_address, to_address, NULL
    FROM eth_native_movements
    UNION ALL
    SELECT 'sol', 'mainnet', b.block_id, b.tx_id, t.block_timestamp, b.balance_offset,
           'account_balance_delta', 'pre_post_balance', 'retained_native_balance_rows',
           'May include fee, rent, account closure or rewards; unit awaits provider/RPC verification.',
           'SOL', 'lamport_candidate', 9,
           CAST(SAFE_CAST(b.post_raw AS BIGNUMERIC) - SAFE_CAST(b.pre_raw AS BIGNUMERIC) AS STRING),
           NULL, NULL, b.address
    FROM sol_balance_changes AS b
    JOIN sol_transactions AS t USING (block_id, tx_id)
    WHERE REGEXP_CONTAINS(b.pre_raw, '^(0|[1-9][0-9]{0,19})$')
      AND REGEXP_CONTAINS(b.post_raw, '^(0|[1-9][0-9]{0,19})$')
      AND SAFE_CAST(b.pre_raw AS BIGNUMERIC) BETWEEN 0 AND CAST('18446744073709551615' AS BIGNUMERIC)
      AND SAFE_CAST(b.post_raw AS BIGNUMERIC) BETWEEN 0 AND CAST('18446744073709551615' AS BIGNUMERIC)
      AND SAFE_CAST(b.post_raw AS BIGNUMERIC) <> SAFE_CAST(b.pre_raw AS BIGNUMERIC)
),
ranked AS (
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
       COUNT(*) AS tx_count, CAST(SUM(amount) AS STRING) AS total_raw,
       CAST(MAX(CASE WHEN 2 * fee_rank >= tx_count AND 2 * (fee_rank - 1) < tx_count THEN amount END)
            AS STRING) AS p50_raw,
       CAST(MAX(CASE WHEN 10 * fee_rank >= 9 * tx_count AND 10 * (fee_rank - 1) < 9 * tx_count THEN amount END)
            AS STRING) AS p90_raw,
       CAST(SUM(CASE WHEN ABS(2 * fee_rank - tx_count - 1) <= 1 THEN amount END)
            AS STRING) AS median_numerator_raw,
       COUNT(CASE WHEN ABS(2 * fee_rank - tx_count - 1) <= 1 THEN 1 END) AS median_denominator,
       CAST(SUM(amount) AS STRING) AS mean_numerator_raw, COUNT(*) AS mean_denominator
FROM ranked
GROUP BY blockchain, network, utc_date, asset, source_unit, decimals, fee_method
