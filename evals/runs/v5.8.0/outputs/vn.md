# 《后门无影 / No Footage》可玩场景

交付范围：一场完整双语分支场景及同一晚的后续回声；不宣称失踪案已经解决。引擎与平台未定。以下校名、人名、时间和报修单均为本场景原创提案；既定事实只有：姐姐知道弟弟没回家，门卫知道后门录像损坏，双方都不知道失踪真相。

## 声线与知识边界

|角色|说话方式|入场知道什么|不会说什么|
|---|---|---|---|
|姐姐许澄 / Cheng Xu|短句，追问具体人和动作；焦急时重复问题中的一个词，不讲漂亮道理|弟弟许禾放学后没回家；不知道他走哪扇门|不能断言弟弟出过后门或门卫见过弟弟|
|门卫老杜 / Mr. Du|先讲流程、使用“登记”“交班”；被逼到实处会停顿、改口|后门录像已坏；报修单压在值班簿下，尚未交上去；不知道许禾去了哪里|不能确认失踪真相，不能声称录像记录了许禾|

报修单是设备故障及隐瞒故障的证据，不是绑架、遇害或离校路线的证据。人物只能在读到、听到相应台词后获得新知识。

## 入场、交互与状态

玩家扮演许澄。初始 `scene=GATE_ENTRY; route=NONE; camera_known=false; report_copy=false; witnessed_statement=false; next_step=false`。包里只有手机，没有录像、钥匙或弟弟的留言。逐条推进对白，到 C01 只选 A 或 B，随后合流到走廊场景并结束。选项明示关系和证据代价；不计“好感分”。

所有 flag 由故事状态持有，选项提交和后果文本一起保存；不得只保存其一。`route` 是互斥枚举；重载不重发证据。任何路线都不把 `missing_truth` 从 `UNKNOWN` 改掉。

## 正文：校门值班室 / School gate office

|Key|角色/演出|中文|English|
|---|---|---|---|
|G01|演出|值班室的窗只开了一条缝。许澄把手机贴在玻璃上，屏幕停着六个未接电话。|The office window is open a crack. Cheng holds her phone against the glass. Six unanswered calls fill the screen.|
|G02|许澄|许禾。二年三班。他没回家。|He Xu. Class Three, second year. He hasn't come home.|
|G03|老杜|找学生先登记。姓名、电话，写这儿。|Fill this in first. Name and phone number. Here.|
|G04|许澄|我写。你先告诉我，他走的时候，你在不在？|I will. Tell me this first: were you here when he left?|
|G05|老杜|正门一直有人。后门……那边是锁着的。|Someone's always on the front gate. The back gate… that's kept locked.|
|G06|许澄|“锁着的”不是“看见了”。后门的录像，能查吗？|“Kept locked” isn't “I saw him.” Can we check the back-gate footage?|
|G07|演出|老杜把值班簿往自己面前挪。簿子下露出一角粉色纸。|Du pulls the duty log closer. A corner of pink paper shows beneath it.|
|G08|老杜|得找管设备的。现在下班了。|You need the equipment office for that. They've gone home.|
|G09|许澄|那你给他打电话。我在这里等。|Then call them. I'll wait here.|
|G10|演出|老杜拿起座机，又放下。窗缝里传出纸页被指甲刮过的声音。|Du lifts the receiver, then sets it down. A fingernail scrapes paper behind the window.|
|G11|老杜|不是人下班的事。后门那台，坏了。|It's not because they've gone home. The back-gate camera's broken.|
|G12|许澄|什么时候坏的？|Since when?|
|G13|老杜|昨天早班发现的。报修单在这儿……没交。今天交班又忘了。|Found it on the early shift yesterday. The repair slip's here… I didn't hand it in. Forgot again at handover today.|
|G14|许澄|所以你不知道他有没有从后门出去。|So you don't know whether he used the back gate.|
|G15|老杜|不知道。我也没见着他。这个，我不能给你写成见着了。|I don't know. I didn't see him either. I can't put down that I did.|

G11 播完设置 `camera_known=true`；G13 播完设置 `report_known=true`。G15 后显示 C01；两项都不承诺找回许禾。

### C01：一次选择 / One decision

|选项|中文按钮与代价提示|English button and cost|提交效果|
|---|---|---|---|
|A|把报修单给我拍下。先一起把时间写清。〔保留合作；故障记录暂不向旁人公开〕|Let me photograph the slip. We'll write down the times together. [Keep his cooperation; don't make the fault public yet.]|`route=COOPERATE`；进入 A01|
|B|把窗打开。当着老师再说一遍。〔留下见证；门卫不再私下协助〕|Open the window. Say that again with a teacher here. [Get a witness; lose his private help.]|`route=WITNESS`；进入 B01|

### A：留下原始记录 / Preserve the original record

|Key|角色/演出|中文|English|
|---|---|---|---|
|A01|老杜|别把我名字裁掉。是我没交，就写我没交。|Don't crop my name out. I didn't hand it in. Put that down.|
|A02|演出|他把报修单贴到玻璃上。照片里保留了日期、故障栏和签名，纸上没有任何学生的名字。|He holds the slip against the glass. Cheng photographs the date, fault description and signature. No student is named on it.|
|A03|许澄|照片只说明录像坏了。我找的是我弟弟，不是替一段空录像编故事。|This only shows the camera was broken. I'm looking for my brother. I'm not making up what a blank recording would show.|
|A04|老杜|我给值班老师打。你别再往没人的地方跑。来电话，就坐这儿接。|I'll call the duty teacher. Don't go looking in empty places on your own. Stay here if someone calls.|
|A05|演出|他拨通电话，只说设备坏了、有人找孩子，请老师来接待。许澄把照片的发送界面关掉。|He calls: a faulty camera, a missing student, a request for the duty teacher. Cheng closes the photo's sharing screen.|

A02 设置 `report_copy=true`；A05 设置 `teacher_notified=true; next_step=true`。此路线不产生见证陈述，不宣称姐姐永不公开照片；本场景只是暂不公开。

### B：把话放到明处 / Put it on record

|Key|角色/演出|中文|English|
|---|---|---|---|
|B01|老杜|你非得让整个走廊都听见？|Do you need the whole corridor to hear?|
|B02|许澄|我需要明天有人记得，今晚你说了什么。|I need someone to remember tomorrow what you said tonight.|
|B03|演出|值班老师听到争执走来。老杜没有拿出纸，只把窗推开。|The duty teacher comes over at the raised voices. Du keeps the slip inside and pushes the window open.|
|B04|老杜|后门录像坏了。昨天发现的。我没有把报修单交上去。我没见到许禾，不能证明他走了哪边。|The back-gate camera is broken. Found it yesterday. I didn't hand in the repair slip. I didn't see He Xu. I can't say which way he went.|
|B05|演出|老师把这四句话记进接待记录，读回给两人听。许澄拍下这一页；老杜收起值班簿。|The teacher records those four statements and reads them back. Cheng photographs the page. Du shuts the duty log.|
|B06|老杜|接下来找老师。我只在正式记录里回答。|Speak to the teacher from here. I'll answer through the official record.|

B05 设置 `witnessed_statement=true; teacher_notified=true; next_step=true`。所得是老师见证的陈述照片，不是报修单照片；不得显示 `report_copy` 图标。

## 同晚回声：办公室走廊 / Echo: the office corridor

两条路线都由老师接待，因此主线继续不依赖 A 的纸本或 B 的特定证人。老师只做协调，不知道许禾去了哪里。

|Key/条件|角色|中文|English|
|---|---|---|---|
|E01/共同|老师|先联系家里，确认有没有新消息。我陪你把最后能确认的时间列出来。|First, check whether anyone at home has heard from him. I'll help you list the last times anyone can confirm.|
|EA1/A|老杜，隔门递来充电器|这根线接得上。照片原件留着。要核报修时间，我在这儿。|This cable should fit. Keep the original photo. If they need the repair time checked, I'm here.|
|EA2/A|许澄|我会核。也会把“没见到”原样写上。|I will. And I'll keep “didn't see him” in the record.|
|EB1/B|演出|老师把接待记录编号发到许澄手机上。老杜隔着玻璃，指向老师手里的记录，不再开窗。|The teacher sends Cheng the reception record number. Behind the glass, Du points to the teacher's copy and leaves the window shut.|
|EB2/B|许澄|编号我收到了。下一次，就不用从“先登记”开始了。|I've got the record number. Next time we won't have to start with the form.|
|E02/共同|演出|许澄点开家里的号码。屏幕上的最后任务是：联系家人，与老师核实最后可确认的时间。没有新的去向被标上地图。|Cheng opens her family's number. The remaining task reads: contact home; confirm the last known times with the teacher. No new destination appears on the map.|

E02 后 `scene=GATE_DONE`，清除临时选择界面；下一场接收 `route` 与对应证据类型。后续只可引用双方共同知道的录像故障，除非先展示本路线特有证据。

## 重读、跳过与验收

日志从 G01 起可重读，显示当次已发生的 A 或 B；未选路线不混进人物记忆。标题页“重演本场景”从初始快照新建临时槽，可走另一项，结束后显示其回声；退出重演丢弃临时槽，不覆盖正式进度。重读纯文本，不再次触发 flag 或奖励。

快进只跳演出等待，不跨过 C01；提交后仍运行本路线状态写入，再到 E01。关闭游戏在最后完整行存档；若 C01 尚未提交，重载回 C01。无输入没有世界内倒计时，也没有自动替玩家选 A/B：默认闲置 90 秒 `[PH，秒；防无人看管时持续推进，需可访问性测试调整]` 后撤销临时选项焦点并保存到 `SUSPENDED_AT_C01`，回标题；恢复重新打开 C01，无证据、关系代价或后续任务被提前发放。辅助设置可关闭闲置退出；此时是稳定暂停状态，没有待执行世界事件。

|纸面回放|实际获得|回声与结果|
|---|---|---|
|初始→G15→A→E|报修单照片；合作保留；无见证陈述|EA；老师接待；真相仍未知|
|初始→G15→B→E|见证记录照片；无报修单照片；私下帮助关闭|EB；老师接待；真相仍未知|
|初始→C01→闲置→恢复→B|闲置期间零证据、零路线承诺；恢复后走 B|只产生一次 B 后果|
|完成 A→日志→重演 B→退出|正式槽仍为 A；日志不重复发证据|正式进度仍只能播放 EA|

已完成：作者层面的知识边界、双语事实与选择成本对照、互斥路线和上述纸面回放。可证伪检查：若 B 后出现报修单照片或 EA、若任何角色宣称看见许禾走后门、若重读重复改状态，则实现失败。尚未完成：真人盲听辨声、母语编辑、配音朗读、UI 字宽和引擎存档实测；以上表格不是运行证据。
