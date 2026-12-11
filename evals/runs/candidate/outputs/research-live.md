# PC单机分支叙事：两个候选的当前证据

查询日期：**2026-12-10（UTC）**。本次直接读取 GitHub 官方仓库API、实际许可证文件、README、最新提交与发行说明；技术栈保持未定，未安装依赖。按状态表达能力、内容工作流及接入成本选择 ink 与 Yarn Spinner，不按星数排序。

| 项目 | 实际许可及固定版本 | 维护证据 |
|---|---|---|
| [inkle/ink](https://github.com/inkle/ink)，默认分支 master，查询时未归档 | 已读 [LICENSE.txt @4011b8c](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/LICENSE.txt)：MIT，版权为 inkle Ltd.。许可文件 blob 为 `25f347be37007f41e1003e4a0862b8ab83615c30`。 | 最新查得[提交4011b8c](https://github.com/inkle/ink/commit/4011b8c0a01828c61dd2331613c1038a3a5f294b)，2026-11-16，修复列表赋值导致共享空列表来源损坏；[v1.2.1](https://github.com/inkle/ink/releases/tag/v1.2.1)，2026-05-05，含 Mac 通用二进制、中文字符范围命名及文档调整。 |
| [YarnSpinnerTool/YarnSpinner](https://github.com/YarnSpinnerTool/YarnSpinner)，默认分支 main，查询时未归档 | 已读 [LICENSE.md @96a0e53](https://github.com/YarnSpinnerTool/YarnSpinner/blob/96a0e53835d6224cedeacb29f893fc9f8c293138/LICENSE.md)：MIT，版权所有者为 Yarn Spinner、Secret Lab 与贡献者。blob 为 `5efedba7fbf0332cde1ff9a917fac427f2bed213`。 | 最新查得[提交96a0e53](https://github.com/YarnSpinnerTool/YarnSpinner/commit/96a0e53835d6224cedeacb29f893fc9f8c293138)，2026-11-29，修正不再含动作的程序集仍需输出空元数据文件的处理；[v3.3.0](https://github.com/YarnSpinnerTool/YarnSpinner/releases/tag/v3.3.0)，2026-11-17，说明异步API的破坏性变更。 |

上述证据证明近期存在具体维护动作，不能证明缺陷少、响应速度或未来支持承诺。最新提交也不是已发行的稳定依赖版本；正式采用应固定发行版后重新核对该版许可与依赖。

## 适配判断

**ink：当前 DISTILL，候选 ADOPT。** 固定修订的[README](https://github.com/inkle/ink/blob/4011b8c0a01828c61dd2331613c1038a3a5f294b/README.md)确认核心为C#，编译故事为JSON，宿主逐行取文本并提交选项；它不是完整游戏引擎。适合研究条件分支、回流和故事状态，优先用于“证据改变可用问法”的样本。采用成本包括对话UI、事件绑定、语言资源、存档与内容升级；JavaScript端口、编辑器和引擎适配分别核验，不能从核心许可推断全部授权或兼容性。对本项目的优先适配是推论，尚未跑样本。

**Yarn Spinner：当前 DISTILL，候选 ADOPT。** 固定[README](https://github.com/YarnSpinnerTool/YarnSpinner/blob/96a0e53835d6224cedeacb29f893fc9f8c293138/README.md)确认通过台词、选项、命令与游戏交互，当前仓库是核心编译器，需要适配具体引擎。适合研究对话与场景操作的明确接口。v3.3.0 的 `Dialogue/VirtualMachine` 改为异步，直接接库者需处理响应器和取消等行为；成本不仅是显示一句话，还包括命令完成、跳过及存档时机。Unity或其他宿主包未核验，栈未定时不予直接批准。

两份实际MIT文本均允许在其条件下商业使用、修改和分发，要求在副本或实质部分保留版权及许可通知；不据此授权示例美术、音乐、字体或他人故事。借鉴方法只提炼原创状态契约；采用依赖才把相应代码引入构建与维护清单。

## 共同验证门槛

用同一段原创小场景比较：读到收据写入 `evidence=true`，解锁质询；选项改变证人态度，存档后重入仍保持。由游戏拥有持久世界状态，叙事层请求状态变化，选择一次提交，防重复发奖励。验收：条件可追踪、所有出口可达、跳过不漏执行、换语言不改flag、旧存档有迁移方案。下一步先批准宿主栈与版本，再选一个做样本；未做编译、运行、PC打包和人类作者测试，不能把仓库活跃或许可证明确写成集成已通过。
