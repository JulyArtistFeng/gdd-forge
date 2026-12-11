# 太空维修场景：双语八句

原创场景提案。玩家扮演维修员；飞船燃料压力持续下降，泄漏源尚未定位。维修员用短句、手边工具和带疲惫感的玩笑缓解压力；AI用完整句、测量事实和明确边界表达关切，不把推测说成结论。假设飞船可隔离后舱，那里存放无法转移的植物样本；这些样本与玩家活命的代价在选择前同时告知。

以下是八个对话键，各有中英文本；第7、8句根据唯一一次选择读取对应变体，同一遍游戏始终播放八句。

| 键／说话者 | 中文 | English |
|---|---|---|
| S01 维修员 | {pilot}，借我一点好运。扳手已经借完了。 | {pilot}, spare me some luck. I'm out of spare wrenches. |
| S02 AI | 燃料压力仍在下降。泄漏源尚未定位。 | Fuel pressure is still falling. The source of the leak has not been located. |
| S03 维修员 | 我也没找着。别给那根管子判刑，我还没拆它。 | I haven't found it either. Don't convict that pipe yet. I haven't opened it up. |
| S04 AI | 按当前损失速率估算，安全操作时间剩余{minutes}分钟。 | At the current loss rate, an estimated {minutes} minutes of safe operating time remain. |
| S05 维修员 | 所以，要么丢掉后舱样本，要么拿剩下的燃料赌一次检查。 | So we lose the samples in the aft bay, or spend more fuel trying to find the leak. |
| S06 AI | 是。隔离将使样本失温；继续排查将消耗返航储备。两种方案都不能确认泄漏源。 | Correct. Isolation will compromise the samples' temperature control. Further inspection will consume return fuel reserves. Neither option will identify the source by itself. |
| S07A 维修员 | 隔离后舱。……回去以后，样本损失报告我签。 | Isolate the aft bay. …I'll sign the sample-loss report when we get back. |
| S08A AI | 已隔离。样本温控已关闭。压力变化仍需观测。 | Aft bay isolated. Sample temperature control is off. Pressure changes still require observation. |
| S07B 维修员 | 留住样本。我再查一段管路，手别抖就行。 | Keep the samples safe. I'll check one more section of pipe. Just need steady hands. |
| S08B AI | 已记录。返航储备将持续消耗；达到下限时，必须停止排查。 | Recorded. Return reserves will continue to decrease. Inspection must stop at the reserve limit. |

## 唯一选择与状态

在 S06 后暂停，无真实倒计时；`{minutes}` 是剧情估算显示，不因阅读速度减少。选项 A“隔离后舱／Isolate aft bay”预告失去样本；选项 B“继续排查／Continue inspection”预告降低返航储备。选择界面文字也纳入语言包。

初始 `route=unset, aft_isolated=false, samples=stable, reserve=normal, leak_source=unknown`。A 原子提交 `route=isolate, aft_isolated=true, samples=lost`，返航储备保留在选择时水平，但不能宣称泄漏已止；播放 A 变体，后续出现赔偿与损失报告。B 提交 `route=inspect, samples=stable, reserve=reduced`；播放 B 变体，后续检查发现证据前 `leak_source` 仍为 `unknown`，返航需节省推进。下限到达时结束排查，转入同一紧急返航段，保留储备代价，无无限检查或死循环。存档由场景状态持有，恢复时不再次扣资源；重读仅显示已播放文本。

## 英文审校记录与交付边界

已做文本层面的语义对照：两种语言都只报告压力下降，不让维修员提前知道漏点；样本损失与返航储备代价一致。词表固定 `aft bay=后舱`、`return fuel reserves=返航储备`；键及分支逐行配对，`{pilot}` 在 S01、`{minutes}` 在 S04 的大小写与括号一致，数量各一。英文调整语序与口语节奏，让维修员能省略主语，AI保留审慎的限定词。

尚缺独立母语编辑、演员朗读、占位符实际替换、长名字与多位数分钟的字幕/UI测试，以及引擎内分支回放；未将自审称作母语质量认证。可失败验收：任何语言若暗示已确认漏点、A/B同时生效或读档再次扣储备，即不通过。
