# 区块链数仓设计模式

从封版快照 2026-11-26-review 归纳 12 个模式及 19 组实证案例。优缺点及适用条件是研究判断。对象与字段证据在生成时逐项比对基准 DWD。

[研究报告](../../reports/blockchain_data_modeling_v0.2.md)

- [父子实体拆分](parent-child.md) · 2 组案例
- [ARRAY 与 STRUCT 嵌套](nested-array.md) · 1 组案例
- [嵌套结构与扁平入口并存](nested-flat.md) · 1 组案例
- [交易与执行结果分离](execution-separation.md) · 2 组案例
- [事件日志与解码事件分离](decode-events.md) · 1 组案例
- [状态与变更分层](state-changes.md) · 2 组案例
- [并行版本与访问兼容](versions.md) · 2 组案例
- [地址导向的访问入口](address-access.md) · 1 组案例
- [时间分区与聚簇](partition-cluster.md) · 2 组案例
- [物化视图与加速访问](materialized-access.md) · 2 组案例
- [高精度金额与无损表示](precise-amount.md) · 1 组案例
- [跨链 Schema 复用](shared-schema.md) · 2 组案例
