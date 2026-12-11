# 《门内的雨》：可玩双语场景 VN_GATE_01

这是一段完整场景及一次后续回声，不代表完整视觉小说。玩家扮演姐姐林澄；点击推进，在唯一选择点选 A 或 B。所有舞台提示是演出说明。新增姓名、校名和维修单属于本场景原创提案。

## 人物与入口

姐姐只知道弟弟林越今天没回家；她没有目击、定位或失踪原因。她说短句、追问具体动作，着急时重说对方的词；不作诗，也不装成侦探。门卫周师傅知道后门录像设备故障，并把报修单藏在登记簿下，怕被追究拖延报修；他不知道林越去了哪里，更不知道失踪真相。他先用“按规定”“登记”挡人，松动后句子破碎、改口。

入口：夜间校门，尚未交涉。`approach=NONE, knows_camera_fault=false, fault_record=NONE, guard_help=false, scene_done=false, followup_seen=false`。`fault_record` 为 NONE / PHOTO / SIGNED_NOTE 的枚举，不允许同时持有两个互斥产物。学校值班室是两路共同可达的下一目标。

## 正文 / Scene

[雨敲着门卫窗。周师傅把一本登记簿往台灯下推；簿子下面露出半截黄色纸。 / Rain taps the booth window. Mr Zhou slides a visitor log under the lamp. A strip of yellow paper shows beneath it.]

**VN01 林澄**：林越。我弟。他没回家。让我进去找找。

**EN**: Lin Yue. My brother. He hasn't come home. Let me in to look for him.

**VN02 周师傅**：家属也得登记。班级、电话，写这儿。

**EN**: Family still have to sign in. Class and phone number. Here.

**VN03 林澄**：写完你就开门？

**EN**: And then you'll open the gate?

**VN04 周师傅**：写完我联系值班老师。别把两件事搅一块儿。

**EN**: Then I'll call the teacher on duty. That's a different matter.

[林澄接过笔，没有写。周师傅按住登记簿的一角。 / Lin Cheng takes the pen but doesn't write. Mr Zhou pins down one corner of the log.]

**VN05 林澄**：那先帮我看看录像。总能知道他有没有出去。

**EN**: Then check the cameras for me. At least we'll know whether he left.

**VN06 周师傅**：正门可以。其他的……得等明天。

**EN**: The front gate, yes. The others… that'll have to wait till tomorrow.

**VN07 林澄**：为什么要等？

**EN**: Why tomorrow?

**VN08 周师傅**：不是你想看，就什么都能看的。

**EN**: Wanting to see it doesn't mean I can show you everything.

[他将黄色纸压进簿子。玩家可见动作；姐姐并不知道纸上是什么。 / He tucks the yellow paper beneath the log. The action is visible; Cheng cannot read the paper.]

### 唯一选择 / Choose one

- **A / CH_GATE_A**：“把压着的那张纸拿出来。我不走，咱们一起等值班老师。” / “Show me the paper under your hand. I'm staying. We can wait for the duty teacher together.” 提示：能留下书面记录，但会使他戒备。 / Hint: Get a record, at the cost of his cooperation.
- **B / CH_GATE_B**：“我先登记。你怕担什么责任，也请告诉我。” / “I'll sign in first. If there's something you're afraid of being blamed for, tell me.” 提示：让他有机会主动解释，但暂不要求拍照。 / Hint: Give him room to explain; do not demand a photo yet.

### A：公开施压 / Apply pressure

[提交选择时写 `approach=PRESSURE`；其他结果在以下演出结束时一起提交。]

**VN_A01 周师傅**：你拍桌子也没用。这不是你弟的东西。

**EN**: Banging on the counter won't help. This isn't your brother's.

**VN_A02 林澄**：我没说是他的。拿出来。

**EN**: I didn't say it was. Show me.

[周师傅松手。纸上是后门摄像设备故障报修单。林澄当着他的面拍下故障栏和日期，镜头避开他人的姓名电话。 / Zhou lets go. It is a repair report for the rear-gate camera. Cheng photographs the fault description and date in front of him, keeping other people's contact details out of frame.]

**VN_A03 林澄**：坏了，就说坏了。你刚才让我等的是这个？

**EN**: If it's broken, say so. Is this what you wanted me to wait for?

**VN_A04 周师傅**：我没说他走过后门。我不知道。你拿这张去值班室，别说我给你查过人。

**EN**: I didn't say he used the rear gate. I don't know. Take that to the duty office. Don't tell them I traced him for you.

**VN_A05 林澄**：我只会说我看见了什么。

**EN**: I'll tell them what I actually saw.

[门开一条缝。周师傅转回窗内。 / The gate opens a crack. Zhou turns back into the booth.]

出口原子提交：`knows_camera_fault=true, fault_record=PHOTO, guard_help=false, scene_done=true`。即时获得照片及值班室通路；没有“弟弟使用后门”的证据。下一节点 `DUTY_OFFICE`。

### B：给出退路 / Leave him a way back

[提交选择时写 `approach=COOPERATE`。]

**VN_B01 林澄**：班级，电话。写好了。现在轮到你了。

**EN**: Class. Phone number. Done. Your turn.

**VN_B02 周师傅**：后门那个，录像坏了。报修……我拖了。我怕一问起来，全算我头上。

**EN**: The rear gate. That camera's broken. I put off reporting it. If people start asking, I thought… it'd all come back on me.

**VN_B03 林澄**：我弟在哪儿，你知道吗？

**EN**: Do you know where my brother is?

**VN_B04 周师傅**：不知道。这个我真不知道。

**EN**: No. I really don't.

[林澄把笔放回他面前。 / Cheng sets the pen in front of him.]

**VN_B05 林澄**：那把你知道的写下来。只写你知道的。

**EN**: Then write down what you do know. Just that.

**VN_B06 周师傅**：好。我写。我带你去值班室。

**EN**: All right. I'll write it down. I'll take you to the duty office.

[他写下设备故障说明，签名，交给林澄；带她过门。 / He writes a statement about the faulty camera, signs it, and hands it to Cheng. He walks her through the gate.]

出口原子提交：`knows_camera_fault=true, fault_record=SIGNED_NOTE, guard_help=true, scene_done=true`。即时获得签名说明与陪同；没有照片，也没有弟弟行踪。下一节点同为 `DUTY_OFFICE`。

## 后续回声：值班室门前 / Echo at the duty office

进入条件 `scene_done=true`，没有第二个玩家选择。

- 若 `PHOTO`：**VN_EA 林澄**：“照片在这里。请把报修原件也留好。” / “Here's the photo. Please keep the original repair report too.” [她独自敲门；任务指引为“向值班教师出示照片”。门卫不代她解释。]
- 若 `SIGNED_NOTE`：**VN_EB 周师傅**：“设备的事我说明。你先说你弟没回家。” / “I'll explain the camera. You tell them your brother hasn't come home.” [他站到门边；任务指引为“向值班教师出示签名说明”。]

回声播放后 `followup_seen=true`。两路都只申请核查与寻人协助；不推断绑架或犯罪者。场景到此结束。

## 重读、恢复与纸面复盘

历史记录按稳定 ID 显示已读中英台词，重读无状态写入。章节回放使用入口状态的沙盒副本，A/B 不会把照片或信任带回主存档；返回时丢弃副本。真正改选必须读选择前存档，并覆盖原分支及其后续记录。

存档保存当前节点、下一句 ID、分支枚举与结果。结果块原子提交，重复加载出口不得重复发道具。跳过台词仍执行本分支结果，停在未选选择；点击“暂离”保存并回菜单。无输入时不计时、不自动选择、不锁死世界；重新进入回原选择，主动退出则清除临时演出、保留检查点。

纸面走通：入口→A→PHOTO→EA；入口→B→SIGNED_NOTE→EB。A 无签名说明，故 EA 不要求它；B 无照片，故 EB 不要求它。两路姐姐只在故障揭露后知道录像坏了，门卫始终未知失踪原因。已做文本与状态复核；未进行母语编辑、真人朗读或引擎运行，情绪效果仍需试玩验证。