SELECT t.block_id, t.tx_id, t.block_timestamp, t.from_address,
       COALESCE(t.to_address, r.contract_address) AS to_address, t.value_raw AS amount_raw
FROM eth_transactions AS t
JOIN eth_receipts AS r USING (block_id, tx_id)
WHERE r.status = 1 AND t.value_raw IS NOT NULL AND t.value_raw <> '0'
