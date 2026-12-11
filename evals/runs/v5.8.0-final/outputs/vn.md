# 《未亮的红灯》：可玩双语场景

这是一个完整的单场景原型脚本，不代表完整视觉小说。原创补充设定为提案：姐姐林遥、弟弟林舟、门卫老陈；地点为学校值班室，放学后的雨夜。玩家扮演林遥。引擎与目标平台未定。

玩家体验假设：同一条坏录像信息，选择怎样取得，会改变姐姐与门卫下一次交涉的可能性。悬念来自证据缺口，不以门卫知道真相为前提。

## 入口、声线和状态

入口事实：林遥只知道弟弟今天没有回家；老陈知道后门录像坏了，担心漏报故障被追责，尚未告诉姐姐。他不知道林舟去了哪里，也不知道失踪原因。屏幕上的红灯只是录像设备状态，不能证明林舟走过后门。

林遥说话短、具体、不断追回“我弟弟”，不使用警方推理术语。老陈先说流程和责任范围，句子绕，真被逼到实处时会变短；不做神秘全知式暗示。

| flag | 初值 | 归属和含义 |
|---|---|---|
| `gate_choice` | `NONE` | 存档；只可变为 `PRESS` 或 `LISTEN`，互斥 |
| `camera_fault_known` | false | 存档；姐姐是否已被告知录像故障 |
| `fault_note_copy` | false | 存档；是否取得门卫签字的故障说明，非失踪证据 |
| `guard_cooperative` | false | 存档；是否愿意当面带姐姐查看后门 |
| `next_step` | `UNSET` | 存档；`DUTY_DESK` 或 `BACK_GATE` |
| `scene_done` | false | 存档；本场结果已提交，防止重复获得资料 |

## S0：共同开场

【雨敲在值班室铁棚上。老陈把一本登记册压在胳膊下面。】

*Rain drums on the metal awning. Chen keeps a register pinned beneath his arm.*

**VN_01 林遥：**「林舟是我弟弟。他没回家。您今天见过他吗？」  
**Lin Yao:** “Lin Zhou is my brother. He hasn't come home. Have you seen him today?”

**VN_02 老陈：**「这个点，学生都散了。你先打他电话，家里再问一遍。」  
**Chen:** “School's been out a while. Try his phone. Check with your family again.”

**VN_03 林遥：**「打过了。我现在问的是您。」  
**Lin Yao:** “I have. I'm asking you.”

**VN_04 老陈：**「我守的是正门。别的地方……不归我一个人管。」  
**Chen:** “I cover the front gate. The rest of the school… isn't all on me.”

【林遥看向桌上的显示器。黑画面下，一盏红灯没有亮。老陈用登记册挡住半边屏幕。】

*Yao looks at the monitor. Below its black screen, a red light stays dark. Chen shifts the register across half the screen.*

**VN_05 林遥：**「那台能查到什么？」  
**Lin Yao:** “What can you check on that?”

**VN_06 老陈：**「现在查不了。你在门口站着，我也没法干活。」  
**Chen:** “Nothing right now. And I can't get on with my job while you're standing there.”

此处暂停，玩家只看到下面两项。无倒计时；停留不改变任何世界状态，可保存并退出。恢复后仍停在本选择，不替玩家做决定。

| 选择键 | 中文按钮 | English button |
|---|---|---|
| `PRESS` | 要求他写明为什么查不了，并签字 | Ask him to put the reason in writing and sign it |
| `LISTEN` | 把登记册推回去，请他从头说 | Push the register back and ask him to start again |

## S1P：选择 PRESS 后立即播放

**VN_P01 林遥：**「那就写下来。为什么查不了，您签字。我拿去值班办公室问。」  
**Lin Yao:** “Then write down why. Sign it. I'll take it to the duty office.”

**VN_P02 老陈：**「你这是要告我？我可没说见过你弟弟。」  
**Chen:** “You're reporting me? I never said I'd seen your brother.”

**VN_P03 林遥：**「我没让您写见过。写您确定的。」  
**Lin Yao:** “I'm not asking you to say you saw him. Write what you know.”

【老陈抽出一张便笺，写了又划掉。最后留下：“后门录像设备故障，现无法查询。”他签上名字。】

*Chen takes a sheet of paper, writes, then crosses something out. What remains reads: “Rear-gate recording equipment faulty. Footage currently unavailable.” He signs it.*

**VN_P04 老陈：**「昨天就坏了。我没报。就这件事。你弟弟的事，我不知道。」  
**Chen:** “It broke yesterday. I didn't report it. That's all. I don't know what's happened to your brother.”

**VN_P05 林遥：**「我先去问。纸我带走。」  
**Lin Yao:** “I'll ask there. I'm taking this.”

【他松开便笺，却把登记册收进抽屉。】

*He lets go of the note, then locks the register in a drawer.*

提交：`gate_choice=PRESS; camera_fault_known=true; fault_note_copy=true; guard_cooperative=false; next_step=DUTY_DESK; scene_done=true`。即时反馈：取得可出示的故障说明，门卫结束交谈。代价：失去当晚由他陪同查看后门的机会。

## S1L：选择 LISTEN 后立即播放

【林遥把登记册轻轻推回他面前，没有伸手翻。】

*Yao pushes the register back toward him without opening it.*

**VN_L01 林遥：**「您怕写进去什么？我先听。别再让我回家等。」  
**Lin Yao:** “What are you afraid will go in that book? I'll listen. Just don't send me home to wait again.”

**VN_L02 老陈：**「昨天，后门录像就坏了。我没报上去。想着修好了，也就……」  
**Chen:** “The rear-gate recorder broke yesterday. I didn't report it. Thought if I got it fixed, that would…”

**VN_L03 林遥：**「所以没有录像。不代表他走过后门。对吗？」  
**Lin Yao:** “So there's no recording. That doesn't mean he went through the rear gate. Right?”

**VN_L04 老陈：**「对。我不知道他去哪儿了。我能带你看看门，别的不能瞎说。」  
**Chen:** “Right. I don't know where he went. I can show you the gate. I can't make up the rest.”

**VN_L05 林遥：**「带路。故障的事，回来还得记。」  
**Lin Yao:** “Show me. And when we get back, this fault still goes in the book.”

【老陈拿起手电。登记册留在桌上，林遥没有拿走。】

*Chen picks up a torch. The register stays on the desk. Yao leaves it there.*

提交：`gate_choice=LISTEN; camera_fault_known=true; fault_note_copy=false; guard_cooperative=true; next_step=BACK_GATE; scene_done=true`。即时反馈：门卫承认故障并带路。代价：没有签字资料，不能使用需要书面凭据的办公室选项；并非替他永久隐瞒故障。

## S2：下一场入口的实际回声

这里只交付两段后续入口，不声称整章已写完。

`PRESS → DUTY_DESK`：姐姐在值班办公室出示便笺。

**VN_EP01 值班老师：**「这张留给我。我先登记设备故障，再和你核对林舟最后一次联系。别把坏录像当成他走后门的证明。」  
**Duty teacher:** “Leave this with me. I'll log the equipment fault, then we'll go over when you last heard from Zhou. A broken recorder doesn't prove he used that gate.”

**VN_EP02 林遥：**「最后一条是我发的。他没回。」  
**Lin Yao:** “The last message was mine. He didn't reply.”

此后进入统一的“核对联络记录”调查节点；只对纸张做一次交付，记 `fault_note_copy=false`、`fault_note_filed=true`。不得再次提交获益。

`LISTEN → BACK_GATE`：门卫照亮门边的设备箱，不触碰锁。

**VN_EL01 老陈：**「箱子在这儿。我只说机器坏了。你看见什么，就记什么。」  
**Chen:** “Here's the box. All I'm saying is the recorder's broken. Write down what you actually see.”

**VN_EL02 林遥：**「门是关着的。我看不出他来过。我们去值班办公室，把故障记上。」  
**Lin Yao:** “The gate's closed. I can't tell whether he was here. Let's go to the duty office and log the fault.”

进入同一个“核对联络记录”节点，凭本人陈述登记 `fault_report_oral=true`，不生成签字便笺。后续只能选择“请老师联系门卫核实”，不能显示“出示便笺”。陪同查看的差异保留为姐姐可以说明检查现场情况；不能据此推出弟弟去向。

## 重读、跳过与验收

正文重读菜单逐行显示已读键，不触发提交；双语切换不新开分支。已完成后点“继续”按 `next_step` 进入相应回声。要看另一支，使用场景起点的独立回看副本，恢复全部入口值；退出副本丢弃副本状态。正常存档不同时持有两支利益。

跳过已读文本也必须停在选择处；选定后一次性写入该支结果。关闭游戏前未选则没有提交；已选则读取该支稳定出口，不重复签字或拿手电。若不再输入，本场保持选择界面或已完成的静态出口，无隐形追责计时器。

实际完成：逐支纸面走读 `S0→PRESS→EP`、`S0→LISTEN→EL`，核对两支都获得“录像故障”这一信息，只有 PRESS 取得便笺；EL 后的办公室不要求便笺。检查了英译的知识边界、按钮效果与 flag 一致性。可失败验收：若任一行暗示门卫知道弟弟去向，若 LISTEN 可直接出示便笺，或重读累加另一支物品，则不通过。

限制：这是作者自审及纸面状态核对；没有独立编辑、母语审校、真人朗读、玩家理解测试或引擎运行证据。
