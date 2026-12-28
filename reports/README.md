# 历史研究收据

本目录来自 v2.2.2 源码发行，包含旧版本 JSON 结果与分析脚本。当前保留决策、反例与核心收据；已退役原件及逐文件指纹见[归档清单](retired-artifacts.json)，按其中不可变提交复核。文件名里的“最新”“完成”只指对应实验日期与模型，不代表当前策略强度或平台状态。

当前状态在[STATUS](../docs/STATUS.md)，开发队列在[DEVELOPMENT](../docs/DEVELOPMENT.md)。旧Markdown中的候选路径、环境和相对链接可能依赖原工作区，不能直接照搬为本仓库操作步骤；原始来源与Git历史可追溯。

`tmp-baseline-out.json` 与 [v1.9.2 独立容器性能收据](https://github.com/tyRant-yun/AskSolver-Bot/blob/d6bfc36df34c27d9c7fbc32db3763ded36f58d7b/reports/independent-container-performance-v1.9.2.json)字节相同，SHA-256 均为 `7c83306f45e5a2d815d96355d23ddfc99583b9f0630bd9446679927d14f1aafd`。按现有文件名读取同一证据。重建完整的历史导入时，使用 [冻结清单所在提交](https://github.com/tyRant-yun/riverline-bot/tree/ddb47009359b1c73853e14a0743ce2c062e789de)还原临时文件原路径。

- `tmp-baseline-err.txt` 是空的标准错误重定向。
- `v2-preflop-1326-audit-v2.2.0.stdout.json` 与[正式 JSON 收据](https://github.com/tyRant-yun/AskSolver-Bot/blob/d6bfc36df34c27d9c7fbc32db3763ded36f58d7b/reports/v2-preflop-1326-audit-v2.2.0.json)逐字段一致。需要原 stdout 字节时，从上述固定提交恢复。

| 想复核的问题 | 原始材料与入口 |
| --- | --- |
| 受限镜像是否达到期限、内存与运行边界？ | `container-performance-*`、`matrix-*`、镜像层清单和 [v1.9.2 规则记录](RULES-LEDGER-V192.md)。历史容器探针使用指定镜像与 SDK；从旧包及输入指纹对账。 |
| 早期河牌和单窗口翻前方案为什么没有采纳？ | [v1.9.1 研究收据](RESEARCH-RESULTS.md)给出合法前缀、牌序和画像，对照 `river-paired-holdout.json`、`river-conditional.json` 与 `preflop-price-edges.json`。图片对应的原 SDK 消息缺失。 |
| 冻结 V2 在真实协议金额下是否回退或改变路由？ | [v2.2.0 审计](upgrades/HU-V2-PREFLOP-V220-DEVELOPMENT-RESULTS.md)、[v2.2.1 连续性](upgrades/HU-V2-PREFLOP-V221-DEVELOPMENT-RESULTS.md)、[v2.2.2 自然覆盖](upgrades/HU-V2-PREFLOP-V222-DEVELOPMENT-RESULTS.md)与历史 `tools/v2_*`，按输入、版本和已知范围解读。当前产品适配 check 由 `tests/test_riverline_adapter_depth.py` 运行。 |
| 旧发行可否从源包独立重建？ | 旧版本的 `*/archive-verification.json`、`source-fingerprint-*` 与 [来源清单](../provenance/baseline.json)。镜像层验证需要对应容器 tar；只留收据时可核对身份，完整容器复跑仍需原包。 |

## 旧翻前价格端点诊断的中间收据归档（2026-12-27）

以下两份是历史阶段输出，不是现行策略输入、产品依赖或最新验收。最终逐行收据 [preflop-price-edges.json](preflop-price-edges.json) 与生成器 [lab/one_window_price_edges.py](../lab/one_window_price_edges.py) 保留；同一研究的 [RESEARCH-RESULTS](RESEARCH-RESULTS.md) 保留。两份中间输出从当前树移除，不重写历史，冻结发行的 [原始来源清单](../provenance/baseline.json) 继续原样列出其指纹。

| 历史路径 | 原始 SHA-256 | 归档理由 |
| --- | --- | --- |
| `reports/preflop-price-edges-initial.json` | `f633e97e9666a773a65373b17e61dfee8de046b261cebc849bc946d482c61ff6` | 初始四个开发种子 191321–191324；后续八种子已覆盖。完整初始数据仍可从历史恢复，不能将两批聚合统计视为相同。 |
| `reports/preflop-price-edges-eight-pre-ci.json` | `9f6f72829af2333782dfc5dc3164547ac26356e75d134625c6a45498b579490c` | 八个开发种子 191321–191328；与最终 JSON 的逐字段对照仅差两个价格端点新增的 `normal_95_interval_by_profile_bb`。 |

实验为 100BB 无 ante、BB 面对 raise-to 2.20/2.30BB、2.25BB 锚点投影、tight/call/aggressive 三类脚本画像。端点结果只是压力诊断；最终报告的 aggressive 两端区间均跨越零，且锚点留出存在下行，因此不能证明稳健增益，研究范围扩展仍关闭，不作平台整体强度或生产接纳结论。若重跑当前完整八种子方案，在已按历史依赖配置的仓库根目录执行 `python -m lab.one_window_price_edges <output.json>`；原始中间收据的精确恢复不依赖重跑。最终报告 SHA-256 为 `3258170bab8707b7d9b757621010fc3ab02fc576c67546d861f3701e5f18bfb7`。

两份原件的恢复点为 [276cfe900bcccae53cf6783b6bfcd456a9517a4f](https://github.com/tyRant-yun/AskSolver-Bot/tree/276cfe900bcccae53cf6783b6bfcd456a9517a4f/reports)。从任意包含该提交的仓库运行以下命令可导出原始字节，而不改变当前分支：

```sh
git archive --format=zip --output=preflop-price-edges-history.zip 276cfe900bcccae53cf6783b6bfcd456a9517a4f reports/preflop-price-edges-initial.json reports/preflop-price-edges-eight-pre-ci.json
```

归档前已从该固定提交直接读取原件，并逐字节比较当前文件及 SHA-256。首次冻结来源的依赖、模型限制和其他历史报告均不因本次清理改变。

## 恢复本批退役原件

当前产品的策略和包清单不依赖这些历史输出。旧归档、旧实验或整棵历史源码需要原始目录时，在另一目录检出清单中的完整提交；不要将当前树当成旧源码包。只读取一个原件可用 `git show d6bfc36df34c27d9c7fbc32db3763ded36f58d7b:<path>`；导出二进制建议使用 `git archive --format=zip --output=history.zip d6bfc36df34c27d9c7fbc32db3763ded36f58d7b -- <path>`，解包后按清单 SHA-256 核验。历史 Docker 镜像或未提交输入不能从指纹逆推出。
