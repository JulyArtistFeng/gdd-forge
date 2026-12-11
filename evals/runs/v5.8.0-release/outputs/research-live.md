# PC 单机分支叙事：两个开源候选的实查

查询日期：**2026-12-11，Asia/Shanghai**。PC 单机为已给定目标；引擎、语言与框架仍未定。本次只读取官方仓库、实际许可证文件页和 release 页面，没有安装或运行依赖。推荐先研究 **ink** 与 **Yarn Spinner**，按写作组织与集成边界比较，不按 stars 排名。

## 1. ink：故事流与状态驱动分支

已核验仓库为 [inkle/ink](https://github.com/inkle/ink)，官方将其定位为交互叙事脚本语言；当前仓库页可访问。适合本项目研究故事变量、条件与分支的可重放组织。方法借鉴不需要先决定引擎。genui{"citation":{"ref":"turn840904519view0"}}

实际阅读了 [master/LICENSE.txt](https://github.com/inkle/ink/blob/master/LICENSE.txt) 的正文，而非只看仓库徽章：标题 MIT，版权行为 2025 inkle Ltd.；允许使用、修改与分发等，要求在复制或实质部分中保留版权及许可通知，并含无担保条款。这是该路径当前可见的代码许可证据；不能自动延伸到另行引入的图像、音乐、故事或第三方组件。genui{"citation":{"ref":"turn720798787view3"}}

维护证据：本次 [releases](https://github.com/inkle/ink/releases) 页面把 **v1.2.1** 标为 Latest；[该 tag 的 release](https://github.com/inkle/ink/releases/tag/v1.2.1) 指向短修订 `35c63e5`，列有编译器 Mac 通用二进制、中文字符范围命名及文档修订。页面还显示 release 后 master 有一次提交。这证明存在具体发布及后续提交迹象，**不证明维护响应速度、无缺陷或适合本项目**。页面可读文本只给出“05 May 11:24”，没有年份，故不擅自写成年月日或宣称最近几个月活跃。genui{"citation":{"ref":"turn785305541view2"}}

本项目适配推断：若核心体验重在长分支、条件与可复盘故事状态，ink 值得优先试验。集成代价主要在叙事状态与游戏状态桥接、存档版本、UI演出及本地化文本关联；具体运行时和批准技术栈的版本兼容尚未测量。

本次分类：**DISTILL**。可立即重写借鉴“故事推进与游戏动作分离、变量驱动回声”的设计；**依赖候选，尚非 ADOPT**。采用前需在选定 revision 重读许可并检查依赖清单，用实际 PC 构建验证。

## 2. Yarn Spinner：对话、选项与游戏演出的边界

已核验 [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) 官方仓库。README明确这是核心编译器与引擎无关组件，游戏通常需要相应引擎包；运行时把台词、选项、命令交给游戏呈现和执行。这一边界适合以角色对话场景为主的分支游戏，不应误把核心仓库当成完整 UI 或已批准的引擎插件。genui{"citation":{"ref":"turn720798787view5"}}

实际阅读 [main/LICENSE.md](https://github.com/YarnSpinnerTool/YarnSpinner/blob/main/LICENSE.md) 正文：MIT；版权主体列出 Yarn Spinner Pty. Ltd.、Secret Lab Pty. Ltd. 与贡献者；同样要求保留版权/许可通知并含无担保条款。独立的引擎包、商店分发、样例资产和第三方依赖仍须各自核对，不能用核心许可证替它们作结论。genui{"citation":{"ref":"turn720798787view6"}}

维护证据：本次 [releases](https://github.com/YarnSpinnerTool/YarnSpinner/releases) 页面将 **v3.3.0** 标为 Latest；[具体 release](https://github.com/YarnSpinnerTool/YarnSpinner/releases/tag/v3.3.0) 的短修订为 `a90ebe4`，页面显示其后 main 有 40 次提交。说明记录了异步 Dialogue/VirtualMachine 与回调接口变化，并明确这是直接使用库者的破坏性更改；因此迁移成本是实在的选型项。可读日期为“17 Nov 01:35”，没有年份，不据此断言完整发布日期或当前支持周期。genui{"citation":{"ref":"turn785305541view3"}}

本项目适配推断：以多人对话、局部场景选项和游戏命令为主时，Yarn Spinner 值得试验。已有合适引擎包可能降低接入成本；直接接核心需负责异步演出结束、取消、变量存储、存档与语言文本。官方支持范围必须待引擎选定后核验，不因 PC 目标自动通过。

本次分类：**DISTILL**；核心或引擎包均只是依赖候选，尚非 ADOPT。若将来确需改动集成层且许可和兼容试验通过，再讨论 ADAPT，不预设一定要 fork。

## 决策与最小兼容试验

| 项目关切 | ink 候选 | Yarn Spinner 候选 |
|---|---|---|
| 优先研究的内容模型 | 故事流、条件变量、跨段回声 | 对话节点、选项、命令与演出边界 |
| 容易低估的接入成本 | 故事存档与宿主谜题状态同步；文本键设计 | 引擎包与核心版本配对；异步完成和取消 |
| 当前结论 | 方法可借鉴，依赖待试验 | 方法可借鉴，依赖待试验 |

选择技术栈后，仅用一个候选做一个双分支场景：A交出证据失去物品，B保留证据损失合作；两路汇入共同节点但使用各自实际持有物。必须验证选择前后保存/读取、重读不重复提交物品、未完成命令退出时取消、双语稳定键和 PC 打包运行。失败判据：载入后两支利益同时存在、取消后仍提交动作、任一路无法继续或无法复现既有 flag。试验通过再决定 ADOPT，不同时装两套来“保险”。这是待执行验证方案，不是已有运行证据。

## 核验边界和准确性

- 已完成：两个官方仓库页面确认；两个实际 LICENSE 正文阅读；两个 release/tag 的具体变更、短 revision 与发布后提交计数记录。stars 没有参与排序。
- 有限失败：尝试访问两仓库的 raw.githubusercontent.com 许可证端点，工具返回不可访问；改从 GitHub 文件页读到了完整正文，故许可阅读不受此阻断。尝试 `/inkle/ink/commits/master/` 与 `/YarnSpinnerTool/YarnSpinner/commits/main/` 均返回不可访问，未逐条核验最新 commit 作者、完整 hash 或时间；release 页面计数不能替代这些信息。
- 未验证：完整发布日期年份、最新提交时间、漏洞/issue响应、第三方依赖许可证、具体引擎包、平台兼容、编译与性能。许可证链接为可变分支路径，不是对某个已下载依赖版本的永久授权快照；正式采用时应固定 commit 并保存原文。

本次完成研究交付，尚未完成依赖采用。维护证据的局限已列明，没有把页面可访问或一个发布记录写成“持续积极维护”的保证。
