-- Synthetic input only. Canonical expectations are in data/cross_platform/samples.
WITH
btc_blocks AS (
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST(840000 AS BIGINT) AS block_height, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(5 AS BIGINT) AS reported_tx_count
),
eth_blocks AS (
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST(19695390 AS BIGINT) AS block_height, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(6 AS BIGINT) AS reported_tx_count, CAST(20 AS BIGINT) AS base_fee_per_gas
),
sol_blocks AS (
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST(260000101 AS BIGINT) AS slot, CAST(260000001 AS BIGINT) AS block_height, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(3 AS BIGINT) AS reported_tx_count
),
btc_transactions AS (
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-coinbase' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(TRUE AS BOOLEAN) AS is_coinbase, CAST(1 AS BIGINT) AS input_count, CAST(1 AS BIGINT) AS output_count, CAST(NULL AS VARCHAR) AS input_raw, CAST('312500130' AS VARCHAR) AS output_raw, CAST(NULL AS VARCHAR) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-regular' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOLEAN) AS is_coinbase, CAST(1 AS BIGINT) AS input_count, CAST(2 AS BIGINT) AS output_count, CAST('4000' AS VARCHAR) AS input_raw, CAST('3890' AS VARCHAR) AS output_raw, CAST('110' AS VARCHAR) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-small' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOLEAN) AS is_coinbase, CAST(1 AS BIGINT) AS input_count, CAST(1 AS BIGINT) AS output_count, CAST('1000' AS VARCHAR) AS input_raw, CAST('980' AS VARCHAR) AS output_raw, CAST('20' AS VARCHAR) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-missing' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOLEAN) AS is_coinbase, CAST(1 AS BIGINT) AS input_count, CAST(1 AS BIGINT) AS output_count, CAST(NULL AS VARCHAR) AS input_raw, CAST('60' AS VARCHAR) AS output_raw, CAST(NULL AS VARCHAR) AS reported_fee_raw
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-zero' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(FALSE AS BOOLEAN) AS is_coinbase, CAST(1 AS BIGINT) AS input_count, CAST(1 AS BIGINT) AS output_count, CAST('20' AS VARCHAR) AS input_raw, CAST('20' AS VARCHAR) AS output_raw, CAST('0' AS VARCHAR) AS reported_fee_raw
),
btc_transaction_inputs AS (
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-coinbase' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vin, CAST(NULL AS VARCHAR) AS spent_tx_id, CAST(NULL AS BIGINT) AS spent_vout, CAST(NULL AS VARCHAR) AS value_raw, CAST([] AS VARCHAR[]) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-regular' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vin, CAST('spent-1' AS VARCHAR) AS spent_tx_id, CAST(0 AS BIGINT) AS spent_vout, CAST('4000' AS VARCHAR) AS value_raw, CAST([CAST('btc-script-a' AS VARCHAR)] AS VARCHAR[]) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-small' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vin, CAST('spent-2' AS VARCHAR) AS spent_tx_id, CAST(1 AS BIGINT) AS spent_vout, CAST('1000' AS VARCHAR) AS value_raw, CAST([CAST('btc-script-c' AS VARCHAR)] AS VARCHAR[]) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-missing' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vin, CAST('spent-3' AS VARCHAR) AS spent_tx_id, CAST(1 AS BIGINT) AS spent_vout, CAST(NULL AS VARCHAR) AS value_raw, CAST([] AS VARCHAR[]) AS addresses
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-zero' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vin, CAST('spent-4' AS VARCHAR) AS spent_tx_id, CAST(0 AS BIGINT) AS spent_vout, CAST('20' AS VARCHAR) AS value_raw, CAST([] AS VARCHAR[]) AS addresses
),
btc_transaction_outputs AS (
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-coinbase' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vout, CAST('312500130' AS VARCHAR) AS value_raw, CAST([CAST('btc-miner' AS VARCHAR)] AS VARCHAR[]) AS addresses, CAST('pubkeyhash' AS VARCHAR) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-regular' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vout, CAST('3500' AS VARCHAR) AS value_raw, CAST([CAST('btc-script-a' AS VARCHAR)] AS VARCHAR[]) AS addresses, CAST('pubkeyhash' AS VARCHAR) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-regular' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS vout, CAST('390' AS VARCHAR) AS value_raw, CAST([CAST('btc-script-b' AS VARCHAR)] AS VARCHAR[]) AS addresses, CAST('pubkeyhash' AS VARCHAR) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-small' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vout, CAST('980' AS VARCHAR) AS value_raw, CAST([CAST('btc-script-b' AS VARCHAR), CAST('btc-script-c' AS VARCHAR)] AS VARCHAR[]) AS addresses, CAST('multisig' AS VARCHAR) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-missing' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vout, CAST('60' AS VARCHAR) AS value_raw, CAST([] AS VARCHAR[]) AS addresses, CAST('unknown' AS VARCHAR) AS script_type
    UNION ALL
    SELECT CAST('btc-block' AS VARCHAR) AS block_id, CAST('btc-zero' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS vout, CAST('20' AS VARCHAR) AS value_raw, CAST([] AS VARCHAR[]) AS addresses, CAST('nulldata' AS VARCHAR) AS script_type
),
eth_transactions AS (
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-success' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS tx_index, CAST('eth-a' AS VARCHAR) AS from_address, CAST('eth-b' AS VARCHAR) AS to_address, CAST('1000000000000000001' AS VARCHAR) AS value_raw, CAST(2 AS BIGINT) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-failed' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS tx_index, CAST('eth-a' AS VARCHAR) AS from_address, CAST('eth-b' AS VARCHAR) AS to_address, CAST('12' AS VARCHAR) AS value_raw, CAST(2 AS BIGINT) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-creation' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(2 AS BIGINT) AS tx_index, CAST('eth-b' AS VARCHAR) AS from_address, CAST(NULL AS VARCHAR) AS to_address, CAST('1' AS VARCHAR) AS value_raw, CAST(2 AS BIGINT) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-blob' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(3 AS BIGINT) AS tx_index, CAST('eth-a' AS VARCHAR) AS from_address, CAST('eth-b' AS VARCHAR) AS to_address, CAST('0' AS VARCHAR) AS value_raw, CAST(3 AS BIGINT) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-no-receipt' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(4 AS BIGINT) AS tx_index, CAST('eth-b' AS VARCHAR) AS from_address, CAST('eth-a' AS VARCHAR) AS to_address, CAST('50' AS VARCHAR) AS value_raw, CAST(2 AS BIGINT) AS transaction_type
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-uint256' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(5 AS BIGINT) AS tx_index, CAST('eth-a' AS VARCHAR) AS from_address, CAST('eth-b' AS VARCHAR) AS to_address, CAST('115792089237316195423570985008687907853269984665640564039457584007913129639935' AS VARCHAR) AS value_raw, CAST(2 AS BIGINT) AS transaction_type
),
eth_receipts AS (
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-success' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS status, CAST(21000 AS BIGINT) AS gas_used, CAST(30 AS BIGINT) AS effective_gas_price, CAST(NULL AS VARCHAR) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-failed' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS status, CAST(42000 AS BIGINT) AS gas_used, CAST(25 AS BIGINT) AS effective_gas_price, CAST(NULL AS VARCHAR) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-creation' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS status, CAST(45000 AS BIGINT) AS gas_used, CAST(40 AS BIGINT) AS effective_gas_price, CAST('eth-new-contract' AS VARCHAR) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-blob' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS status, CAST(21000 AS BIGINT) AS gas_used, CAST(30 AS BIGINT) AS effective_gas_price, CAST(NULL AS VARCHAR) AS contract_address
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-uint256' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS status, CAST(NULL AS BIGINT) AS gas_used, CAST(NULL AS BIGINT) AS effective_gas_price, CAST(NULL AS VARCHAR) AS contract_address
),
eth_logs AS (
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-success' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(7 AS BIGINT) AS log_index, CAST('eth-token' AS VARCHAR) AS address, CAST('0x01' AS VARCHAR) AS data, CAST([CAST('0xtransfer-fixture' AS VARCHAR), CAST('0xfrom' AS VARCHAR), CAST('0xto' AS VARCHAR)] AS VARCHAR[]) AS topics, CAST(FALSE AS BOOLEAN) AS removed
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-success' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(8 AS BIGINT) AS log_index, CAST('eth-token' AS VARCHAR) AS address, CAST('0x' AS VARCHAR) AS data, CAST([CAST('0xtransfer-fixture' AS VARCHAR), CAST('0xfrom' AS VARCHAR), CAST('0xto' AS VARCHAR), CAST('0xindex' AS VARCHAR)] AS VARCHAR[]) AS topics, CAST(FALSE AS BOOLEAN) AS removed
    UNION ALL
    SELECT CAST('eth-block' AS VARCHAR) AS block_id, CAST('eth-success' AS VARCHAR) AS tx_id, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(9 AS BIGINT) AS log_index, CAST('eth-token' AS VARCHAR) AS address, CAST('0x' AS VARCHAR) AS data, CAST([] AS VARCHAR[]) AS topics, CAST(TRUE AS BOOLEAN) AS removed
),
sol_transactions AS (
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-success' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS tx_index, CAST('5000' AS VARCHAR) AS reported_fee_raw, CAST('fixture_ok' AS VARCHAR) AS provider_status, CAST(NULL AS VARCHAR) AS provider_error
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-failed' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS tx_index, CAST('9000' AS VARCHAR) AS reported_fee_raw, CAST('fixture_err' AS VARCHAR) AS provider_status, CAST('fixture error' AS VARCHAR) AS provider_error
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-third' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(2 AS BIGINT) AS tx_index, CAST(NULL AS VARCHAR) AS reported_fee_raw, CAST(NULL AS VARCHAR) AS provider_status, CAST(NULL AS VARCHAR) AS provider_error
),
sol_instructions AS (
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-success' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS provider_index, CAST(NULL AS BIGINT) AS provider_parent_index, CAST('fixture-system' AS VARCHAR) AS program_id
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-success' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS provider_index, CAST(0 AS BIGINT) AS provider_parent_index, CAST('fixture-inner' AS VARCHAR) AS program_id
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-failed' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS provider_index, CAST(NULL AS BIGINT) AS provider_parent_index, CAST('fixture-system' AS VARCHAR) AS program_id
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-third' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS provider_index, CAST(NULL AS BIGINT) AS provider_parent_index, CAST('fixture-vote-like' AS VARCHAR) AS program_id
),
sol_balance_changes AS (
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-success' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS balance_offset, CAST('sol-a' AS VARCHAR) AS address, CAST('1000000001' AS VARCHAR) AS pre_raw, CAST('999995000' AS VARCHAR) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-success' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(1 AS BIGINT) AS balance_offset, CAST('sol-b' AS VARCHAR) AS address, CAST('1230' AS VARCHAR) AS pre_raw, CAST('1231' AS VARCHAR) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-success' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(2 AS BIGINT) AS balance_offset, CAST('sol-c' AS VARCHAR) AS address, CAST('100' AS VARCHAR) AS pre_raw, CAST('100' AS VARCHAR) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-failed' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS balance_offset, CAST('sol-a' AS VARCHAR) AS address, CAST('999995000' AS VARCHAR) AS pre_raw, CAST('999986000' AS VARCHAR) AS post_raw
    UNION ALL
    SELECT CAST('sol-block' AS VARCHAR) AS block_id, CAST('sol-third' AS VARCHAR) AS tx_id, CAST(260000101 AS BIGINT) AS slot, CAST('2024-04-20T00:09:30Z' AS TIMESTAMP) AS block_timestamp, CAST(0 AS BIGINT) AS balance_offset, CAST('sol-missing' AS VARCHAR) AS address, CAST(NULL AS VARCHAR) AS pre_raw, CAST('1' AS VARCHAR) AS post_raw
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
           CAST(NULL AS BIGINT) AS slot, block_timestamp, reported_tx_count
    FROM btc_blocks
    UNION ALL
    SELECT 'eth', 'mainnet', block_id, block_height, NULL, block_timestamp, reported_tx_count FROM eth_blocks
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, block_height, slot, block_timestamp, reported_tx_count FROM sol_blocks
),
common_transactions AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, block_id, tx_id, block_timestamp,
           CAST(NULL AS BIGINT) AS tx_index, 'not_applicable' AS execution_status,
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
           SUM(TRY_CAST(value_raw AS DECIMAL(38,0))) AS total
    FROM btc_io_rows
    GROUP BY block_id, tx_id, side
    HAVING COUNT(*) = COUNT(DISTINCT position)
       AND COUNT(*) = COUNT(CASE WHEN REGEXP_FULL_MATCH(value_raw, '^(0|[1-9][0-9]{0,37})$') THEN
                                       TRY_CAST(value_raw AS DECIMAL(38,0)) END)
       AND MIN(position) = 0 AND MAX(position) = COUNT(*) - 1
),
fee_source AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, t.block_id, t.tx_id, t.block_timestamp,
           'BTC' AS asset, 'satoshi' AS source_unit, 8 AS decimals, 'input_minus_output' AS fee_method,
           i.total - o.total AS amount,
           CAST(NULL AS DECIMAL(38,0)) AS base_component, CAST(NULL AS DECIMAL(38,0)) AS priority_component
    FROM btc_transactions AS t
    JOIN btc_io_totals AS i ON i.block_id = t.block_id AND i.tx_id = t.tx_id AND i.side = 'input'
    JOIN btc_io_totals AS o ON o.block_id = t.block_id AND o.tx_id = t.tx_id AND o.side = 'output'
    WHERE NOT t.is_coinbase AND i.row_count = t.input_count AND o.row_count = t.output_count
      AND i.total >= o.total AND o.total >= 0
      AND REGEXP_FULL_MATCH(t.input_raw, '^(0|[1-9][0-9]{0,37})$')
      AND REGEXP_FULL_MATCH(t.output_raw, '^(0|[1-9][0-9]{0,37})$')
      AND i.total = TRY_CAST(t.input_raw AS DECIMAL(38,0))
      AND o.total = TRY_CAST(t.output_raw AS DECIMAL(38,0))
    UNION ALL
    SELECT 'eth', 'mainnet', r.block_id, r.tx_id, t.block_timestamp,
           'ETH', 'wei', 18, 'execution_gas_excludes_blob',
           CAST(r.gas_used AS DECIMAL(38,0)) * CAST(r.effective_gas_price AS DECIMAL(38,0)),
           CASE WHEN b.base_fee_per_gas BETWEEN 0 AND r.effective_gas_price
                THEN CAST(r.gas_used AS DECIMAL(38,0)) * CAST(b.base_fee_per_gas AS DECIMAL(38,0)) END,
           CASE WHEN b.base_fee_per_gas BETWEEN 0 AND r.effective_gas_price
                THEN CAST(r.gas_used AS DECIMAL(38,0)) *
                     (CAST(r.effective_gas_price AS DECIMAL(38,0)) - CAST(b.base_fee_per_gas AS DECIMAL(38,0))) END
    FROM eth_receipts AS r
    JOIN eth_transactions AS t USING (block_id, tx_id)
    LEFT JOIN eth_blocks AS b ON b.block_id = t.block_id
    WHERE r.gas_used >= 0 AND r.effective_gas_price >= 0
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, tx_id, block_timestamp,
           'SOL', 'lamport_candidate', 9, 'reported_fee_unit_unverified',
           TRY_CAST(reported_fee_raw AS DECIMAL(38,0)), NULL, NULL
    FROM sol_transactions
    WHERE REGEXP_FULL_MATCH(reported_fee_raw, '^(0|[1-9][0-9]{0,19})$')
      AND TRY_CAST(reported_fee_raw AS DECIMAL(38,0)) BETWEEN 0 AND CAST('18446744073709551615' AS DECIMAL(38,0))
),
common_transaction_fees AS (
    SELECT blockchain, network, block_id, tx_id, block_timestamp, asset, source_unit,
           decimals, fee_method, CAST(amount AS VARCHAR) AS amount_raw,
           CAST(base_component AS VARCHAR) AS execution_base_fee_raw,
           CAST(priority_component AS VARCHAR) AS execution_priority_fee_raw
    FROM fee_source
),
common_execution_events AS (
    SELECT 'eth' AS blockchain, 'mainnet' AS network, block_id, tx_id, block_timestamp,
           'evm_log' AS event_type, log_index AS provider_index,
           CAST(NULL AS BIGINT) AS provider_parent_index, address AS program_or_contract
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
           CAST(TRY_CAST(o.value_raw AS DECIMAL(38,0)) AS VARCHAR) AS amount_raw,
           CAST(NULL AS VARCHAR) AS from_address, CAST(NULL AS VARCHAR) AS to_address,
           CAST(NULL AS VARCHAR) AS subject_address
    FROM btc_transaction_outputs AS o
    JOIN btc_transactions AS t USING (block_id, tx_id)
    WHERE t.is_coinbase IS NOT NULL AND REGEXP_FULL_MATCH(o.value_raw, '^(0|[1-9][0-9]{0,37})$')
      AND TRY_CAST(o.value_raw AS DECIMAL(38,0)) >= 0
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
           CAST(TRY_CAST(b.post_raw AS DECIMAL(38,0)) - TRY_CAST(b.pre_raw AS DECIMAL(38,0)) AS VARCHAR),
           NULL, NULL, b.address
    FROM sol_balance_changes AS b
    JOIN sol_transactions AS t USING (block_id, tx_id)
    WHERE REGEXP_FULL_MATCH(b.pre_raw, '^(0|[1-9][0-9]{0,19})$')
      AND REGEXP_FULL_MATCH(b.post_raw, '^(0|[1-9][0-9]{0,19})$')
      AND TRY_CAST(b.pre_raw AS DECIMAL(38,0)) BETWEEN 0 AND CAST('18446744073709551615' AS DECIMAL(38,0))
      AND TRY_CAST(b.post_raw AS DECIMAL(38,0)) BETWEEN 0 AND CAST('18446744073709551615' AS DECIMAL(38,0))
      AND TRY_CAST(b.post_raw AS DECIMAL(38,0)) <> TRY_CAST(b.pre_raw AS DECIMAL(38,0))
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
       COUNT(*) AS tx_count, CAST(SUM(amount) AS VARCHAR) AS total_raw,
       CAST(MAX(CASE WHEN 2 * fee_rank >= tx_count AND 2 * (fee_rank - 1) < tx_count THEN amount END)
            AS VARCHAR) AS p50_raw,
       CAST(MAX(CASE WHEN 10 * fee_rank >= 9 * tx_count AND 10 * (fee_rank - 1) < 9 * tx_count THEN amount END)
            AS VARCHAR) AS p90_raw,
       CAST(SUM(CASE WHEN ABS(2 * fee_rank - tx_count - 1) <= 1 THEN amount END)
            AS VARCHAR) AS median_numerator_raw,
       COUNT(CASE WHEN ABS(2 * fee_rank - tx_count - 1) <= 1 THEN 1 END) AS median_denominator,
       CAST(SUM(amount) AS VARCHAR) AS mean_numerator_raw, COUNT(*) AS mean_denominator
FROM ranked
GROUP BY blockchain, network, utc_date, asset, source_unit, decimals, fee_method
