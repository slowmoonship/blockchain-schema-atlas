common_blocks AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, block_id, block_height,
           CAST(NULL AS {{integer}}) AS slot, block_timestamp, reported_tx_count
    FROM btc_blocks
    UNION ALL
    SELECT 'eth', 'mainnet', block_id, block_height, NULL, block_timestamp, reported_tx_count FROM eth_blocks
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, block_height, slot, block_timestamp, reported_tx_count FROM sol_blocks
),
common_transactions AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, block_id, tx_id, block_timestamp,
           CAST(NULL AS {{integer}}) AS tx_index, 'not_applicable' AS execution_status,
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
           SUM({{safe_cast}}(value_raw AS {{decimal}})) AS total
    FROM btc_io_rows
    GROUP BY block_id, tx_id, side
    HAVING COUNT(*) = COUNT(DISTINCT position)
       AND COUNT(*) = COUNT(CASE WHEN {{regex}}(value_raw, '^(0|[1-9][0-9]{0,37})$') THEN
                                       {{safe_cast}}(value_raw AS {{decimal}}) END)
       AND MIN(position) = 0 AND MAX(position) = COUNT(*) - 1
),
fee_source AS (
    SELECT 'btc' AS blockchain, 'mainnet' AS network, t.block_id, t.tx_id, t.block_timestamp,
           'BTC' AS asset, 'satoshi' AS source_unit, 8 AS decimals, 'input_minus_output' AS fee_method,
           i.total - o.total AS amount,
           CAST(NULL AS {{decimal}}) AS base_component, CAST(NULL AS {{decimal}}) AS priority_component
    FROM btc_transactions AS t
    JOIN btc_io_totals AS i ON i.block_id = t.block_id AND i.tx_id = t.tx_id AND i.side = 'input'
    JOIN btc_io_totals AS o ON o.block_id = t.block_id AND o.tx_id = t.tx_id AND o.side = 'output'
    WHERE NOT t.is_coinbase AND i.row_count = t.input_count AND o.row_count = t.output_count
      AND i.total >= o.total AND o.total >= 0
      AND {{regex}}(t.input_raw, '^(0|[1-9][0-9]{0,37})$')
      AND {{regex}}(t.output_raw, '^(0|[1-9][0-9]{0,37})$')
      AND i.total = {{safe_cast}}(t.input_raw AS {{decimal}})
      AND o.total = {{safe_cast}}(t.output_raw AS {{decimal}})
    UNION ALL
    SELECT 'eth', 'mainnet', r.block_id, r.tx_id, t.block_timestamp,
           'ETH', 'wei', 18, 'execution_gas_excludes_blob',
           CAST(r.gas_used AS {{decimal}}) * CAST(r.effective_gas_price AS {{decimal}}),
           CASE WHEN b.base_fee_per_gas BETWEEN 0 AND r.effective_gas_price
                THEN CAST(r.gas_used AS {{decimal}}) * CAST(b.base_fee_per_gas AS {{decimal}}) END,
           CASE WHEN b.base_fee_per_gas BETWEEN 0 AND r.effective_gas_price
                THEN CAST(r.gas_used AS {{decimal}}) *
                     (CAST(r.effective_gas_price AS {{decimal}}) - CAST(b.base_fee_per_gas AS {{decimal}})) END
    FROM eth_receipts AS r
    JOIN eth_transactions AS t USING (block_id, tx_id)
    LEFT JOIN eth_blocks AS b ON b.block_id = t.block_id
    WHERE r.gas_used >= 0 AND r.effective_gas_price >= 0
    UNION ALL
    SELECT 'sol', 'mainnet', block_id, tx_id, block_timestamp,
           'SOL', 'lamport_candidate', 9, 'reported_fee_unit_unverified',
           {{safe_cast}}(reported_fee_raw AS {{decimal}}), NULL, NULL
    FROM sol_transactions
    WHERE {{regex}}(reported_fee_raw, '^(0|[1-9][0-9]{0,19})$')
      AND {{safe_cast}}(reported_fee_raw AS {{decimal}}) BETWEEN 0 AND CAST('18446744073709551615' AS {{decimal}})
),
common_transaction_fees AS (
    SELECT blockchain, network, block_id, tx_id, block_timestamp, asset, source_unit,
           decimals, fee_method, CAST(amount AS {{string}}) AS amount_raw,
           CAST(base_component AS {{string}}) AS execution_base_fee_raw,
           CAST(priority_component AS {{string}}) AS execution_priority_fee_raw
    FROM fee_source
),
common_execution_events AS (
    SELECT 'eth' AS blockchain, 'mainnet' AS network, block_id, tx_id, block_timestamp,
           'evm_log' AS event_type, log_index AS provider_index,
           CAST(NULL AS {{integer}}) AS provider_parent_index, address AS program_or_contract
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
           CAST({{safe_cast}}(o.value_raw AS {{decimal}}) AS {{string}}) AS amount_raw,
           CAST(NULL AS {{string}}) AS from_address, CAST(NULL AS {{string}}) AS to_address,
           CAST(NULL AS {{string}}) AS subject_address
    FROM btc_transaction_outputs AS o
    JOIN btc_transactions AS t USING (block_id, tx_id)
    WHERE t.is_coinbase IS NOT NULL AND {{regex}}(o.value_raw, '^(0|[1-9][0-9]{0,37})$')
      AND {{safe_cast}}(o.value_raw AS {{decimal}}) >= 0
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
           CAST({{safe_cast}}(b.post_raw AS {{decimal}}) - {{safe_cast}}(b.pre_raw AS {{decimal}}) AS {{string}}),
           NULL, NULL, b.address
    FROM sol_balance_changes AS b
    JOIN sol_transactions AS t USING (block_id, tx_id)
    WHERE {{regex}}(b.pre_raw, '^(0|[1-9][0-9]{0,19})$')
      AND {{regex}}(b.post_raw, '^(0|[1-9][0-9]{0,19})$')
      AND {{safe_cast}}(b.pre_raw AS {{decimal}}) BETWEEN 0 AND CAST('18446744073709551615' AS {{decimal}})
      AND {{safe_cast}}(b.post_raw AS {{decimal}}) BETWEEN 0 AND CAST('18446744073709551615' AS {{decimal}})
      AND {{safe_cast}}(b.post_raw AS {{decimal}}) <> {{safe_cast}}(b.pre_raw AS {{decimal}})
)
