-- One item of movement evidence per row. No aggregation across heterogeneous movement types.
SELECT blockchain, network, block_id, tx_id, block_timestamp, evidence_index, movement_type,
       evidence_type, coverage_scope, limitations, asset, source_unit, decimals, amount_raw,
       from_address, to_address, subject_address
FROM common_asset_movements
