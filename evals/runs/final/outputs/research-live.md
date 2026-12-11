# PC 单机分支叙事：ink 与 Yarn Spinner 研究记录

查询日期：**2026-12-10（UTC，会话日期）**。项目已知目标是 PC 单机、分支叙事；具体 PC 操作系统、引擎与语言未定。建议先以 `DISTILL` 研究两者的方法，保留 ink 为叙事状态较密集项目的首个依赖评估候选、Yarn Spinner 为角色对白与场景命令较多项目的并列候选。当前没有批准 `ADOPT`，没有安装依赖，也没有凭星数排名。

## 实际证据账本

下表是本次实际读取的官方来源，不是历史星数或许可元数据快照。默认分支链接会变化，release 与 commit 链接用于追溯观察样本；当前许可页的精确 blob SHA 未由抓取工具取得，不把它冒充为已冻结审计。

| 项目 | 本次可验证事实 | 原始链接及定位 | 限制 |
|---|---|---|---|
| ink 仓库与架构 | 官方仓库为 `inkle/ink`，默认分支显示 master。官方 README 说明核心及编译器用 C#，故事编译成 JSON，宿主提供界面并呈现选择。 | [仓库](https://github.com/inkle/ink)；[README 原文](https://raw.githubusercontent.com/inkle/ink/master/README.md)，Integrating into your game / Ink, Inky… | README 的版本配合意图不能代替特定宿主的兼容试验。JavaScript 移植与 Unity 集成是另外的候选，不在本次核心许可核验范围。 |
| ink 实际许可 | 已打开 `LICENSE.txt` 全文，确为 MIT，版权行显示 2025 inkle Ltd.；可商用、修改及分发，须保留版权与许可通知，有免责声明。 | [实际 LICENSE.txt](https://github.com/inkle/ink/blob/master/LICENSE.txt) | 不仅依据 GitHub “MIT license”标签。此结论针对读到的核心软件许可，不自动覆盖第三方示例资产。 |
| ink 维护样本 | 本次 release 页将 1.2.1 标为 Latest；说明含 Mac 通用二进制、中文字符范围命名与文档调整。对应版本提交可追溯。官方组织页的仓库更新字段显示 2026-11-16。 | [1.2.1 发布记录](https://github.com/inkle/ink/releases/tag/v1.2.1)；[版本提交 35c63e52f1d36060930dc7ed3cfba38ea224b528](https://github.com/inkle/ink/commit/35c63e52f1d36060930dc7ed3cfba38ea224b528)；[官方组织页](https://github.com/inkle) | 发布页抽取只显示“05 May 11:24”，没有完整年份，因此不猜发布日期。组织页 Updated 不是“最后一次代码提交时间”。这些证明有维护痕迹，不保证响应速度。 |
| Yarn Spinner 仓库与边界 | 官方核心仓库为 `YarnSpinnerTool/YarnSpinner`，默认分支 main；README 区分核心编译器与游戏引擎集成包，运行中向宿主提供对白、选项和命令。 | [仓库及 README](https://github.com/YarnSpinnerTool/YarnSpinner)，Getting Started | “引擎无关核心”不等于拿来就有完整 PC 游戏或零宿主成本。Unity/Godot 集成包未纳入本次实际许可与版本认证。 |
| Yarn Spinner 实际许可 | 已读核心 `LICENSE.md` 全文，确为 MIT；版权归 Yarn Spinner Pty. Ltd.、Secret Lab Pty. Ltd. 和贡献者，保留版权与许可通知，有免责声明。 | [实际 LICENSE.md](https://github.com/YarnSpinnerTool/YarnSpinner/blob/main/LICENSE.md) | 商店收费发行渠道与核心开源许可不是同一问题。可选付费附加包、美术与字体不能由核心许可推定可用。 |
| Yarn Spinner 维护样本及版本差异 | release 页本次标记 v3.3.0 为 Latest；源码 CHANGELOG 已列出 3.3.2 / 2026-11-26，包括取消流程清理修复；3.3.0 / 2026-11-17 明示异步 API 破坏性变更。 | [v3.3.0 发布记录](https://github.com/YarnSpinnerTool/YarnSpinner/releases/tag/v3.3.0)；[对应提交 a90ebe4d921d803f7746ca2aeccce2453e2a66ba](https://github.com/YarnSpinnerTool/YarnSpinner/commit/a90ebe4d921d803f7746ca2aeccce2453e2a66ba)；[实际 CHANGELOG.md](https://github.com/YarnSpinnerTool/YarnSpinner/blob/main/CHANGELOG.md) | 日志版本不等于已有同号可下载 release；不能据此宣称“最新安装版就是 3.3.2”。应在依赖评估时确定要测试的具体修订。 |

证据说明：核心许可页、仓库、release、版本 commit 与 CHANGELOG 均在本次查询打开。`commits/master/`、`commits/main/`、GitHub API latest 端点和固定提交下的许可链接未成功返回内容，因此未据其声称拿到了 HEAD、API 实时状态或该 release 的许可快照。网页服务部分缓存标注“today”，部分“yesterday/last week”；查询日期与源内容日期在此分开。未核验安全漏洞、完整依赖树、全部 issue 修复情况或二进制供应链。

## 适配与真实集成代价

| 决策维度 | ink | Yarn Spinner |
|---|---|---|
| 本项目可借鉴方法（设计判断） | 用条件分支和持久叙事变量承载长程选择；把“玩家知道线索”与“玩家携带物证”分开。 | 把对白、选项与场景动作分开；对白发出的动作须由宿主确认、取消并持久化。 |
| 偏好的评估情境（推论） | 长篇交织、分支后汇合、作者愿意使用叙事脚本。 | 角色交谈频繁，演出、物品、场景命令与对白相互驱动。 |
| 必须补齐的宿主工作 | 对话 UI、游戏世界状态桥接、命令边界、资源翻译流程、存档版本策略。 | 对话 UI、命令处理、变量存储、异步取消及清理、翻译资源与存档桥接。 |
| 主要集成风险 | 编译器、运行时与故事/存档格式的版本一致性；选择某个移植后需另核兼容与许可。 | v3.3 API 变化可能使旧教程或集成代码不再适用；取消正在进行的命令时必须收束，不能遗留隐藏 UI 或半执行动作。 |
| 当前分类 | `DISTILL`；通过宿主验证后才可考虑 `ADOPT`。 | `DISTILL`；如需改核心才评估 `ADAPT` 及长期维护，不预先 fork。 |

上述匹配和成本为设计推论。两者都无法凭“支持变量”证明复杂谜题不软锁；技术栈未定时也不能给出可信的精确人日。核心 C# 路线与已批准宿主吻合时成本较低；需额外运行时或跨语言桥接时，移植、工具链与调试成本上升。当前无需为任一候选反向锁定引擎。

## 下一步的统一验证切片

先写同一个原创场景：“玩家可通过证人或照片得知门锁被换过，只有照片路线持有可出示物证”。状态唯一归属表规定：`knows_lock_change` 由叙事记录拥有；`has_photo` 由物品系统拥有；读取时只能查询，不暗中补发照片；开门动作由宿主执行并返回结果。

一次评估只引入一个候选。验收需走证人、照片、跳过、取消开门、读档及重读六条路径；每条都能离开场景。门开到一半退出时，要么完成原子结果，要么取消待执行动作，不能停留在等待已不存在回调的状态。中英文本用稳定键，切换语言不重置选择；存档重载不得重复扣道具。人类作者还要实写、修改、回放这个场景，记录哪里难以理解。

获得批准宿主版本与实际 PC 操作系统后，固定编译器、运行时、内容产物及许可版本，在隔离样本验证上述结果，再选择一个依赖。采用条件包括许可文件与第三方通知存档、构建与存档重放通过、作者可用、团队能维护；否则保持方法借鉴，独立实现小型状态契约。

已完成：两个候选的原始仓库、实际核心许可、可追溯维护样本及适配分析。待完成：具体宿主兼容、完整依赖/资产权利、运行测试和采用决定；本报告不把文档研究当成运行证明。