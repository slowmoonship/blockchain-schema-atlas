# 父子实体拆分

[模式目录](index.md)

## 设计目的

为父交易和多值子记录各声明粒度，使子记录可以独立检索。

## 取舍

- 优点。避免将一项交易重复累加，也支持按子项定位。
- 代价。跨粒度统计需要明确关联键、序号和匹配范围。
- 适用条件。子项有稳定父标识或复合键，且常独立查询。
- 不适用条件。子项无稳定标识或极少有单独访问。

## 在其他数仓中的用法

持久保留父标识和父内序号，先检查重放与缺失再声明唯一性。

## 快照证据

同一 Solana 签名将交易记录与指令项联系起来。表键仍需数据验收。 [来源 1](https://solana.com/developers/docs/core)

- `bigquery-public-data.crypto_solana_mainnet_us.Transactions` · `object_type` `"TABLE"`；`signature` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Transactions.json)
- `bigquery-public-data.crypto_solana_mainnet_us.Instructions` · `object_type` `"TABLE"`；`tx_signature` `STRING/NULLABLE`；`index` `INTEGER/NULLABLE`；`parent_index` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Instructions.json)

Sui 关联表携带对象 ID、版本和交易摘要，具备分别面向交易与对象的访问粒度。 [来源 1](https://docs.sui.io/develop/sui-architecture/object-model)

- `bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION_OBJECT` · `object_type` `"TABLE"`；`transaction_digest` `STRING/REQUIRED`；`object_id` `STRING/REQUIRED`；`version` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/TRANSACTION_OBJECT.json)
- `bigquery-public-data.crypto_sui_mainnet_us.OBJECT` · `object_type` `"TABLE"`；`object_id` `STRING/REQUIRED`；`version` `INTEGER/REQUIRED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/OBJECT.json)
