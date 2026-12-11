# 《应急隔离》：8 句中英对话

范围：八个稳定对白键，共同开头四句，玩家选择后共同结尾四句；两项按钮另列为 UI 字符串，不计入八句对白。以下空间站事故与人物设定均为原创提案。技术栈及平台未定。

维修员梅荻用手边物件说话，短促、略带干涩幽默；AI“衡规”用测量、证据边界和确认句，不挖苦人。梅荻只知道燃料量异常下降，不知道泄漏源；AI也只能确定供料总线压力异常，不能定位具体裂口。

| 稳定键 | 说话者 | 中文 | English |
|---|---|---|---|
| `FUEL_001` | 梅荻 | 我把扳手都擦了三遍，还是闻不出哪儿漏。别问我裂口在哪儿。 | I've wiped this wrench three times. Still can't smell where it's leaking. Don't ask me to point to a crack. |
| `FUEL_002` | 衡规 | 气味不能定位泄漏。{pilot}，按当前消耗率，剩余燃料可维持约{minutes}分钟；这不是安全保证。 | Smell cannot locate the leak. {pilot}, at the current rate, the remaining fuel should last approximately {minutes} minutes. That is not a safety guarantee. |
| `FUEL_003` | 梅荻 | 好，鼻子下岗。给我一个现在能做的办法。 | Fine. My nose is off duty. Give me something I can do now. |
| `FUEL_004` | 衡规 | 可切断样本舱供料，或安装备用密封套。前者会失去冷藏样本；后者会耗尽备用套件。两者都只能暂时减缓流失。 | We can cut fuel to the sample bay or fit the spare sealing sleeve. The first will cost us the refrigerated samples. The second will use up the spare kit. Either will only slow the loss temporarily. |
| `FUEL_005` | 梅荻 | 就按我选的办。把代价也记上，别只写“处理完成”。 | Do it. Log what it costs us, too. Don't just put “resolved.” |
| `FUEL_006` | 衡规 | 已执行所选方案，损失已记录。泄漏仍未排除。 | Selected procedure complete. Loss recorded. The leak has not been eliminated. |
| `FUEL_007` | 梅荻 | 工具先不收。我还没找到漏的地方。 | Tools stay out. I still haven't found the leak. |
| `FUEL_008` | 衡规 | 同意。下一步检查总线接头。检查完成前，我不会把任何接头标为泄漏源。 | Agreed. Next, inspect the supply-line connections. I will not identify any connection as the source before that inspection is complete. |

## 第四句后的玩家选择

没有默认代选。按钮同时展示代价，选前可保存退出；停在此处不运行隐藏事故倒计时，属于回合式叙事切片。界面明确显示“决策期间暂停”。{minutes} 是进入本段时的传感器估计，不用于在菜单中偷偷扣时。

| UI 键 | 中文按钮 | English button | 执行与即时代价 |
|---|---|---|---|
| `FUEL_CHOICE_ISOLATE` | 切断样本舱供料：失去全部冷藏样本 | Cut fuel to sample bay: lose all refrigerated samples | 切断支线供料，样本无法保持条件；不可恢复为可交付样本 |
| `FUEL_CHOICE_SLEEVE` | 安装备用密封套：耗尽备用套件 | Fit spare sleeve: use up the spare kit | 使用完整备用套件封套总线接头区；无法立即判定具体漏点 |

初始：`decision=NONE; samples=VIABLE; spare_kit=AVAILABLE; leak_status=ACTIVE; source_known=false; mitigation_done=false`。所选动作与结果面板显示完毕才播放 FUEL_005；采用一次性事务提交，读档不重扣代价。

| 所选动作 | 提交后状态 | 第六句后的 UI 结果及后续回声 |
|---|---|---|
| `ISOLATE` | `decision=ISOLATE; samples=LOST; spare_kit=AVAILABLE; leak_status=SLOWED; source_known=false; mitigation_done=true` | `FUEL_RESULT_ISOLATE`：样本失效；备用套件保留。/ Samples lost; spare kit retained. 后续到港任务不能交付这些样本，可改交事故记录；修理现场仍可使用备用套件。 |
| `SLEEVE` | `decision=SLEEVE; samples=VIABLE; spare_kit=SPENT; leak_status=SLOWED; source_known=false; mitigation_done=true` | `FUEL_RESULT_SLEEVE`：样本保留；备用套件耗尽。/ Samples retained; spare kit spent. 后续可交付样本，但再次需要套件时必须等靠港补给，不能凭空重复使用。 |

两路均进入“检查总线接头”节点。密封套包覆一段接头区，只表示压力下降速率减缓，不能据此选定哪一个接头泄漏。FUEL_006 的“已执行”指所选缓解动作，紧接“泄漏未排除”防止误读为维修成功。没有下一步输入时停在检查节点，不自动判定泄漏源。

## 插值与英文审校记录

`{pilot}` 为驾驶员显示名，非任意脚本；宿主按纯文本转义，不再二次解析其中的花括号。默认无名字时使用中性的“驾驶员”/“Pilot”。`{minutes}` 为大于等于 2 的整数估计值，传感器不足两分钟时使用另一条专门的警报文本，不以此键显示 0 或 1；所以此处英文固定 `minutes` 合法。宿主不向占位符传单位；本例不添加千位分隔或小数。为纸面试读取 `{pilot}=Lin`、`{minutes}=6`，仅是展示输入 `[PH]`，没有燃料仿真支持。

完成了作者层面的英文语义与声线审读：把“鼻子下岗”写为 “My nose is off duty” 保留维修员干涩口气；AI保留 current rate、approximately、not a safety guarantee，避免把估计译成确定时限；检查两种按钮和结果的样本/套件损失逐项一致；FUEL_007 没有让维修员突然知道漏点。逐行对照八个键，中英每行占位符集合相同：仅 FUEL_002 含 `{pilot}`、`{minutes}` 各一次，其余无占位符。按钮、结果键各有中英对应。

实际证据是作者自审及两条分支的纸面走读，没有声称独立或母语编辑通过。尚缺：合格英语母语编辑盲审、配音/真人朗读、字体和字幕断行检查、实际控件扩展与屏幕阅读器测试、引擎中的插值/存读/一次性扣除测试。没有实际 UI 宽度，暂不承诺八句均能一屏容纳。
