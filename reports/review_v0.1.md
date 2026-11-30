# SlowMoonShip Blockchain Schema Atlas V0.1 独立技术 Review

2026-11-26 UTC。基线提交 c1e05ffbb211f8febd6e90b66824cff4e533a93d。证据分别来自 2026-11-26 和 2026-11-26-review 快照。

## 摘要

- **确认两个漏采且可读的发布方数据集。** ENS Labs 的 web3-publicgoods.ens 与 Flashbots 的 web3-publicgoods.mempool_dumpster 已补入，分别提供 ENS 协议派生数据和 Ethereum 内存池观测。Aleo 与 Base 相关 x402 发布的真实后端已核对，当前直接访问仍受限。另取得 18 条旧 Analytics Hub 发布记录的真实区域源标识。 [ENS Labs](https://ens.domains/blog/post/google-bigquery-community-dataset) · [Flashbots](https://collective.flashbots.net/t/gcp-mempool-dumpster-public-data/4730) · [Google 历史区域表](https://docs.cloud.google.com/blockchain-analytics/docs/locations)
- **入口、底层资源和 Schema 使用独立口径。** 基线 451 个表/视图入口按确证映射归并为 434 个对象，有 258 种严格 Schema。复核快照为 523 个入口、506 个对象及 316 种严格 Schema。血缘不可见的入口仍独立保留。
- **修复影响复现与图谱解释的缺陷。** 分页增加响应校验，差异检查减少重复缺失提示，覆盖矩阵处理部分不可访问，未知 SQL 提交状态会中止后续作业。新快照通过 16 项流水线检查及 14 个测试，基线及复核图源分别实渲染 105 和 135 个。

[逐项机器证据](review_evidence_v0.1.json) · [最新数据目录](../catalog/index.md) · [图表](../diagrams/index.md) · [复核验收](acceptance_v0.1.md) · [复核 Manifest](../data/snapshots/2026-11-26-review/manifest.json)

## 覆盖、入口及原始权限反馈

重新枚举 Google 与发布方项目，复查官方支持、地区、历史公告、Marketplace 与第三方发布目录。根据公开证据查 Sharing listing 元数据，再独立调用 BigQuery 的 datasets.get 和 tables.list 检验能否直读。文档直链、订阅后可在本项目创建的名称、后台源 ID 分别记录。常见路径探测的 404 只说明该路径本次未找到。 [Google 公共数据集](https://docs.cloud.google.com/bigquery/public-data) · [Sharing 访问说明](https://docs.cloud.google.com/bigquery/docs/analytics-hub-view-subscribe-listings)

| 对象 | 核对结果 |
| --- | --- |
| Base | Google 指向 base-data-pdp.base_mainnet，403。Tektonic x402 listing 可读，源为 1035301635708.tektonic_x402，直读 403。发布示例的 web3-publicgoods.tektonic_x402 同样 403。覆盖范围限于 Base、Solana 的 x402 支付。Google 另有 Base 公共 Pub/Sub。 [Google 支持目录](https://docs.cloud.google.com/blockchain-analytics/docs/supported-datasets) · [Tektonic](https://tektonic.company/blog/x402-analytics-solana-base) · [Google Pub/Sub](https://cloud.google.com/application/web3/discover/realtime-blockchain-events-with-pubsub) |
| Aleo | 官方目录路径 404。公开 listing 源为 871317139806.crypto_aleo_mainnet，直接读取 403。官方案例支持集成存在。 [Google 案例](https://cloud.google.com/customers/aleo) · [发布记录](https://medium.com/google-cloud/aleo-blockchain-datasets-are-now-available-on-google-bigquery-5269b4d57da0) |
| MANTRA | 官方目录路径 404。发布方说明 Google Cloud 验证者、基础设施及测试网 faucet，未提供第二个可直读的 BigQuery ID。 [MANTRA](https://mantrachain.io/resources/announcements/mantra-partners-with-google-cloud) |
| 0G | 官方目录路径 404。协议方有主网与测试网浏览器及 RPC，未找到可直读 BigQuery 备选入口。 [0G Builder Hub](https://build.0g.ai/chain) |
| Celo | Nansen 历史 BigQuery 路径 403，公共项目其他探测路径 404。Nansen API 仍列 Celo，API 可用性与 BigQuery 权限分别判定。 [Blockchain ETL 目录](https://github.com/blockchain-etl/public-datasets) · [Nansen API](https://docs.nansen.ai/reference/chains) |
| Monero | Google 源未列，路径探测 404。协议方提供本地节点原始导出。复核未证实公开 BigQuery 数据集。 [Monero](https://docs.getmonero.org/interacting/monero-blockchain-export-reference/) |
| BNB Chain | crypto_bnb 与 crypto_bsc 均返回 404。Bitquery 提供公开 S3 样本和商业 BigQuery 交付。复核未证实可直读公开 BigQuery 数据集。 [Bitquery BSC](https://docs.bitquery.io/docs/cloud/bsc/) |
| TON | Google 源未列，路径探测 404。查到第三方分析产品和导入方案，未核验到可直读公开 BigQuery ID。 [SonarX](https://www.sonarx.com/chains/ton) |
| Hyperliquid | Google 源未列，路径探测 404。协议历史档案位于 S3，Bitquery 提供商业交付。复核未证实公开 BigQuery 数据集。 [Hyperliquid](https://hyperliquid.gitbook.io/hyperliquid-docs/historical-data) · [Bitquery](https://docs.bitquery.io/docs/perpetuals/hyperliquid/hyperliquid-historical-data/) |

辅助源 preimagedb.preimages 可读，是 ENS 构建所用的通用哈希原像资料，排除在链级计数之外。ENS 与 Flashbots 都按 Ethereum 计链。ENS 发布文档的 BigQuery 作业链接含 us-central1，旧解析会截取 us 当作数据集，已修复并加回归测试。 [ENS ETL](https://github.com/ensdomains/ens-bigquery)

### 基线 27 个不可访问标识逐项判定

| 注册标识 | 基线 HTTP | 复核 HTTP | 分类 | 证据 |
| --- | --- | --- | --- | --- |
| `base-data-pdp.base_mainnet` | 403 | 403 | 权限 403 | 当前身份被拒绝。无证据确定对象已删除、区域错误或原访问条件。 |
| `bigquery-public-data.0g_mainnet` | 404 | 404 | 官方入口 404 | 文档标识仍存在，当前 REST 找不到。没有证据在错误标识、下线与可见性之间作唯一归因。 |
| `bigquery-public-data.aleo_blockchain` | 404 | 404 | 官方入口 404 | 另有公开 Analytics Hub 发布元数据；数字源项目直接读返回 403，详见快照。 |
| `bigquery-public-data.crypto_avalanche` | 404 | 404 | 疑似错误标识 | 仅第三方示例支持此路径。Google 列出的可读入口为 goog_blockchain_avalanche_contract_chain_us。 |
| `bigquery-public-data.crypto_polygon_mumbai` | 404 | 404 | 历史发布未能核验 | 公告有 Mumbai 网络，第三方示例路径返回 404。无删除或区域错误实证。 |
| `bigquery-public-data.mantra_mainnet` | 404 | 404 | 官方入口 404 | 文档标识仍存在，当前 REST 找不到。没有证据在错误标识、下线与可见性之间作唯一归因。 |
| `goog-blockchain.arbitrum_one_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.arbitrum_one_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.arbitrum_one_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.arbitrum_one_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.avalanche_contract_chain_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.avalanche_contract_chain_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.avalanche_contract_chain_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.avalanche_contract_chain_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.cronos_mainnet_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.cronos_mainnet_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.cronos_mainnet_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.cronos_mainnet_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.ethereum_goerli_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.ethereum_goerli_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.ethereum_goerli_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.ethereum_goerli_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.ethereum_mainnet_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.ethereum_mainnet_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.ethereum_mainnet_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.ethereum_mainnet_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.fantom_opera_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.fantom_opera_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.fantom_opera_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.fantom_opera_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.optimism_mainnet_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.optimism_mainnet_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.optimism_mainnet_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.optimism_mainnet_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.polygon_mainnet_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.polygon_mainnet_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.polygon_mainnet_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.polygon_mainnet_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.tron_mainnet_eu` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.tron_mainnet_eu，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `goog-blockchain.tron_mainnet_us` | 403 | 403 | 已废弃及权限 | 官方已废弃。发布清单源为 938420344946.tron_mainnet_us，直读 UNAVAILABLE。旧路径的 403 无法证明删除。 |
| `lakehouse-public-data.crypto_ethereum` | 404 | 404 | 其他产品入口 | 官方 Lakehouse 目录列出该标识。BigQuery 传统 Dataset REST 返回 404，未建立 Lakehouse 连接。 |
| `nansen-public-data.crypto_celo` | 403 | 403 | 权限 403 | 当前身份被拒绝。无证据确定对象已删除、区域错误或原访问条件。 |
| `nansen-public-data.crypto_fantom` | 403 | 403 | 权限 403 | 当前身份被拒绝。无证据确定对象已删除、区域错误或原访问条件。 |

其中 21 个返回 403，6 个返回 404。18 个 goog-blockchain 历史标识的弃用由官方文档支持，发布清单的实际源位于数字项目。能读 listing 不代表能直接读取后端。**没有旧标识可确证属于区域错误。** 另有两个仅属性可读的 Polkadot 和 Kusama 数据集，表接口明确表示链接解除。这两项未进入 27 个完全不可访问项。 [Google 历史位置](https://docs.cloud.google.com/blockchain-analytics/docs/locations) · [Lakehouse 公共数据目录](https://docs.cloud.google.com/lakehouse/docs/public-datasets)

## 去重及资源证据

| 指标 | 基线 | 复核 |
| --- | --- | --- |
| 公链 | 37 | 37 |
| 数据集标识 | 80 | 104 |
| 完整可读标识 | 51 | 53 |
| 可读入口中的已识别独立数据集 | 50 | 52 |
| 表/视图访问入口 | 451 | 523 |
| 按确证别名及视图投影去重后的对象 | 434 | 506 |
| 严格 Schema 种数 | 258 | 316 |
| 结构 Schema 种数 | 257 | 314 |
| 全部字段路径 | 11270 | 11911 |

- 两个公开 Ethereum Analytics ID 的 sourceDataset 同为 267067226573.ethereum_us，12 个同名对象的表型与严格 Schema 一致。合并 12 组入口。
- 对视图定义，仅在精确单对象全列投影和 Schema 一致时归并。基线 5 个、复核 5 个直接投影符合口径。含过滤、计算或未披露定义的对象独立保留。
- 基线有 109 组重复严格 Schema。Clone、不同发布方同名表、没有明确同源映射的 EU/US 资源均独立保留。文档的“迁移”只证明迁移关系，对象归并仍需证据。
- 已识别独立数据集仅统计完整可读入口，按明确关联的源 ID 折叠。未披露血缘与不可访问资源保留在注册表，**真实物理独立总数无法确证**。严格指纹使用字段路径、类型、模式及类型参数，未纳入业务定义、分区与快照内容。

## 字段、表粒度与候选关联

逐项对照了基线 731 条结构说明、2,043 条部分释义、74 个未核验粒度和 331 条推测边。机器证据列出每个路径的原始英文可见性及复核证据级别。DWD 与字典新增 semantic_status、semantic_source_url、semantic_note，把发布者元数据、文档支持、合理推断和未知分开。

2,774 个优先字段中，1368 个有发布者英文定义，0 个有直接文档标注，1024 个仍为推断，375 个语义未知，7 个字段随基线中一张 dbt 临时表在本次列表中消失。本次为其中 46 个优先路径补入有证据的中文释义；其它既有英文原文继续保留。74 个粒度缺口中 4 个获文档级粒度解释，70 个仍待核验。331 条基线推测关系中保留 330 条为未证实候选，移除 1 条。

| 关键语义 | 证据与界限 |
| --- | --- |
| 时间 | BigQuery TIMESTAMP 表示绝对时间点，DATETIME 表示民用时间。整型时间戳的秒、毫秒或微秒需逐列核验。Ethereum Analytics 的 block_timestamp 有官方分区说明，刷新或采集时间属于独立语义。 [BigQuery 类型](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/data-types) · [Google Schema](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| Ethereum 金额与余额 | 两个 Analytics 入口的 transactions.value、value_lossless、accounts_state.balance 在发布者元数据中给出 Wei。无损十进制文本可保留 UINT256 精度。BIGNUMERIC 的类型容量与以上字段的精度契约需分别解读。 [Google Ethereum 数据模型](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| 地址与 Gas | Google 说明 Analytics 地址按小写索引，其他链与发布者按各自定义。官方示例把 gas_used 与 effective_gas_price 分开。 [Google Schema](https://docs.cloud.google.com/blockchain-analytics/docs/schema) · [Google Ethereum 示例](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| Bitcoin 金额与手续费 | 协议 UTXO 输出值以 satoshi 表示。复核表的 outputs.value 只称 base currency，transactions.fee 无原始字段说明，两列的 ETL 单位保留待核验。 [Bitcoin 交易参考](https://developer.bitcoin.org/reference/transactions.html) |
| Solana 余额与手续费 | 发布者说明确认 Accounts.lamports 单位。RPC 交易费为 lamport，BigQuery Transactions.fee 未附说明，登记为有文档依据的映射推断。Token 余额的原始量、UI 量和 decimals 保持分离。 [Solana RPC](https://solana.com/docs/rpc/http/gettransaction) |

推测边逐对检查字段存在、类型别名兼容和非 REPEATED 模式。移除 Stellar 同概念跨版本的 history_transactions_v2 到 history_transactions 候选关联。程序避免重名目标被覆盖，类型冲突时继续尝试其他明确候选，ER 虚线保留候选标识。原有声明边和文档例证仍独立。键的唯一性、基数、孤儿记录以及数据历史重叠无法从 Schema 确认。

## 工程发现和修复

| 审计项 | 风险 | 修复与验证 |
| --- | --- | --- |
| 分页与异常 | 异常 HTTP 200 对象可能被视为终止空页。表名未显式分段编码，重试恢复的异常未留痕。 | 校验响应 kind、列表元素、引用、token 及返回对象标识；失败页标记不完整；正常空页继续读取 token，重复 token 停止。 |
| 递归与指纹 | 深层递归无硬编码截断。指纹未覆盖业务定义或 BigQuery 全部高级属性。 | 独立从 ODS 有序字段树对两份快照逐表复算两个指纹，结果一致。保留历史可比的指纹契约。 |
| 快照差异 | 反复报告相同不可读记录产生噪声。Linked Dataset 重绑可能被误解为原表直接变化。 | 重复不可验证状态不再单独输出；仅当两次均披露不同源时标记重绑。表列表差异仍按可见性解释。临时表变化与 IAM 影响不能靠元数据证明物理删除。 |
| 跨格式 | 原来比较列名与 Python 值，Arrow 物理类型缺少验证。 | 17 个数据产品逐项校验 Arrow 类型及全部值。CSV 区分空串、空值字面量和 NULL；Parquet 数组和规范化 JSON 按数据字典复原。 |
| Manifest | 历史快照只保存发布哈希，顶层更新后无法直接验证旧报告。分步命令可改写历史。 | 发布后入口保护，复核快照归档 publication 与哈希。清单记录源、运行依赖、代码指纹、覆盖、作业统计。旧发布树可由基线 Git 提交取回。 |
| 凭据 | 外部文档和响应存档可能包含授权材料。 | 授权会话不跟随跳转；加入凭据模式检测，仅返回相对路径。Google 公开网页客户端 API key 文本排除；项目 JSON 仍检查该模式。未发现匹配的私钥、OAuth 令牌或凭据 JSON。模式扫描有覆盖边界。 |
| SQL 预算 | 原流程指定 dry run、项目、区域与 maximum_bytes_billed，实际提交与写 usage 间有中断窗口。 | 提交前落盘待确认，未知提交停止后续作业。以模拟服务验证缺估算、超 100 MiB、提交未知时的行为。预算按一次执行，最多 10 次实际查询、单项 100 MiB、总额 1 GiB。旧快照 4 次真实 SQL 记录合计 40 MiB。 |

本次无订阅、购买、云端写入、链上明细下载或新增 SQL 作业。最终流水线记录 765 次只读 API 调用。迭代试跑与补充路径探测另有回执。实际账单未查询。

## 图谱与复现证据

- 基线和复核 Mermaid 图源均通过实际 Chromium 与 Mermaid 渲染，SVG 均完成解析。版本、分文件结果和 viewBox 见机器证据。基线图源语法通过，问题在关系和状态含义。
- 覆盖矩阵逐格核对 703 格。部分入口不可读且无阳性证据时显示 UNVERIFIABLE，保留有明确结构定义的不适用项。图中加入字母和符号区分状态，排除用 mempool 观测证明已上链交易。
- 热力图逐格核对 1369 格，有 126 格具备可比数据。从 DWS 选取至少四个同类表的链对，比较表名与字段类型分数均值。标签可追溯到具体数据集。
- 原始快照与指定提交逐字节一致。复核快照通过归档哈希，并从 ODS 离线复算得到 51 个逐字节相同的 DWD/DWS 文件。全球非公开项目、不可见源的数据重叠和链上业务验证仍超出可证实范围。

## 交付

- [逐项证据](review_evidence_v0.1.json) 含 27 个入口判定、补充探测、去重映射、字段和粒度清单、331 条推测边处置、图源渲染与图表绑定。
- [复核快照](../data/snapshots/2026-11-26-review/manifest.json) 含 ODS、DWD、DWS 和发布归档。DWS 新增资源身份与对象身份表。
