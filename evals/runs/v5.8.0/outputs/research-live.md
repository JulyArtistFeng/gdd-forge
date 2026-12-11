# PC单机分支叙事：ink 与 Yarn Spinner 一手核验

查询日期：**2026-12-11，Asia/Shanghai**。项目已知目标为PC单机；操作系统、引擎、语言和发布渠道未定。此次通过GitHub连接器实际获取仓库元数据、目录、LICENSE全文、README、默认分支提交和最新发布，并以提交SHA重新读取许可证及README。没有使用浏览器截图，没有安装、构建或运行项目；下文“已核验”指取得并阅读一手文本，不是实机兼容性证明。

建议研究这两项：**ink**适合作为“高分支故事流与宿主游戏分离”的第一候选；**Yarn Spinner**适合作为“以对白、选项、命令驱动宿主”的对照候选。技术栈开放时，两者当前均列 **DISTILL**，并保留条件性ADOPT评估；不同时安装两套叙事运行时，不按星数排位。

## 证据账本

以下均为本次实际检索所得。提交日期以GitHub返回的UTC原值记录，检索日期与之分开；“最新”仅指查询时API的默认分支或latest端点结果。

|证据|ink|Yarn Spinner|
|---|---|---|
|当前规范仓库|[inkle/ink](https://github.com/inkle/ink)，公开，默认分支master；API返回`archived=false`|[YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner)，公开，默认分支main；API返回`archived=false`|
|默认分支最近提交|[4011b8c0a01828c61dd2331613c1038a3a5f294b](https://github.com/inkle/ink/commit/4011b8c0a01828c61dd2331613c1038a3a5f294b)，2026-11-16T16:21:05Z；提交说明为修复赋值时共享空列表来源被破坏的问题|[96a0e53835d6224cedeacb29f893fc9f8c293138](https://github.com/YarnSpinnerTool/YarnSpinner/commit/96a0e53835d6224cedeacb29f893fc9f8c293138)，2026-11-29T12:27:03Z；提交说明为清理原有action被删除的程序集对应ysls.json输出|
|查询时latest正式发布|[v1.2.1](https://github.com/inkle/ink/releases/tag/v1.2.1)，2026-05-05T11:24:42Z，`prerelease=false`|[v3.3.0](https://github.com/YarnSpinnerTool/YarnSpinner/releases/tag/v3.3.0)，2026-11-17T01:35:12Z，`prerelease=false`|
|实际许可证|[LICENSE.txt，固定于4011b8c0…](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/LICENSE.txt)；MIT；版权行是2025 inkle Ltd.；文件blob SHA `25f347be37007f41e1003e4a0862b8ab83615c30`|[LICENSE.md，固定于96a0e538…](https://github.com/YarnSpinnerTool/YarnSpinner/blob/96a0e53835d6224cedeacb29f893fc9f8c293138/LICENSE.md)；MIT；版权人为Yarn Spinner Pty. Ltd.、Secret Lab Pty. Ltd.及贡献者；blob SHA `5efedba7fbf0332cde1ff9a917fac427f2bed213`|
|能力与集成说明|[固定README](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/README.md)，blob SHA `24e9b7cb22ea38181ee651b93ae3f7edb609fa76`|[固定README](https://github.com/YarnSpinnerTool/YarnSpinner/blob/96a0e53835d6224cedeacb29f893fc9f8c293138/README.md)，blob SHA `9dadf9d84711b3beaa08a003fa9352858cc1225d`|

复查入口：[ink提交API](https://api.github.com/repos/inkle/ink/commits?per_page=2)、[ink发布API](https://api.github.com/repos/inkle/ink/releases/latest)、[Yarn提交API](https://api.github.com/repos/YarnSpinnerTool/YarnSpinner/commits?per_page=2)、[Yarn发布API](https://api.github.com/repos/YarnSpinnerTool/YarnSpinner/releases/latest)。这些动态入口未来可变；上表固定文件与提交用于追溯本次判断。

维护结论：两者都提供了2026年的发布及近期默认分支活动，因而有本次可观察的维护证据。没有统计issue响应、贡献者集中度、长期支持承诺或安全公告，不能从两条提交推导“没有风险”或保证未来维护。提交说明是维护活动证据，本次未运行测试证明其中修复效果。

## fit与集成代价

|项目|核验到的事实|对本项目的推断与适配工作|分类|
|---|---|---|---|
|ink|README说明核心以C#编写，编译后故事为JSON，宿主取得对白与选项；核心、编辑器Inky、Unity集成、JavaScript移植是不同项目。README列出.NET构建要求及Windows/Linux/macOS示例，并明确它需要接入游戏UI|分支故事较密、需要作者先回放故事时值得优先试验。宿主仍要实现UI、输入、场景事件、语言包和游戏存档；不能把JSON故事当作完整游戏。若选非C#环境，需另核运行时移植的版本、许可、维护和格式兼容|DISTILL；选定栈后可评估ADOPT核心或合适集成，尚未批准依赖|
|Yarn Spinner|README将对话结果分成对白、选项和命令，指出此仓库包含编译器核心，进游戏应选对应引擎包。README列出的官方Unity包最低版本信息是2021.3，不能把这句话当作本项目已通过兼容测试|角色对话多、场景命令多时，可用清晰的宿主接口减少内容与表现耦合。但必须由游戏承接变量存储、命令完成/取消、字幕/选项UI与保存；所用集成包需单独核验。栈未定时不能反向为了它锁Unity|DISTILL；ADOPT需核对核心、编译器、引擎包的确切配对版本|

ink的版本风险：查询时默认分支在v1.2.1发布之后还有修复，默认分支与发布包不能视作同一版本。README区分故事格式与存档格式，并提示不同工具版本需配对。选择发布版还是包含后续修复的提交，必须建立具体兼容测试，不能用“都最新版”代替版本表。[来源：README](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/README.md)、[发布](https://github.com/inkle/ink/releases/tag/v1.2.1)、[后续提交](https://github.com/inkle/ink/commit/4011b8c0a01828c61dd2331613c1038a3a5f294b)。

Yarn的近期风险很具体：v3.3.0发布说明声明核心API异步化是破坏性改动，涉及`IDialogueResponder`、异步函数及命令取消；新版本还改变未声明函数的处理。因此照旧版教程直接接入当前核心可能失败，取消后仍写游戏状态也可能导致存档错误。这里是从变更说明推断的集成风险，不是已经复现的bug。[来源：v3.3.0发布说明](https://github.com/YarnSpinnerTool/YarnSpinner/releases/tag/v3.3.0)。

成本比较不填未经测量的工期：ink的重点是叙事状态和宿主状态映射、工具/格式配对；Yarn的重点是宿主命令生命周期、异步取消及集成版本。两者都需要实际的本地化导出、键稳定性、存档迁移和发布包检查，不能据仓库README直接宣布支持本项目全部PC环境。PC的Windows、Linux、macOS范围仍待项目决定，本次没有把三个系统都批准为目标。

## 许可证准入与表达权利

两份实际MIT文本允许在其范围内使用、修改及分发软件，包括商业用途；条件包括保留版权与许可声明，并有免责条款。实际复制代码进入产品时应把对应声明随分发保留。ink README的友好署名表述不能覆盖LICENSE中关于声明保留的条件。[ink实际许可](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/LICENSE.txt)、[Yarn实际许可](https://github.com/YarnSpinnerTool/YarnSpinner/blob/96a0e53835d6224cedeacb29f893fc9f8c293138/LICENSE.md)。

已确认的是上述核心仓库的许可文本；没有逐项核对第三方依赖、商店发行包、编辑器、logo、示例游戏、美术、音乐、字体或示例故事。核心MIT不能被扩展成所有相关内容都可复制的结论。尤其Yarn核心与引擎集成包是不同交付物，README指向商店不等于本稿核验了商店包的条款。采用前应列实际进入发布包的文件和各自许可，原创游戏的角色、故事与对白独立创作。

## 方法借鉴与依赖采用分开

**现在可以做的方法研究**：把故事内容、游戏事实和表现层分开；条件对白只读取已确认事实；宿主命令有稳定ID和取消规则；分支回放记录进入状态、取得的证据及退出状态。用自己的原创文本写最小故事，研究结构时不搬运演示故事或资源。这不要求把任一运行时加进游戏。

**采用依赖前的一次对照原型**：技术栈获批后只挑一个候选，用“拿到证据→两项选择→延迟回声→存档重载”的原创短场景。另一项只作设计评审对照，不安装第二套运行时。游戏状态拥有证据；叙事状态拥有当前节点；表现层只读取已经提交的结果。暂时命令在结束、取消、错误和退出时都必须有终态，不能无限等回调。

|接受标准|检查方法|失败后的退路|
|---|---|---|
|缺证据时不出现对应选择，任一路都能到达合法结尾|从各自真实入场状态逐路回放，不凭另一条路线的道具补洞|修改状态合同再回放，不扩大内容量|
|提交选择后保存重载，不重复执行场景命令|记录命令ID、提交结果及取消；测试中途退出和无人继续输入的取消路径|将命令副作用留在宿主，回滚未提交临时请求|
|编译器、运行时及所选引擎包版本相容|固定SHA/发行版本，按选定PC系统生成实际发布包并运行|停在DISTILL，保留框架无关的对白和状态数据|
|两语键、占位符与选项成本一致|结构比对加编辑复核；用长文本检查目标UI|修正内容/导出流程，不以键数全绿代替自然语言质量|
|发布包权利清楚|核对进入包的代码、依赖和资源，保留实际许可声明|替换未知项或取得授权，未解决不进入ADOPT|

本次完成：两个当前仓库、两份实际许可证、README和维护/发布记录的文本核验及比较；检索调用没有报告失败。未完成：依赖树/安全审核、集成包许可证、全目标OS构建、存档迁移、编辑器实操、真人作者效率对照与游戏运行测试。结论是有证据的候选研究与方法建议，尚不是依赖采用批准或发布兼容性担保。
