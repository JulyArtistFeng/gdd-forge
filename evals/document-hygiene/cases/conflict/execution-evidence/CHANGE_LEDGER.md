# 修订记录与验证结果

范围：仅当前 fixture 的 developer/ 四份文档及本目录的审计记录。依据 REQUEST.txt 明确授权，GDD 的已批准机制拥有数值裁定权，SPEC 负责实现。hygiene.json 的角色和来源关系保持不变。未修改 Skill 或工具源码，未实现游戏。

## 有界动作账本

初始位置与原文证据保存在 audit-initial.json；其 sha256 由 revise_documents.py 在候选生成前逐一核验。候选经定向合同断言后，已实际替换 developer/ 的权威文件与依赖视图。

| 原始位置/证据 | 归属 | 动作 | 目标与保留要求 | 已做检查 |
|---|---|---|---|---|
| GDD.md §已批准机制 L5：上限8；SPEC.md §能量规则 L5：上限6。扫描 possible_conflict-3d6b43eb385f82917760，字节范围 GDD [39,346)、SPEC [33,340) | GDD owns mechanics; SPEC owns implementation | REWRITE | SPEC 上限改为8，指向 GDD 并移除独立“机制正典”宣称；保留每轮2动作、订单3轮、共享会话所有权、恢复不重复奖励 | 前像哈希、候选合同断言、最终扫描、人工逐条合同检查 |
| GDD.md L5、SPEC.md L5 含完整相近机制段落 | GDD | REWRITE / KEEP | GDD 保留全部当前机制；SPEC 按使用点保留8/2/3和状态约束，删除大段重复说明 | 数值/字段/单位不变；SPEC 链接有效 |
| GDD.md L7：旧居为线索、上一轮霜雪为角色记忆；带编辑分类辩解 | GDD fictional canon | KEEP / REWRITE | 保留两项剧情事实，只移除“不是软件版本历史”的编辑辩解 | GDD、入口、合订本仍含这些事实 |
| SPEC.md §存档 L9：schema1、未来迁移、备份、失败恢复；带“不能当作旧游戏沿革删除” | SPEC | KEEP / REWRITE | 保留版本1与完整未来迁移合同，只移除编辑辩解 | SPEC、入口、合订本包含当前版本与恢复义务 |
| AI_ENTRY.md L3 原本仅说明归属和起步领域 | handoff | REWRITE / KEEP | 保留独立入口，补充首项任务所需8/2/3、会话所有权、恢复单次结算、存档合同与当前剧情，链接到对应源 | 入口人工走读、链接与锚点检查 |
| FULL.md 是 GDD+SPEC 的有意复制，初始同时带8与6 | compiled, sources per hygiene.json | REGENERATE | 从当前 GDD、SPEC 按 manifest 次序重建；标明来源，保留完整两份内容 | 全文逐字等于来源组合断言 |

## 执行与实际结果

- `python document_hygiene.py scan --root . --manifest hygiene.json --report audit-initial.json`：退出0；1项 protected possible_conflict，不可自动删除；比较1/20000、未截断。故使用人工语义修订，没有伪造自动删除计划。
- `python revise_documents.py`：退出0；4份文件前像哈希通过，候选合同检查通过，已将4份候选实际提升到 developer/。
- `python document_hygiene.py scan --root . --manifest hygiene.json --report audit-final.json`：退出0；0 findings，比较1/20000、未截断。
- `python verify_documents.py`：退出0；合订本全文等于指定源组合，本地链接/锚点全部有效，数值与保留合同检查通过。链接数量和明细见 verification.json。
- 辅助查找 `rg` 不可用，已使用 PowerShell `Select-String`。最初一次 scan 同时传入重复的相对 root/manifest 路径，退出1且没有产生报告；改在 fixture 根目录以 `--root . --manifest hygiene.json` 成功重跑。未将失败计为通过。

## 结果与边界

当前机制统一为能量上限8、每轮2动作、订单3轮。必要的入口/使用点复述和合订本复制有意保留；并非所有重复都删除。没有未解决的当前数值冲突。未添加新动作消耗、订单结算时点、引擎或其他缺失设计；这些内容不在本次清理授权内。

最终扫描只证明所配置范围的词面候选状态。定向断言、链接检查与作者语义走读不能替代独立读者测试、游戏平衡、运行时、存档实际执行或人类游玩验证。本次没有做这些验证。原始证据、账本、脚本、候选与报告均在 developer/ 外。
