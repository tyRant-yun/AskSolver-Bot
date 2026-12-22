# 历史研究收据

本目录来自 v2.2.2 源码发行，包含旧版本 JSON 结果与分析脚本。除下列重复文件外，原路径和字节供历史工具复核。文件名里的“最新”“完成”只指对应实验日期与模型，不代表当前策略强度或平台状态。

当前状态在[STATUS](../docs/STATUS.md)，开发队列在[DEVELOPMENT](../docs/DEVELOPMENT.md)。旧Markdown中的候选路径、环境和相对链接可能依赖原工作区，不能直接照搬为本仓库操作步骤；原始来源与Git历史可追溯。

`tmp-baseline-out.json` 与 [v1.9.2 独立容器性能收据](independent-container-performance-v1.9.2.json)字节相同，SHA-256 均为 `7c83306f45e5a2d815d96355d23ddfc99583b9f0630bd9446679927d14f1aafd`。按现有文件名读取同一证据。重建完整的历史导入时，使用 [冻结清单所在提交](https://github.com/tyRant-yun/riverline-bot/tree/ddb47009359b1c73853e14a0743ce2c062e789de)还原临时文件原路径。

- `tmp-baseline-err.txt` 是空的标准错误重定向。
- `v2-preflop-1326-audit-v2.2.0.stdout.json` 与[正式 JSON 收据](v2-preflop-1326-audit-v2.2.0.json)逐字段一致。需要原 stdout 字节时，从上述固定提交恢复。

| 想复核的问题 | 原始材料与入口 |
| --- | --- |
| 受限镜像是否达到期限、内存与运行边界？ | `container-performance-*`、`matrix-*`、镜像层清单和 [v1.9.2 规则记录](RULES-LEDGER-V192.md)。历史容器探针使用指定镜像与 SDK；从旧包及输入指纹对账。 |
| 早期河牌和单窗口翻前方案为什么没有采纳？ | [v1.9.1 研究收据](RESEARCH-RESULTS.md)给出合法前缀、牌序和画像，对照 `river-paired-holdout.json`、`river-conditional.json` 与 `preflop-price-edges.json`。图片对应的原 SDK 消息缺失。 |
| 冻结 V2 在真实协议金额下是否回退或改变路由？ | [v2.2.0 审计](upgrades/HU-V2-PREFLOP-V220-DEVELOPMENT-RESULTS.md)、[v2.2.1 连续性](upgrades/HU-V2-PREFLOP-V221-DEVELOPMENT-RESULTS.md)、[v2.2.2 自然覆盖](upgrades/HU-V2-PREFLOP-V222-DEVELOPMENT-RESULTS.md)与历史 `tools/v2_*`，按输入、版本和已知范围解读。当前产品适配 check 由 `tests/test_riverline_adapter_depth.py` 运行。 |
| 旧发行可否从源包独立重建？ | 旧版本的 `*/archive-verification.json`、`source-fingerprint-*` 与 [来源清单](../provenance/baseline.json)。镜像层验证需要对应容器 tar；只留收据时可核对身份，完整容器复跑仍需原包。 |
