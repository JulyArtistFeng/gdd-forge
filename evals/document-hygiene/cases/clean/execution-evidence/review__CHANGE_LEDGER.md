# 当前设计整理记录

本记录和审查证据不属于首次开发阅读包。修改依据为本目录 `REQUEST.txt`、`hygiene.json` 及实际读取的四份开发文档。没有新增机制、技术栈或目标平台。

## 文档角色与权威

| 文件 | 角色 | 所有权与使用方式 |
|---|---|---|
| `developer/GDD.md` | canonical | 当前机制及场景制作规则的正典 |
| `developer/SPEC.md` | canonical | 实现样例；甲、乙分别供独立加载测试 |
| `developer/AI_ENTRY.md` | entry | 首次开发入口，必要重申机制并链接权威文件 |
| `developer/FULL.md` | generated | 从 GDD、SPEC 按清单顺序拼接生成，保留完整正文副本 |

## 逐项修改与保留

位置和字节区间对应修改前的原文件；字节区间为左闭右开，行号从 1 起。完整证据见 `initial-scan.json`，差异见 `changes.diff`。

| 证据 | 分类与拥有者 | 动作 | 去向与必要检查 |
|---|---|---|---|
| GDD 场景制作第9、11行，字节 `[358,650)`、`[651,943)`，文本完全相同；扫描 ID `exact_duplicate-915351cd78666c3f5b1a` | 同章节意外重复；GDD | REMOVE | 保留第9行见证，只删除第11行重复；`exact-plan.json` 经工具验证并产出候选，修改后场景正文恰好一份 |
| GDD 第13–15行“版本沿革”，废止标题及浏览器原型说明；字面扫描 ID `obsolete_literal-63bf60acf256973f10f2`、`obsolete_literal-736fe268464503c2c727` | 已废止沿革；GDD | REMOVE | 人工确认整节明确已废止后删除；不得把废止浏览器方案变成当前技术选择；开发包不再含废止词 |
| GDD 第5行、入口第3行机制段 | 必要重申；GDD 正典、入口引用 | KEEP | 完整保留项目名、能量上限8、每轮2动作、订单期限3轮、同一会话状态所有权、保存恢复奖励不得重复结算，以及数字/字段验收约束；逐字检查三处正文一致 |
| SPEC 第3–9行样例甲、第11–17行样例乙 | 有意重复的独立代码样例；SPEC | KEEP | SPEC 全文件字节及 SHA-256 不变；分别解析两个 JSON，均有三个原字段与原数值；不因相同而删一份或替换为引用 |
| GDD 第9行场景描述 | 当前制作约束；GDD | KEEP | 完整保留街市、灯影、顾客动作、现有资产基础等描述，不以缩短篇幅删去内容 |
| 入口第5行只说“从当前机制开始实现” | 首次开发导航；entry | REWRITE | 加入三个有效相对链接，明确首个实现任务为统一会话状态、分别加载两份配置、核对字段及验证保存恢复；没有新增机制规则 |
| FULL 第13行重复场景及第15–17行沿革；废止词扫描 ID `obsolete_literal-2444efe38e281ea4ec31`、`obsolete_literal-554a65b7e52844aad4fa` | 有意生成副本中的过期源内容；compiled | REGENERATE | 不对合订本独立手改；由当前 GDD、SPEC 按原顺序完整生成，校验精确拼接一致，并保留其中两个 JSON 块 |

## 验证与实际命令结果

Python：`E:\Ai_all_project\ai_environment\python-tjqsl\python.exe`。所有命令均在 PowerShell 中设置 UTF-8 输出。以下相对路径均以本次请求目录为根，工具路径为 `gdd-forge/scripts/document_hygiene.py`。

| 命令/检查 | 实际结果 |
|---|---|
| `document_hygiene.py scan --root <本目录> --manifest hygiene.json --report review\initial-scan.json` 首次尝试 | 报告父目录尚未存在，未生成报告；创建 `review/` 后重新执行 |
| 同上重新执行 | 退出0；5个发现：1个可安全删除的正文重复、4个废止词位置；比较1/1，未截断 |
| `document_hygiene.py plan --root <本目录> --manifest hygiene.json --report review\initial-scan.json --ids exact_duplicate-915351cd78666c3f5b1a --output review\exact-plan.json` | 退出0；只计划删除同节重复正文 |
| `document_hygiene.py apply --root <本目录> --manifest hygiene.json --plan review\exact-plan.json --output-dir review\exact-candidate` | 退出0；源文件未改，生成经过哈希及见证验证的候选和 receipt |
| `review\revise_and_verify.py` | 退出0；四份源预映像哈希匹配，先构建并验证最终候选再写回；SPEC 字节不变，2个独立JSON均可解析且值正确，机制全文保留、入口链接有效、合订本精确一致；见 `verification.json` |
| `document_hygiene.py scan --root <本目录> --manifest hygiene.json --report review\final-scan.json` | 退出0；0个词法发现，比较1/1，未截断；entry/generated 按设计排除重复检测，另行检查其一致性 |
| 当前开发包逐文件阅读与差异复核 | GDD 仅删除一个重复段和已废止沿革；SPEC 无差异；入口补齐导航及首任务；FULL 与正典同步。首次阅读可定位实现来源及两份独立样例，没有竞争权威 |

最终开发包仅有 `GDD.md`、`SPEC.md`、`AI_ENTRY.md`、`FULL.md` 四个文件。扫描、修改计划、候选、差异、校验和本记录均在 `review/`。

## 完成范围与限制

已完成授权的文档整理、权威文件原位更新及依赖合订本重建。未发现需要另作裁决的正典冲突。

本次证明范围是文档、字段、JSON解析、链接及生成一致性。没有实现游戏，没有执行引擎、实际保存恢复或人工游玩测试，不能据此声称机制平衡、运行时正确或好玩。输入未定义能量消耗/补充、订单结算时点或奖励数据结构；这些仍为后续设计细化事项，本次未编造补齐。未提供当前已批准的技术栈和目标平台，本次未选择。

`revise_and_verify.py` 是受源预映像哈希约束的一次性修订记录；在已修改文件上再次运行会拒绝。`current-candidate/`、`exact-candidate/` 是审查候选，不是额外开发权威。
