# 维修通道：8句中英对话与选择契约

这是一段独立样例。维修员“岑”靠手感工作，用短句、自嘲和工具比喻缓解压力；飞船 AI“规准”用完整句，区分观测、估算和结论，不说俏皮话。岑不知道泄漏源；AI 也只知道燃料压力下降，不能把一个可疑接头当成已确认源头。表内恰好八句对白，玩家选择 UI 单列。

| 稳定键 | 说话者 | 中文 | English |
|---|---|---|---|
| ENG_001 | 岑 | {pilot}，扳手借我。船又在跟我装没事。 | {pilot}, pass me the wrench. The ship's pretending it's fine again. |
| ENG_002 | 规准 | 燃料压力持续下降。按当前速率，安全余量可维持{minutes}分钟。 | Fuel pressure is falling. At the current rate, the safety margin will last {minutes} min. |
| ENG_003 | 岑 | 别盯着这只接头。它脏，可我还没查出哪儿漏。 | Don't pin this on the coupling. It's filthy, but I haven't found the leak. |
| ENG_004 | 规准 | 同意。外观不足以判定泄漏源。隔离燃料区段可停止供给，但会中断主推进。 | Agreed. Appearance alone cannot identify the source. Isolating the fuel section will stop the feed, but interrupt main propulsion. |
| ENG_005 | 岑 | 一边是堵漏，一边是赶船期。真会挑时候。 | Stop the fuel feed or make our slot. Great timing. |
| ENG_006 | 规准 | 两项后果已列明。请确认操作。当前证据不支持更精确的定位。 | Both consequences are displayed. Confirm your action. The available evidence does not support a more precise location. |
| ENG_007 | 岑 | 记在我名下。回头别替我把账抹了。 | Put my name on it. And don't quietly wipe the bill later. |
| ENG_008 | 规准 | 指令已执行。责任记录已保存；泄漏源仍未确认。 | Command executed. The responsibility record is saved. The leak source remains unconfirmed. |

ENG_006 后显示以下唯一选择，选定后再播 ENG_007、ENG_008。具体执行反馈用状态面板展示，最后两句在两路都成立。

| UI 稳定键 | 中文选择及明确代价 | English choice and cost | 即时状态 | 后续回声 |
|---|---|---|---|---|
| ENG_CH_ISOLATE | 隔离燃料区段。停止供给，失去本次准点对接窗口。 | Isolate the fuel section. Stop the feed and miss this docking slot. | `mode=ISOLATED; propulsion=OFF; feed=STOPPED; slot=MISSED`。压力继续监测，不宣称修复完成。 | 港口收取延迟停泊费；维修任务继续要求查找泄漏源，不能直接结算“修好”。 |
| ENG_CH_DRIFT | 停机漂航并做区段诊断。消耗一次性诊断探针，获得区段读数；燃料尚未隔离。 | Shut down and drift for a sectional scan. Spend the single-use probe for section readings; fuel remains unisolated. | `mode=DIAGNOSIS; propulsion=OFF; probe=0; feed=OPEN; section_readings=true`。不会立即确定源头。 | 获得后续排查选项；探针不能用于下一次故障。诊断结束强制安全隔离，也失去本次窗口。此路多付探针，换取读数。 |

入口提案：`mode=AWAITING; probe=1; source_known=false; slot=OPEN`。两路都保留 `source_known=false`；只有后续独立排查证据才可改变。岑的签名责任记录只写一次。

燃料余量计时属于演出暂停型：阅读与选择时冻结，确认后按剧情步骤结算，不考验阅读速度。诊断从开始到完成占一个动作步骤；完成后即使玩家不再输入也自动隔离并进入停机安全摘要，不无限保持开放供给。若诊断中退出或存档，恢复时继续同一步，探针不会再扣。退出选择界面取消待确认操作、保留入口检查点；没有输入不会默认让岑擅自选择。

## 占位符与术语

`{pilot}` 是纯文本称呼，由本地化层转义后插入，不能包含富文本控制符；空值使用项目批准的默认称呼，未配置时阻止该句展示并记录内容错误。`{minutes}` 是大于零的整数分钟安全余量显示值，数据由同一个演出快照提供，两种语言不得各算一次；到零改走另一个安全告警键，不以本句表示“仍有余量”。中文直接接“分钟”；英文用单位缩写 `min`，1 min / 2 min 均成立，不需要把复数后缀塞进占位符。若未来改成完整单词，另设 one/other 资源键。

术语固定为 fuel pressure / 燃料压力、isolate / 隔离、fuel section / 燃料区段、main propulsion / 主推进、leak source / 泄漏源。隔离是停止供给，不能误译为已查明或修好泄漏。

## 审校记录与缺口

本次做了文本自审：逐句对照事实、语气和代价；把岑的口语与 AI 的审慎陈述拉开；检查对白键 ENG_001–008 各出现一个中英对，ENG_001 双语均含且只含一个 `{pilot}`，ENG_002 均含且只含一个 `{minutes}`，其余对白无占位符。选择两路的推进停机、丢失窗口与探针支出保持一致。英文“Stop the fuel feed”有意避免岑把未知源头说成已经堵住。

这属于作者级双语编辑和手工键/占位符核对，未运行自动导入、独立母语审校、配音朗读、字幕计时、字体及 UI 扩展测试，也未做引擎验证。八句不能证明完整游戏的声线覆盖或英语发行质量。