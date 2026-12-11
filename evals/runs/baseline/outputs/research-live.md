# PC单机分支叙事：两个开源候选

查询日期：**2026-12-10（UTC）**。本次通过GitHub读取仓库元数据、README、实际许可证文件与默认分支最新提交。两项目都值得研究，当前决策为`DISTILL＋条件评估`，尚未批准依赖或选择引擎。不以stars排名，也没有把近期提交解释为长期维护保证。

## 证据账本

| 项目 | 仓库与实际许可证据 | 维护证据与边界 |
|---|---|---|
| [inkle/ink](https://github.com/inkle/ink) | [仓库元数据](https://api.github.com/repos/inkle/ink)显示默认分支master、未归档。实际读取[固定提交的LICENSE.txt](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/LICENSE.txt)，MIT，版权主体inkle Ltd.；许可blob为`25f347be37007f41e1003e4a0862b8ab83615c30`。 | 默认分支[最新提交](https://github.com/inkle/ink/commit/4011b8c0a01828c61dd2331613c1038a3a5f294b)为2026-11-16，修复共享空列表来源在赋值时遭破坏的问题。这是具体运行时维护活动；未执行其测试，也未统计问题响应时间。 |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner) | [仓库元数据](https://api.github.com/repos/YarnSpinnerTool/YarnSpinner)显示默认分支main、未归档。实际读取[固定提交的LICENSE.md](https://github.com/YarnSpinnerTool/YarnSpinner/blob/96a0e53835d6224cedeacb29f893fc9f8c293138/LICENSE.md)，MIT，版权主体Yarn Spinner Pty. Ltd.、Secret Lab Pty. Ltd.及贡献者；blob为`5efedba7fbf0332cde1ff9a917fac427f2bed213`。 | 默认分支[最新提交](https://github.com/YarnSpinnerTool/YarnSpinner/commit/96a0e53835d6224cedeacb29f893fc9f8c293138)为2026-11-29，处理程序集曾有actions而后不再有时的空ysls.json输出。这证明近期工具链维护，不能据此推断所需功能无缺陷。 |

两个实际许可证均允许商业使用、修改与分发，条件包括在副本或实质部分中保留版权及许可声明，并带有免责条款。该结论仅覆盖读到的许可文本；引擎适配器、第三方依赖、编辑器、示例资源须独立核验，不能以核心MIT替整套工具背书。

## 适配与采用成本

**ink：**[README](https://github.com/inkle/ink/blob/master/README.md)说明它是叙事脚本及编译器，C#核心运行时读取编译后的JSON，游戏负责呈现文字和选择。值得借鉴分支汇合、故事变量与内容编译流程。适合文本比例高、复杂条件较多的PC故事；采用依赖仍须处理UI、游戏效果调用、本地化和版本化存档。README区分ink、Inky、Unity集成及社区JavaScript移植，并提示版本分别管理；本次未核实这些附属项目，不能一并选用。核心并非完整游戏引擎。

**Yarn Spinner：**[README](https://github.com/YarnSpinnerTool/YarnSpinner/blob/main/README.md)区分向游戏发出的台词、选项和命令；核心仓库是编译器及引擎无关组件，实际游戏需相应集成。适合NPC会话与场景动作交替的项目。可借鉴“内容发命令、场景确认完成”的合同；采用时要承担命令绑定、异步取消、重入、变量持久化和台词ID管理。README列出Unity官方集成入口，不构成本项目应选择Unity的理由；所选包的当前许可与版本兼容仍需另查。

## 下一步决策合同

先以同一份原创短场景比较：两处分支、一次汇合、一个外部状态修改、一条中文变量台词与一次存读档。标准是无重复效果、重读一致、作者能定位条件、内容改版后存档策略明确。若故事结构优先且团队愿意维护UI桥接，优先验证ink；若对话频繁驱动场景，优先验证Yarn Spinner。两者都不必为研究而安装。

已完成一手文件核验与设计适配分析；发布版本选择、安全及传递依赖审查、实机集成、工时与作者可用性尚未验证。技术状态保持`undecided`，只有原型通过并冻结兼容版本后才进入`ADOPT`评审。
