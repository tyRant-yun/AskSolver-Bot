# Bot文档

- [当前状态与目录](STATUS.md)
- [当前开发队列](DEVELOPMENT.md)
- [历史基线、独立验收与旧入口](archive/README.md)
- [研究收据说明](../reports/README.md)
- [来源](../provenance/baseline.json) · [第三方记录](../THIRD_PARTY_NOTICES.md)

| 目录 | 用途与验证入口 |
| --- | --- |
| [adapters/](../adapters/) · [submission/](../submission/) | 产品 JSONL 和历史平台入口。固定核心从 submission 按指纹[打包](../scripts/package-core.py)，由[实际进程测试](../tests/test_riverline_adapter_depth.py)发送请求。 |
| [sixmax_bot/](../sixmax_bot/) · [contracts/](../contracts/) | 独立六人策略、数据与公开协议边界。[打包与集成](task-packs/sixmax-bot-2026-11-28.md)记录条件。 |
| `hu_cfr_*` · [policy_core/](../policy_core/) | 带版本的 HU 参考来源、策略读取、合法动作与候选组件。沿[状态与目录](STATUS.md)定位每个适配版本。 |
| [lab/](../lab/) · [tests/](../tests/) · [tools/](../tools/) | 离线评估、回归、测量和辅助工具。公开数值读取从[参考蓝图](../lab/hu_reference/)和 [HU Pio 实验](../lab/hu_pio_v1/)开始。 |
| [references/](../references/) · [reports/](../reports/) · [provenance/](../provenance/) | 历史对照源码、证据与冻结来源。使用[历史索引](archive/README.md)和[第三方记录](../THIRD_PARTY_NOTICES.md)确定适用版本和许可。 |

新状态集中维护在STATUS，完成批次后增加日期收据；README不累积多轮“最新更新”。
