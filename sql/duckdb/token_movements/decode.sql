-- Independent DuckDB decoder for raw Ethereum logs and Solana token instructions.
-- Amount words are converted with decimal strings. They are not cast to DOUBLE or INT64.

CREATE OR REPLACE MACRO hex_to_dec(h) AS (
  (WITH RECURSIVE nib AS (
    SELECT 1 AS i, '0' AS acc, lower(replace(h, '0x', '')) AS hex
    UNION ALL
    SELECT i + 1, (
      WITH RECURSIVE dig AS (
        SELECT length(nib.acc) AS pos,
          CASE substr(nib.hex, nib.i, 1)
            WHEN '0' THEN 0 WHEN '1' THEN 1 WHEN '2' THEN 2 WHEN '3' THEN 3 WHEN '4' THEN 4
            WHEN '5' THEN 5 WHEN '6' THEN 6 WHEN '7' THEN 7 WHEN '8' THEN 8 WHEN '9' THEN 9
            WHEN 'a' THEN 10 WHEN 'b' THEN 11 WHEN 'c' THEN 12 WHEN 'd' THEN 13 WHEN 'e' THEN 14
            WHEN 'f' THEN 15 END AS carry,
          '' AS built, nib.acc AS src
        UNION ALL
        SELECT pos - 1,
          (CAST(substr(src, pos, 1) AS INTEGER) * 16 + carry) // 10,
          printf('%d', (CAST(substr(src, pos, 1) AS INTEGER) * 16 + carry) % 10) || built,
          src
        FROM dig WHERE pos >= 1
      )
      SELECT CASE WHEN carry = 0 THEN COALESCE(NULLIF(ltrim(built, '0'), ''), '0')
        ELSE printf('%d', carry) || built END
      FROM dig WHERE pos = 0
    ), hex FROM nib WHERE i <= length(hex)
  )
  SELECT acc FROM nib WHERE i = length(hex) + 1)
);

CREATE OR REPLACE MACRO topic_addr(topic) AS ('0x' || right(lower(replace(topic, '0x', '')), 40));
CREATE OR REPLACE MACRO topic_ok(topic) AS (left(lower(replace(topic, '0x', '')), 24) = repeat('0', 24));
CREATE OR REPLACE MACRO has_iface(interfaces, name) AS ((',' || COALESCE(interfaces, '') || ',') LIKE ('%,' || name || ',%'));
CREATE OR REPLACE MACRO flow_type(source, destination, amount) AS (
  CASE
    WHEN amount = '0' THEN 'ZERO_AMOUNT'
    WHEN source = '0x0000000000000000000000000000000000000000' AND destination <> '0x0000000000000000000000000000000000000000' THEN 'MINT_CANDIDATE'
    WHEN destination = '0x0000000000000000000000000000000000000000' AND source <> '0x0000000000000000000000000000000000000000' THEN 'BURN_CANDIDATE'
    WHEN source = destination THEN 'SELF_TRANSFER'
    ELSE 'TRANSFER'
  END
);
CREATE OR REPLACE MACRO acct_at(accounts_json, loaded_json, idx) AS (
  CASE
    WHEN idx IS NULL OR idx < 0 THEN NULL
    WHEN idx < json_array_length(accounts_json) THEN json_extract_string(accounts_json, '$[' || idx || ']')
    WHEN idx < json_array_length(accounts_json) + json_array_length(loaded_json)
      THEN json_extract_string(loaded_json, '$[' || (idx - json_array_length(accounts_json)) || ']')
    ELSE NULL
  END
);
CREATE OR REPLACE MACRO acct_pos(accounts_json, loaded_json, indexes_json, pos) AS (
  acct_at(accounts_json, loaded_json, TRY_CAST(json_extract(indexes_json, '$[' || pos || ']') AS INTEGER))
);
CREATE OR REPLACE MACRO le64(payload) AS (
  hex_to_dec(
    substr(payload, 15, 2) || substr(payload, 13, 2) || substr(payload, 11, 2) || substr(payload, 9, 2) ||
    substr(payload, 7, 2) || substr(payload, 5, 2) || substr(payload, 3, 2) || substr(payload, 1, 2)
  )
);
CREATE OR REPLACE MACRO scale_amount(raw, decimals) AS (
  CASE
    WHEN raw IS NULL OR decimals IS NULL THEN NULL
    WHEN decimals = 0 THEN raw
    WHEN length(raw) <= decimals THEN
      CASE WHEN rtrim(repeat('0', CAST(decimals - length(raw) AS INTEGER)) || raw, '0') = '' THEN '0'
        ELSE '0.' || rtrim(repeat('0', CAST(decimals - length(raw) AS INTEGER)) || raw, '0') END
    WHEN rtrim(right(raw, CAST(decimals AS INTEGER)), '0') = '' THEN left(raw, CAST(length(raw) - decimals AS INTEGER))
    ELSE left(raw, CAST(length(raw) - decimals AS INTEGER)) || '.' || rtrim(right(raw, CAST(decimals AS INTEGER)), '0')
  END
);

CREATE OR REPLACE TEMP VIEW movements AS
WITH logs AS (
  SELECT *, lower(replace(data, '0x', '')) AS body,
    lower(topic0) AS t0, lower(topic1) AS t1, lower(topic2) AS t2, lower(topic3) AS t3,
    count(*) OVER (PARTITION BY lower(transaction_hash), log_index) AS copies
  FROM raw_logs
), shaped AS (
  SELECT *,
    CASE
      WHEN t0 = '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NULL AND length(body) = 64 THEN 'ERC20'
      WHEN t0 = '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NOT NULL AND body = '' THEN 'ERC721'
      WHEN t0 = '0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NOT NULL AND length(body) = 128 THEN 'ERC1155_SINGLE'
      WHEN t0 = '0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NOT NULL THEN 'ERC1155_BATCH'
      ELSE NULL
    END AS layout,
    CASE
      WHEN removed THEN 'removed'
      WHEN transaction_status = 'success' THEN 'success'
      WHEN transaction_status = 'reverted' THEN 'reverted'
      ELSE 'failed'
    END AS execution_status
  FROM logs
), batch AS (
  SELECT *,
    CASE WHEN layout = 'ERC1155_BATCH' AND length(body) >= 128 AND length(body) % 64 = 0
      THEN TRY_CAST(hex_to_dec(substr(body, 1, 64)) AS INTEGER) END AS ids_off,
    CASE WHEN layout = 'ERC1155_BATCH' AND length(body) >= 128 AND length(body) % 64 = 0
      THEN TRY_CAST(hex_to_dec(substr(body, 65, 64)) AS INTEGER) END AS vals_off
  FROM shaped
), batch_len AS (
  SELECT *,
    CASE WHEN ids_off IS NOT NULL AND ids_off >= 0 AND (ids_off * 2 + 64) <= length(body)
      THEN TRY_CAST(hex_to_dec(substr(body, ids_off * 2 + 1, 64)) AS INTEGER) END AS ids_len,
    CASE WHEN vals_off IS NOT NULL AND vals_off >= 0 AND (vals_off * 2 + 64) <= length(body)
      THEN TRY_CAST(hex_to_dec(substr(body, vals_off * 2 + 1, 64)) AS INTEGER) END AS vals_len
  FROM batch
), eth AS (
  SELECT case_id, 'ethereum' AS blockchain, 'mainnet' AS network, lower(transaction_hash) AS transaction_id,
    CAST(block_number AS VARCHAR) AS block_reference, lower(block_hash) AS block_hash,
    CASE WHEN layout = 'ERC1155_SINGLE' THEN log_index || ':0'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0 THEN log_index || ':' || item
      ELSE CAST(log_index AS VARCHAR) END AS event_reference,
    CASE
      WHEN layout IS NULL AND t0 IN (
        '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef',
        '0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62',
        '0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb') THEN 'UNKNOWN'
      WHEN layout IS NULL THEN 'UNKNOWN'
      WHEN layout = 'ERC20' AND (has_iface(interfaces, 'ERC721') OR has_iface(interfaces, 'ERC1155')) AND NOT has_iface(interfaces, 'ERC20') THEN 'AMBIGUOUS'
      WHEN layout = 'ERC721' AND (has_iface(interfaces, 'ERC20') OR has_iface(interfaces, 'ERC1155')) AND NOT has_iface(interfaces, 'ERC721') THEN 'AMBIGUOUS'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') AND (has_iface(interfaces, 'ERC20') OR has_iface(interfaces, 'ERC721')) AND NOT has_iface(interfaces, 'ERC1155') THEN 'AMBIGUOUS'
      WHEN layout = 'ERC20' THEN 'ERC20'
      WHEN layout = 'ERC721' THEN 'ERC721'
      ELSE 'ERC1155'
    END AS asset_standard,
    CASE
      WHEN layout = 'ERC20' THEN 'ERC20'
      WHEN layout = 'ERC721' THEN 'ERC721'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN 'ERC1155'
      ELSE NULL
    END AS candidate_standard,
    CASE WHEN length(lower(replace(address, '0x', ''))) = 40 THEN '0x' || lower(replace(address, '0x', '')) END AS asset_id,
    CASE
      WHEN layout = 'ERC721' THEN hex_to_dec(replace(t3, '0x', ''))
      WHEN layout = 'ERC1155_SINGLE' THEN hex_to_dec(substr(body, 1, 64))
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND item < ids_len THEN hex_to_dec(substr(body, (ids_off + 32 + item * 32) * 2 + 1, 64))
      ELSE NULL
    END AS token_id,
    CASE WHEN layout IS NOT NULL THEN topic_addr(t1) END AS operator_or_source,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN topic_addr(t2) WHEN layout IS NOT NULL THEN topic_addr(t2) END AS second_addr,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN topic_addr(t3) END AS third_addr,
    CASE
      WHEN layout = 'ERC20' THEN hex_to_dec(body)
      WHEN layout = 'ERC721' THEN '1'
      WHEN layout = 'ERC1155_SINGLE' THEN hex_to_dec(substr(body, 65, 64))
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND item < ids_len THEN hex_to_dec(substr(body, (vals_off + 32 + item * 32) * 2 + 1, 64))
      ELSE NULL
    END AS amount_raw,
    CASE WHEN layout = 'ERC721' THEN 'nft_unit' WHEN layout IS NOT NULL AND NOT (
      layout = 'ERC1155_BATCH' AND (ids_len IS NULL OR vals_len IS NULL OR ids_len <> vals_len OR ids_len = 0 OR ids_len > 4 OR vals_len > 4)
    ) THEN 'token_base_units' END AS amount_unit,
    CASE WHEN decimals_scope IN ('synthetic_defined', 'historical_block') THEN decimals END AS scoped_decimals,
    execution_status, copies, layout, interfaces, t0, t1, t2, t3, ids_len, vals_len, item, log_index,
    CASE
      WHEN layout = 'ERC1155_BATCH' AND (length(body) < 128 OR length(body) % 64 <> 0 OR ids_off IS NULL OR vals_off IS NULL) THEN 'MALFORMED_DYNAMIC_ARRAY'
      WHEN layout = 'ERC1155_BATCH' AND (ids_len IS NULL OR vals_len IS NULL) THEN 'MALFORMED_DYNAMIC_ARRAY'
      WHEN layout = 'ERC1155_BATCH' AND (ids_len > 4 OR vals_len > 4) THEN 'ARRAY_LENGTH_UNSUPPORTED'
      WHEN layout = 'ERC1155_BATCH' AND ids_len <> vals_len THEN 'ARRAY_LENGTH_MISMATCH'
      WHEN layout IS NULL AND t0 IN (
        '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef',
        '0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62',
        '0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb') THEN 'RECOGNIZED_SIGNATURE_BAD_LAYOUT'
      WHEN layout IS NULL THEN 'NO_RECOGNIZED_LAYOUT'
      WHEN layout = 'ERC721' THEN 'TOKEN_ID_IS_NOT_AN_AMOUNT'
      ELSE NULL
    END AS diagnostic
  FROM batch_len
  LEFT JOIN (SELECT * FROM (VALUES (0), (1), (2), (3)) v(item)) items
    ON layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0 AND item < ids_len AND ids_len <= 4
  WHERE layout IS DISTINCT FROM 'ERC1155_BATCH' OR item IS NOT NULL OR ids_len IS NULL OR vals_len IS NULL OR ids_len <> vals_len OR ids_len = 0 OR ids_len > 4
), eth_rows AS (
  SELECT case_id, blockchain, network, transaction_id, block_reference, block_hash, event_reference, asset_standard,
    candidate_standard, asset_id,
    token_id,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN second_addr ELSE operator_or_source END AS source_account,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN third_addr ELSE second_addr END AS destination_account,
    CAST(NULL AS VARCHAR) AS source_owner, CAST(NULL AS VARCHAR) AS destination_owner, CAST(NULL AS VARCHAR) AS authority,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN operator_or_source END AS operator,
    CASE
      WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED', 'RECOGNIZED_SIGNATURE_BAD_LAYOUT', 'NO_RECOGNIZED_LAYOUT') THEN NULL
      WHEN layout = 'ERC1155_BATCH' AND ids_len = 0 THEN 'EMPTY_BATCH'
      ELSE flow_type(
        CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN second_addr ELSE operator_or_source END,
        CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN third_addr ELSE second_addr END,
        COALESCE(amount_raw, '1'))
    END AS movement_type,
    CASE WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED', 'RECOGNIZED_SIGNATURE_BAD_LAYOUT', 'NO_RECOGNIZED_LAYOUT') OR (layout = 'ERC1155_BATCH' AND ids_len = 0) THEN NULL ELSE amount_raw END AS amount_raw,
    CASE WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED', 'RECOGNIZED_SIGNATURE_BAD_LAYOUT', 'NO_RECOGNIZED_LAYOUT') OR (layout = 'ERC1155_BATCH' AND ids_len = 0) THEN NULL ELSE amount_unit END AS amount_unit,
    CASE WHEN candidate_standard = 'ERC20'
      AND diagnostic IS DISTINCT FROM 'RECOGNIZED_SIGNATURE_BAD_LAYOUT'
      AND scoped_decimals IS NOT NULL THEN scoped_decimals END AS decimals,
    CAST(NULL AS VARCHAR) AS amount_display,
    CAST(NULL AS VARCHAR) AS origin_amount_raw, CAST(NULL AS VARCHAR) AS recipient_amount_raw, CAST(NULL AS VARCHAR) AS fee_raw,
    'event' AS evidence_type,
    CASE
      WHEN execution_status <> 'success' THEN 'NOT_EXECUTED'
      WHEN layout IN ('ERC20', 'ERC721') AND NOT (topic_ok(t1) AND topic_ok(t2)) THEN 'NON_CANONICAL_ADDRESS'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') AND NOT (topic_ok(t1) AND topic_ok(t2) AND topic_ok(t3)) THEN 'NON_CANONICAL_ADDRESS'
      WHEN diagnostic = 'RECOGNIZED_SIGNATURE_BAD_LAYOUT' THEN 'INVALID_ABI'
      WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED') THEN 'INVALID_ABI'
      WHEN layout IS NULL THEN 'UNKNOWN_STANDARD'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = 0 THEN 'EMPTY_BATCH'
      WHEN asset_standard = 'AMBIGUOUS' THEN 'AMBIGUOUS'
      WHEN copies > 1 THEN 'DUPLICATE_EVENT'
      WHEN has_iface(interfaces, candidate_standard) THEN 'INTERFACE_CONFIRMED'
      ELSE 'LAYOUT_ONLY'
    END AS verification_status,
    execution_status,
    CASE WHEN layout = 'ERC1155_SINGLE' THEN 0 WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0 THEN item END AS batch_item_index,
    CAST(NULL AS INTEGER) AS instruction_index, CAST(NULL AS INTEGER) AS inner_instruction_index,
    CAST(NULL AS INTEGER) AS parent_instruction_index, CAST(NULL AS VARCHAR) AS program_id, CAST(NULL AS VARCHAR) AS instruction_type,
    CASE
      WHEN copies > 1 AND execution_status = 'success' AND asset_standard <> 'AMBIGUOUS' AND layout IS NOT NULL
        AND NOT (layout IN ('ERC20', 'ERC721') AND NOT (topic_ok(t1) AND topic_ok(t2)))
        THEN 'DUPLICATE_EVENT_IDENTITY'
      WHEN layout IN ('ERC20', 'ERC721') AND NOT (topic_ok(t1) AND topic_ok(t2)) THEN 'NON_CANONICAL_INDEXED_ADDRESS'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') AND NOT (topic_ok(t1) AND topic_ok(t2) AND topic_ok(t3)) THEN 'NON_CANONICAL_INDEXED_ADDRESS'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = 0 THEN 'EMPTY_BATCH'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0
        AND count(*) OVER (PARTITION BY transaction_id, log_index, token_id) > 1 THEN 'DUPLICATE_TOKEN_ID_IN_BATCH'
      ELSE diagnostic
    END AS diagnostic
  FROM eth
), sol AS (
  SELECT i.*, lower(data_hex) AS raw_data,
    CASE WHEN transaction_status = 'success' THEN 'success' ELSE 'failed' END AS execution_status,
    CASE WHEN program_id_index IS NULL THEN program_id ELSE acct_at(accounts_json, loaded_json, program_id_index) END AS resolved_program,
    acct_pos(accounts_json, loaded_json, indexes_json, 0) AS a0,
    acct_pos(accounts_json, loaded_json, indexes_json, 1) AS a1,
    acct_pos(accounts_json, loaded_json, indexes_json, 2) AS a2,
    acct_pos(accounts_json, loaded_json, indexes_json, 3) AS a3,
    json_array_length(indexes_json) AS account_count,
    TRY_CAST(hex_to_dec(substr(lower(data_hex), 1, 2)) AS INTEGER) AS discriminator,
    substr(lower(data_hex), 3) AS payload
  FROM raw_instructions i
), sol_rows AS (
  SELECT case_id, 'solana' AS blockchain, 'mainnet' AS network, signature AS transaction_id,
    CAST(slot AS VARCHAR) AS block_reference, block_hash,
    printf('%d.%d', instruction_index, COALESCE(inner_instruction_index, -1)) AS event_reference,
    CASE
      WHEN resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA' THEN 'SPL_TOKEN'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'TOKEN2022'
      ELSE 'UNKNOWN'
    END AS asset_standard,
    CASE
      WHEN resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA' THEN 'SPL_TOKEN'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'TOKEN2022'
      ELSE NULL
    END AS candidate_standard,
    CASE discriminator
      WHEN 12 THEN a1 WHEN 14 THEN a0 WHEN 7 THEN a0 WHEN 8 THEN a1 WHEN 15 THEN a1 WHEN 1 THEN a1
      ELSE NULL
    END AS asset_id,
    CAST(NULL AS VARCHAR) AS token_id,
    CASE discriminator
      WHEN 3 THEN a0 WHEN 12 THEN a0 WHEN 8 THEN a0 WHEN 15 THEN a0 WHEN 9 THEN a0 WHEN 17 THEN a0 WHEN 1 THEN a0
      ELSE NULL
    END AS source_account,
    CASE discriminator
      WHEN 3 THEN a1 WHEN 12 THEN a2 WHEN 7 THEN a1 WHEN 14 THEN a1 WHEN 9 THEN a1
      ELSE NULL
    END AS destination_account,
    CAST(NULL AS VARCHAR) AS source_owner, CAST(NULL AS VARCHAR) AS destination_owner,
    CASE discriminator
      WHEN 3 THEN a2 WHEN 12 THEN a3 WHEN 7 THEN a2 WHEN 14 THEN a2 WHEN 8 THEN a2 WHEN 15 THEN a2 WHEN 9 THEN a2
      ELSE NULL
    END AS authority,
    CAST(NULL AS VARCHAR) AS operator,
    CASE discriminator
      WHEN 3 THEN CASE WHEN le64(payload) = '0' THEN 'ZERO_AMOUNT' ELSE 'TRANSFER' END
      WHEN 12 THEN CASE WHEN le64(payload) = '0' THEN 'ZERO_AMOUNT' ELSE 'TRANSFER' END
      WHEN 7 THEN 'MINT' WHEN 14 THEN 'MINT' WHEN 8 THEN 'BURN' WHEN 15 THEN 'BURN'
      WHEN 9 THEN 'ACCOUNT_CLOSE' WHEN 17 THEN 'SYNC_NATIVE' WHEN 1 THEN 'ACCOUNT_INIT'
      ELSE NULL
    END AS movement_type,
    CASE
      WHEN confidential OR discriminator NOT IN (3, 12, 7, 14, 8, 15) THEN NULL
      WHEN discriminator IN (3, 7, 8) AND length(payload) = 16 THEN le64(payload)
      WHEN discriminator IN (12, 14, 15) AND length(payload) = 18 THEN le64(payload)
      ELSE NULL
    END AS amount_raw,
    'token_base_units' AS amount_unit,
    decimals, decimals_scope, execution_status, resolved_program, discriminator, payload, account_count,
    confidential, hook, fee_bps, fee_max, fee_scope, owners_json, a0, a1, a2, a3, instruction_index,
    inner_instruction_index, parent_instruction_index, raw_data, indexes_json, program_id_index
  FROM sol
)
SELECT case_id, blockchain, network, transaction_id, block_reference, block_hash, event_reference,
  asset_standard, candidate_standard, asset_id, token_id, source_account, destination_account,
  source_owner, destination_owner, authority, operator, movement_type, amount_raw, amount_unit, decimals,
  scale_amount(amount_raw, decimals) AS amount_display,
  origin_amount_raw, recipient_amount_raw, fee_raw, evidence_type, verification_status, execution_status,
  batch_item_index, instruction_index, inner_instruction_index, parent_instruction_index, program_id,
  instruction_type, diagnostic
FROM eth_rows
UNION ALL
SELECT case_id, blockchain, network, transaction_id, block_reference, block_hash, event_reference,
  CASE WHEN missing OR program_unknown THEN CASE WHEN program_unknown THEN 'UNKNOWN' ELSE NULL END ELSE asset_standard END,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE candidate_standard END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE asset_id END,
  NULL,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE source_account END,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE destination_account END,
  CASE WHEN instruction_name = 'InitializeAccount' THEN a2
    WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') THEN json_extract_string(owners_json, '$.' || source_account)
    ELSE NULL END,
  CASE WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') AND instruction_name <> 'InitializeAccount'
    THEN json_extract_string(owners_json, '$.' || destination_account) ELSE NULL END,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE authority END,
  NULL,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL
    WHEN confidential THEN 'UNSUPPORTED_EXTENSION' ELSE movement_name END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE amount_value END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential OR amount_value IS NULL THEN NULL ELSE 'token_base_units' END,
  CASE WHEN amount_value IS NULL OR confidential OR bad_layout OR missing OR program_unknown THEN NULL ELSE shown_decimals END,
  scale_amount(
    CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE amount_value END,
    CASE WHEN amount_value IS NULL OR confidential OR bad_layout OR missing OR program_unknown THEN NULL ELSE shown_decimals END),
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE origin_amount END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE recipient_amount END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE fee_amount END,
  'instruction',
  CASE
    WHEN length(COALESCE(raw_data, '')) < 2 OR length(raw_data) % 2 <> 0 THEN 'INVALID_INSTRUCTION'
    WHEN missing THEN 'UNRESOLVED_ADDRESS'
    WHEN program_unknown THEN 'UNKNOWN_PROGRAM'
    WHEN bad_layout THEN 'INVALID_INSTRUCTION'
    WHEN execution_status <> 'success' THEN 'NOT_EXECUTED'
    ELSE status_name
  END,
  execution_status,
  NULL, instruction_index, inner_instruction_index, parent_instruction_index,
  resolved_program,
  CASE WHEN missing OR program_unknown OR length(COALESCE(raw_data, '')) < 2 THEN NULL ELSE instruction_name END,
  CASE
    WHEN length(COALESCE(raw_data, '')) < 2 OR length(raw_data) % 2 <> 0 THEN 'MALFORMED_INSTRUCTION'
    WHEN missing THEN 'ADDRESS_LOOKUP_MISS'
    WHEN program_unknown THEN 'NOT_TOKEN_PROGRAM'
    WHEN bad_layout THEN layout_diagnostic
    WHEN execution_status <> 'success' THEN CASE WHEN base_diagnostic IS NULL THEN 'FAILED_TRANSACTION_IS_INTENT_ONLY' ELSE base_diagnostic || ';FAILED_TRANSACTION_IS_INTENT_ONLY' END
    ELSE base_diagnostic
  END
FROM (
  SELECT s.*,
    (json_array_length(indexes_json) > 4
      OR (json_array_length(indexes_json) > 0 AND a0 IS NULL)
      OR (json_array_length(indexes_json) > 1 AND a1 IS NULL)
      OR (json_array_length(indexes_json) > 2 AND a2 IS NULL)
      OR (json_array_length(indexes_json) > 3 AND a3 IS NULL)
      OR (program_id_index IS NOT NULL AND resolved_program IS NULL)) AS missing,
    resolved_program NOT IN ('TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA', 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb') AS program_unknown,
    CASE discriminator
      WHEN 1 THEN 'InitializeAccount' WHEN 3 THEN 'Transfer' WHEN 7 THEN 'MintTo' WHEN 8 THEN 'Burn'
      WHEN 9 THEN 'CloseAccount' WHEN 12 THEN 'TransferChecked' WHEN 14 THEN 'MintToChecked'
      WHEN 15 THEN 'BurnChecked' WHEN 17 THEN 'SyncNative' ELSE NULL END AS instruction_name,
    CASE discriminator WHEN 1 THEN 3 WHEN 3 THEN 3 WHEN 7 THEN 3 WHEN 8 THEN 3 WHEN 9 THEN 3
      WHEN 12 THEN 4 WHEN 14 THEN 4 WHEN 15 THEN 4 WHEN 17 THEN 1 ELSE NULL END AS required_accounts,
    CASE WHEN discriminator IN (3, 7, 8) THEN 16 WHEN discriminator IN (12, 14, 15) THEN 18
      WHEN discriminator IN (1, 9, 17) THEN 0 ELSE NULL END AS required_payload
  FROM sol_rows s
) base
CROSS JOIN LATERAL (
  SELECT
    (instruction_name IS NULL OR account_count < required_accounts OR length(payload) <> required_payload
      OR (account_count > required_accounts AND resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA')) AS bad_layout,
    CASE
      WHEN instruction_name IS NULL THEN 'DISCRIMINATOR_' || COALESCE(CAST(discriminator AS VARCHAR), 'NONE')
      WHEN account_count < required_accounts OR length(payload) <> required_payload THEN 'ACCOUNT_OR_DATA_LAYOUT'
      WHEN account_count > required_accounts THEN 'UNEXPECTED_EXTRA_ACCOUNT'
      ELSE NULL
    END AS layout_diagnostic,
    CASE
      WHEN discriminator IN (3, 12) AND length(payload) = CASE WHEN discriminator = 3 THEN 16 ELSE 18 END AND le64(payload) = '0' THEN 'ZERO_AMOUNT'
      WHEN discriminator IN (3, 12) THEN 'TRANSFER'
      WHEN discriminator IN (7, 14) THEN 'MINT'
      WHEN discriminator IN (8, 15) THEN 'BURN'
      WHEN discriminator = 9 THEN 'ACCOUNT_CLOSE'
      WHEN discriminator = 17 THEN 'SYNC_NATIVE'
      WHEN discriminator = 1 THEN 'ACCOUNT_INIT'
      ELSE NULL
    END AS movement_name,
    CASE WHEN discriminator IN (3, 7, 8, 12, 14, 15) AND length(payload) >= 16 THEN le64(payload) END AS amount_value
) calculated
CROSS JOIN LATERAL (
  SELECT
    CASE
      WHEN decimals_scope IN ('synthetic_defined', 'historical_block') AND decimals IS NOT NULL THEN decimals
      WHEN decimals_scope IN ('synthetic_defined', 'historical_block') AND discriminator IN (12, 14, 15) AND length(payload) = 18
        THEN CAST(hex_to_dec(substr(payload, 17, 2)) AS INTEGER)
      ELSE NULL
    END AS shown_decimals,
    CASE
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND confidential THEN 'UNSUPPORTED_CONFIDENTIAL_TRANSFER'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND (hook OR (account_count > required_accounts AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT'))) THEN 'UNSUPPORTED_TRANSFER_HOOK'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') AND fee_bps IS NOT NULL AND fee_scope IN ('synthetic_defined', 'historical_slot') THEN 'FEE_MODEL_APPLIED'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') THEN 'TOKEN2022_EXTENSIONS_UNVERIFIED'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('ACCOUNT_CLOSE', 'SYNC_NATIVE', 'ACCOUNT_INIT') THEN 'NOT_A_TOKEN_AMOUNT'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'TOKEN2022_EXTENSIONS_UNVERIFIED'
      WHEN movement_name IN ('ACCOUNT_CLOSE', 'SYNC_NATIVE', 'ACCOUNT_INIT') THEN 'NOT_A_TOKEN_AMOUNT'
      ELSE 'INSTRUCTION_OBSERVED'
    END AS status_name,
    CASE
      WHEN confidential THEN 'CONFIDENTIAL_AMOUNT_UNOBSERVED'
      WHEN hook OR (resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND account_count > required_accounts AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT')) THEN 'EXTRA_ACCOUNTS_OR_HOOK'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') AND fee_bps IS NOT NULL AND fee_scope IN ('synthetic_defined', 'historical_slot') THEN 'FEE_WITHHELD_FROM_TRANSFER_AMOUNT'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') THEN 'RECIPIENT_AMOUNT_NOT_ASSUMED'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'EXTENSIONS_NOT_VERIFIED'
      WHEN movement_name = 'ACCOUNT_CLOSE' THEN 'LAMPORT_DESTINATION_IS_NOT_A_TOKEN_TRANSFER'
      WHEN movement_name = 'SYNC_NATIVE' THEN 'NATIVE_BALANCE_SYNC_NOT_A_PEER_TRANSFER'
      WHEN movement_name = 'ACCOUNT_INIT' THEN 'INITIALIZATION_IS_NOT_A_TRANSFER'
      ELSE NULL
    END AS base_diagnostic,
    CASE
      WHEN resolved_program <> 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' OR confidential OR hook OR fee_bps IS NULL OR fee_scope NOT IN ('synthetic_defined', 'historical_slot') OR movement_name NOT IN ('TRANSFER', 'ZERO_AMOUNT') THEN NULL
      ELSE LEAST(
        (CAST(amount_value AS HUGEINT) * fee_bps + 9999) // 10000,
        CAST(fee_max AS HUGEINT))
    END AS fee_value
) fee_calc
CROSS JOIN LATERAL (
  SELECT
    CASE WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') AND NOT confidential THEN amount_value END AS origin_amount,
    CASE
      WHEN confidential OR movement_name NOT IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') THEN NULL
      WHEN status_name = 'FEE_MODEL_APPLIED' THEN CAST(CAST(amount_value AS HUGEINT) - fee_value AS VARCHAR)
      WHEN status_name IN ('TOKEN2022_EXTENSIONS_UNVERIFIED', 'UNSUPPORTED_TRANSFER_HOOK', 'FEE_CONFIG_NOT_HISTORICAL') THEN NULL
      WHEN movement_name = 'BURN' THEN '0'
      ELSE amount_value
    END AS recipient_amount,
    CASE
      WHEN status_name = 'FEE_MODEL_APPLIED' THEN CAST(fee_value AS VARCHAR)
      WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') AND resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA' AND NOT confidential THEN '0'
      ELSE NULL
    END AS fee_amount
) amounts;

