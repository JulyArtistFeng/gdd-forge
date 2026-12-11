# 舱段维修：八句中英对白

场景提案：PC单机叙事中的燃料异常处置。维修员乔恩只知道压力下降，尚不知道泄漏位置；AI“衡准”能确认读数与阀门状态，也未定位泄漏源。维修员用工具比喻、口语和短促玩笑压住恐惧；AI明确区分观测、推断与命令，用完整句，不模仿人类打趣。下表恰为八个发言条目，07与08为互斥分支。

| 字符串键／说话者 | 中文 | English |
|---|---|---|
| REPAIR_01／维修员 | {pilot}，先稳住船。我这把扳手可不包晕船。 | Hold her steady, {pilot}. My wrench doesn't cover motion sickness. |
| REPAIR_02／AI | 当前读数估计，辅助燃料箱将在{minutes}分钟后低于安全余量。泄漏位置尚未确认。 | Current readings indicate the auxiliary tank will fall below its safety reserve in {minutes} minutes. The leak location remains unconfirmed. |
| REPAIR_03／维修员 | 好，先别替漏点起名字。我只看见压力在掉。 | Right. Let's not name the culprit yet. All I can see is the pressure dropping. |
| REPAIR_04／AI | 可以隔离辅助燃料箱。若泄漏位于其他舱段，此操作不会消除泄漏。 | We can isolate the auxiliary tank. This will not stop a leak elsewhere in the ship. |
| REPAIR_05／维修员 | 关掉它，我们还够绕去救援站吗？ | If we shut it off, do we still have enough to reach the rescue station? |
| REPAIR_06／AI | 不够。保留供油可继续排查，但会延迟隔离；{minutes}分钟是余量估计，不是保证。请确认处置。 | No. Keeping the feed open allows further checks but delays isolation. The {minutes}-minute reserve estimate is not a guarantee. Please confirm your decision. |
| REPAIR_07／维修员，A | 隔离。绕路的钱省不了了，先把这口箱子关上。 | Isolate it. There goes our detour. Shut the tank off. |
| REPAIR_08／维修员，B | 先保留供油。我查下一组读数；有变化就叫我。 | Keep the feed open for now. I'll check the next set of readings. Tell me if anything changes. |

## 选择合同与状态

06后暂停推进，显示唯一一次选择；两个选项均不保证消除泄漏。A：“隔离辅助箱／失去救援站绕行余量”（“Isolate auxiliary tank / Lose rescue-station detour”）；B：“暂保供油／继续承担燃料流失风险”（“Keep feed open / Accept continued fuel-loss risk”）。玩家先看到代价，再确认，不设置隐藏倒计时。

选择A播放07，命令确认成功后置`aux_feed=ISOLATED; rescue_detour=false; leak_located=false; repair_choice=A`，UI显示阀门状态；若执行失败转故障提示，不能假装隔离成功。后续必须联络主航线救援，若读数仍下降则继续排查其他区域。选择B播放08，置`aux_feed=OPEN; diagnostic_pending=true; leak_located=false; repair_choice=B`；下一检查节点重新估算余量，可能失去绕行机会。数值耗量和检查耗时待平衡验证，不把对白估计当精确死亡计时。读档保留分支及确认状态，重读对白不重复提交命令。

## 本次审校与欠项

已做文本层面对照：八键中英对应；01的`{pilot}`、02与06的`{minutes}`逐字保留，大小写与花括号一致；06的英语重排保持“估计而非保证”，04保留条件限制；维修员从未断言泄漏源。术语统一“辅助燃料箱／auxiliary tank、隔离／isolate、安全余量／safety reserve”，避免把燃料箱误译为备用发动机。

英文按角色语气改写，未逐字套中文比喻；这仅是案头自审，不宣称母语流利度通过。尚缺英语母语编辑、两位配音者朗读、真实变量值的字幕宽度与时长检查、字体及读屏验证，以及隔离命令失败与存读档的引擎测试。`{minutes}`需运行时保证整数且不少于2；若允许1或小数，应另做复数规则与单复数语言键，不能只替换数字。
