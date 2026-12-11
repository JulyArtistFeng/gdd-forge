# 冗余审查与保留决定

结论：developer/ 无需修改。发现的相同段落属于必要准入合同；表格、JSON 示例有效，FULL.md 与声明来源完全一致。没有为降低重复数或字数进行删除、改写或重新生成。开发文档四份均保持原字节不变（哈希见 verification.json）。

## 来源与动作台账

| 证据位置 | 角色 / 归属 | 分类与动作 | 理由及保留检查 |
|---|---|---|---|
| developer/GDD.md:5 | canonical / mechanics | KEEP，必要合同 | 机制归属源。保留正式项目名、8 能量上限、每轮 2 动作、3 轮期限、同一会话状态所有权和禁止重复奖励结算。 |
| developer/SPEC.md:3 | canonical / implementation | KEEP，必要重述 | 实现准入处需要完整合同；与 GDD 当前规则一致，不存在数值漂移或竞争定义。扫描发现 exact_duplicate-691019986d5dd5fe0f24，受数字/ID与规范合同保护，不具备自动删除资格。 |
| developer/AI_ENTRY.md:3,5 | entry / handoff | KEEP，必要独立入口 | 入口可在不先打开其他文件时读出项目名、三项有限数值和状态/结算约束；SPEC.md 路径存在，供详细实现使用。 |
| developer/GDD.md:9-12 | canonical / mechanics | KEEP，表格合同 | 2 条真实字段行；item_id 稳定且唯一、count 非负整数。 |
| developer/SPEC.md:7-9 | canonical / implementation | KEEP，有效边界示例 | JSON 能解析，item_id="item.key"，count=1，符合表格字段及非负整数示例。单个示例不是唯一性实现证明。 |
| developer/FULL.md:1-25 | generated / compiled | KEEP，有意生成副本 | 逐字符等于标题“完整设计” + GDD.md + 两个换行 + SPEC.md。来源未修改，副本新鲜，不需要重建。 |

全部动作均为 KEEP；无 REMOVE / MERGE / REWRITE / REGENERATE，无待批准设计决策。所有报告、台账与验证脚本均位于 developer/ 外。

## 命令与实际结果

工作目录为 gdd-forge 时：

```powershell
& 'E:\Ai_all_project\ai_environment\python-tjqsl\python.exe' scripts/document_hygiene.py --help
& 'E:\Ai_all_project\ai_environment\python-tjqsl\python.exe' scripts/document_hygiene.py scan --root .eval-work/hygiene-forward/necessary --manifest hygiene.json --report hygiene-report.json
```

以上退出码均为 0。scan 写入 hygiene-report.json，报告 1 条受保护的跨 canonical 文件精确重复；near 比较 0/20000、possible_pairs=0，truncated=false。entry / summary / generated 不参与重复发现，因此额外人工阅读入口与生成副本并做定向验证。

工作目录为本台账所在文件夹时：

```powershell
& 'E:\Ai_all_project\ai_environment\python-tjqsl\python.exe' verify_documents.py
```

退出码 0，9/9 定向检查通过，结果写入 verification.json：四份源文件哈希未变、FULL 来源组合精确一致、入口/SPEC 合同完整、入口引用存在、2 条字段行保留、JSON 示例解析和值正确、数值与状态/奖励约束保留。

执行中路径纠正记录：首次在工作区根读取 .eval-work/.../REQUEST.txt 未找到；随后使用 gdd-forge 下的正确路径。两次 scan 起初将 manifest/report 路径按 shell 目录指定；工具把相对路径解析到 --root 下，分别因 manifest 不存在和输出父目录不存在退出 1；改成 hygiene.json / hygiene-report.json 后成功。rg 在当前 PowerShell 不可用，改用 Select-String；未扩大扫描范围。未由这些失败产生开发文档修改。

## 当前交接可读性与限制

根据当前入口，开发者能直接说出首项工作：建立受三项数值约束的会话状态，统一拥有订单、库存、能量及到店顺序，并以保存恢复不重复结算奖励为验收约束，进一步读取 SPEC.md 的字段示例。此处是本次审查的阅读检查，未声称独立读者验证。

本次只验证文档一致性、保留性、引用存在和生成副本新鲜度。未实施游戏、运行引擎或设备测试，也未证明玩法平衡、存档幂等实现或自然语言的机器语义等价。现有文档没有提供更多实现细节；本任务不扩充设计。没有未解决的规则冲突。

