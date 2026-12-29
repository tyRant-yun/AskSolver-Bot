# Contributing to AskSolver Bot / 参与 AskSolver Bot

[English](#english) · [简体中文](#中文) · [AskSolver project](https://github.com/tyRant-yun/AskSolver)

## English

AskSolver Bot develops practice opponents and offline poker-AI experiments. You do not need to be an expert in poker solvers to contribute. We welcome reproducible observations, documentation, independent reviews, policy experiments and implementation changes. All work here is for local practice and off-table research, not assistance during live poker play.

### Find a place to contribute

- [Project roadmap](https://github.com/tyRant-yun/AskSolver/blob/main/ROADMAP.md) describes shared development directions. [Bot status](docs/STATUS.md) distinguishes current evidence from candidates; [development queue](docs/DEVELOPMENT.md) lists Bot-specific research questions.
- Use the main project's [Discussions](https://github.com/tyRant-yun/AskSolver/discussions) for ideas, research proposals and design questions. Open a [Bot issue](https://github.com/tyRant-yun/AskSolver-Bot/issues) for a concrete, reproducible defect or an agreed task. Cross-link issues that affect the [product](https://github.com/tyRant-yun/AskSolver) or [solver](https://github.com/tyRant-yun/AskSolver-Core).
- Follow the shared [code of conduct](https://github.com/tyRant-yun/AskSolver/blob/main/CODE_OF_CONDUCT.md). Do not disclose a security vulnerability in public; use the project's [security guidance](https://github.com/tyRant-yun/AskSolver/blob/main/SECURITY.md).

### Start at the right depth

| Path | What to do |
| --- | --- |
| No build | Review the documentation, verify links, reproduce a practice observation with the published product version, or review an existing research receipt. Report the version, public scenario, expected behavior and what actually happened. If nothing is wrong, a reproducibility note is more useful than an artificial PR. |
| Local implementation | Find the code using the [documentation map](docs/README.md). Start with the HU JSONL adapter or a targeted test; use the actual worker protocol for behavior changes. |
| Research | Explore HU action value, independently evaluated policy changes, six-max reference improvements, practice-opponent behavior or offline evaluation. Start from the [development queue](docs/DEVELOPMENT.md), and read the [existing research and known failures](reports/README.md) before proposing an experiment. |

### Run a small, real check

The Windows example below starts from the Bot checkout. Install Git and Python with the Windows `py` launcher before creating the environment.

```powershell
git clone https://github.com/tyRant-yun/AskSolver-Bot.git
cd AskSolver-Bot
py -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
.venv/Scripts/python.exe -m pytest -q --import-mode=importlib tests/test_riverline_adapter_depth.py
```

The [depth test](tests/test_riverline_adapter_depth.py) exercises a real subprocess, validates the published request contract and checks action legality; it does **not** certify playing strength. To build and inspect the local HU worker directly:

```powershell
.venv/Scripts/python.exe scripts/package-core.py
.venv/Scripts/python.exe adapters/riverline/worker.py build/core
```

The final command waits for JSONL input. Use the request fixtures in the depth test as examples; stop the worker with Ctrl+C. If a change affects the product rules oracle or TypeScript contracts, prepare a sibling AskSolver checkout with `npm ci` and `npm run rules:setup`. Set `ASKSOLVER_PRODUCT_ROOT` if it is not at the default sibling path `asksolver`, then run relevant tests from the Bot checkout. See the [English README](README.en.md) for full offline regression and the historical input locations. Six-max uses a separate package, as documented in its [integration and evaluation baseline](docs/task-packs/sixmax-baseline-v02-2026-11-28.md); do not replace the HU package with it.

### Research and review boundaries

- Keep the frozen HU five-file core, source [fingerprints](provenance/baseline.json) and released evidence intact. Independently version/fingerprint new policy candidates; update the product component pin only through a separate integration review. The current product's [component lock](https://github.com/tyRant-yun/AskSolver/blob/main/components.lock.json) is the authority for its selected source.
- A decision worker uses only its own hole cards and public events. Test legal integer raise-to amounts, public chip accounting, hidden-information isolation, deadlines/fallbacks and stale responses when relevant. Check affected host and rule/adapter paths against the same contract.
- Distinguish protocol legality, action value in a stated model and overall playing strength. For policy evaluation, freeze the candidate, control, rules and starting stacks; use independent or held-out inputs, seeds and positions; give units, sample size, uncertainty, latency and fallback outcomes. Record negative results and limitations, and link the exact version/commands. Do not claim general GTO or playing strength from a small local check. The [six-max baseline](docs/task-packs/sixmax-baseline-v02-2026-11-28.md) is an example of scoped evaluation, not a blanket certification.
- Preserve [license scope](LICENSE-SCOPE.md) and [third-party notices](THIRD_PARTY_NOTICES.md). Do not submit private hand histories, keys, local logs/build outputs, or data and strategy tables that you have no right to redistribute. Keep recoverable research evidence and cite its provenance.

### Open a pull request

Small documentation, translation and local fixes can go directly through a fork and PR. For substantial algorithms, new policy formats or shared contracts, discuss the proposal, existing decisions and trade-offs first. Keep the change focused. In the [PR template](.github/pull_request_template.md), state the problem, why the chosen approach is appropriate (including relevant prior attempts), how it works, what changed, the affected boundaries, evidence and any untested behavior.

AI-assisted contributions are welcome. The contributor is responsible for understanding and reviewing the implementation, respecting licensing, and verifying the claimed outcome. Documentation-only changes need affected-link and text checks; behavior changes need the smallest independent checks that expose the affected regression. Reuse evidence at the same revision and conditions. Run broader host, runtime, policy evaluation or performance checks only when their paths are affected, and clearly distinguish source checks from product integration or released-build tests. A maintainer reviews and merges; contributors do not need release credentials.

## 中文

AskSolver Bot 用于本地练习对手与离线扑克 AI 研究。不要求每位贡献者都是求解器专家；欢迎可复现的反馈、文档、独立审查、策略实验和代码贡献。本仓不用于实战中的实时辅助。

### 找到参与方向

- [项目路线图](https://github.com/tyRant-yun/AskSolver/blob/main/ROADMAP.md)说明共同开发方向。[Bot 当前状态](docs/STATUS.md)区分已有证据与研究候选；[开发队列](docs/DEVELOPMENT.md)保留 Bot 特有的研究问题。
- 想法、研究提议和设计讨论集中到主仓 [Discussions](https://github.com/tyRant-yun/AskSolver/discussions)。明确、可复现的缺陷或已商定的任务使用 [Bot Issues](https://github.com/tyRant-yun/AskSolver-Bot/issues)；涉及[产品](https://github.com/tyRant-yun/AskSolver)或[求解器](https://github.com/tyRant-yun/AskSolver-Core)时互相链接。
- 遵守共同[社区行为规范](https://github.com/tyRant-yun/AskSolver/blob/main/CODE_OF_CONDUCT.md)。安全漏洞不要在公开讨论或 Issue 里披露，遵循[项目安全指引](https://github.com/tyRant-yun/AskSolver/blob/main/SECURITY.md)。

### 按参与深度起步

| 路径 | 可以怎么做 |
| --- | --- |
| 无需构建 | 核对文档与链接，用已发布产品版本复现练习中的现象，或独立复核一份已有研究收据。记录版本、公开局面、期望与实际结果。没有发现问题时，复现记录比人为制造一个 PR 更有价值。 |
| 本地实现 | 用[文档导航](docs/README.md)定位代码，从 HU JSONL 适配器或定向测试开始。行为改动通过真实 worker 协议验证。 |
| 研究 | 探索 HU 行动价值、策略独立评估、六人参考改进、练习对手行为或离线评测。先读[开发队列](docs/DEVELOPMENT.md)和[已有研究与失败记录](reports/README.md)，再设计实验。 |

### 跑一个最小真实检查

以下为 Windows 示例。从 Bot 源码目录开始，先安装 Git 和带 `py` 启动器的 Python。

```powershell
git clone https://github.com/tyRant-yun/AskSolver-Bot.git
cd AskSolver-Bot
py -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements-dev.txt
.venv/Scripts/python.exe -m pytest -q --import-mode=importlib tests/test_riverline_adapter_depth.py
```

[深度测试](tests/test_riverline_adapter_depth.py)使用真实子进程，验证公开请求合同和行动合法性，但**不认证策略强度**。需要直接构建与查看本地 HU worker 时：

```powershell
.venv/Scripts/python.exe scripts/package-core.py
.venv/Scripts/python.exe adapters/riverline/worker.py build/core
```

最后一条会等待 JSONL 输入，可参考深度测试里的请求夹具，按 Ctrl+C 停止。改动涉及产品规则 oracle 或 TypeScript 合同时，在同级 AskSolver 源仓运行 `npm ci` 和 `npm run rules:setup`。产品仓不是默认同级路径 `asksolver` 时，显式设置 `ASKSOLVER_PRODUCT_ROOT`，再返回 Bot 仓运行相关测试。完整离线回归与历史输入路径见[中文 README](README.md)。六人实现另行打包，详见[集成与评估基线](docs/task-packs/sixmax-baseline-v02-2026-11-28.md)，不能替换 HU 包。

### 研究与评审边界

- 冻结 HU 五文件核心、[来源指纹](provenance/baseline.json)及既有发行证据保持原样。新策略候选独立版本化、计算新指纹；产品组件锁变更需要单独集成评审。以产品的[组件锁](https://github.com/tyRant-yun/AskSolver/blob/main/components.lock.json)为当前选用来源的依据。
- 决策进程只读取己方私牌与公开事件。按影响验证整数 raise-to、公开筹码账本、隐藏信息隔离、超时/回退与迟到回复；涉及宿主、规则或适配器时，对照同一真实合同核验。
- 合法性、声明模型内的行动价值、完整对战强度是不同结论。策略评估事先冻结候选/对照/规则/起始筹码，使用独立或留出输入、种子和座位，报告单位、样本量、不确定性、耗时与回退情况。保留负结果与限制，链接精确版本和命令。不把少量局部检查泛化为 GTO 或整体强度认证。[六人基础基线](docs/task-packs/sixmax-baseline-v02-2026-11-28.md)是有范围的评估参考，而非整体认证。
- 尊重[许可范围](LICENSE-SCOPE.md)和[第三方记录](THIRD_PARTY_NOTICES.md)。不提交私人牌谱、密钥、本机日志/构建输出，或无权分发的数据和策略表；保留可恢复的研究证据并引用来源。

### 提交 PR

小型文档、翻译和局部修复可直接 Fork 后提 PR。重大算法、新策略格式或共享合同先讨论方案、已有决策与取舍。保持改动集中。按 [PR 模板](.github/pull_request_template.md)说明问题、为何采用该方案（包括相关旧尝试）、实现原理、改动、影响边界、证据与未验证项。

欢迎 AI 辅助贡献；提交者需要理解、审阅实现，尊重许可并验证宣称结果。纯文档只需受影响的链接和文本检查；行为改动选择能暴露对应回归的最小独立验证，同一版本与条件复用已有证据。仅在涉及相关路径时追加宿主、运行时、策略评估或性能检查，区分源仓验证与产品集成/正式发行验收。维护者负责评审合并，贡献者不需要发布凭据。
