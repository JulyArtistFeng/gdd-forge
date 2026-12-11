# 《后门没有画面》 / No Picture at the Back Gate

交付范围：一段可玩的悬疑视觉小说场景、两个互斥分支及各自的后续回声；中英文本均已写出。不是完整游戏剧本。题面事实为正典；人名、报修单和次日回访为本稿新增设定。引擎与发布平台未决定，无实现交付。

体验假设：玩家在着急寻找亲人的压力下，选择怎样迫使一个自保的人交出可核查的信息；取得同一核心事实的方式会改变此人此后愿意承担的责任。

## 角色与知识边界

| 角色 | 声线和动作 | 进入场景时知道 | 不知道／不会说 |
|---|---|---|---|
| 林乔，失踪学生林澈的姐姐；玩家控制 | 短句，反复把抽象手续拉回“今晚”“回家”；愤怒时更具体，不讲漂亮道理；指尖一直扣着手机壳 | 弟弟今晚没回家；目前联系不上他 | 不知道弟弟是否走过后门，不知道摄像头故障，更不知道失踪原因。不会凭空指认嫌疑人 |
| 周师傅，学校门卫 | 先说规程和时间，句子有停顿；习惯用“这边”“按规定”回避主体；被逼急才说“我” | 后门摄像头在放学前已经坏了；自己收到报修回执却没有主动告知来询问的姐姐 | 不知道林澈去了哪里，不知道失踪真相；不能把“没有录像”说成“没有经过” |

稳定术语：后门摄像头 / back-gate camera；报修回执 / repair ticket；值班记录 / duty log。中文“周师傅”在英文台词称 Mr. Zhou；英文语气通过措辞保留职业距离，不逐字翻译“师傅”。

## 状态与操作

场景 `VN_GATE_01`。初次进入：`route=NONE`、`camera_fault_known=false`、`ticket_photo=false`、`duty_note=false`、`guard_stance=EVASIVE`、`followup_seen=false`。`missing_cause=UNKNOWN` 在本段所有路径保持不变。

玩家按键推进文本，在 `V07` 只能选 A 或 B。选择时原子写入 `route`，随后播放该分支；重新点选被锁定。A/B 不计善恶分。局内存档保存当前行与上述状态；读档不重发物品。字幕跳过仍在选项处停止，不能跳过选择。

## 共同开场：V01—V07

**V01｜演出 / Direction**

玻璃窗只开了手掌宽。风把校门旁的塑料横幅吹得一下下拍墙。周师傅用一只搪瓷杯压住一张对折的纸。

The booth window is open a hand's width. A plastic banner slaps against the wall beside the school gate. Mr. Zhou sets an enamel mug on a folded sheet of paper.

**V02｜林乔 / Qiao**

“我弟弟还没回家。林澈。你说查一下，我在这儿等了多久了？”

“My brother hasn't come home. Lin Che. You said you'd check. How much longer do I have to stand here?”

**V03｜周师傅 / Mr. Zhou**

“我查的是正门。这边放学人多，没登记名字。你先留个电话。”

“I've checked the front gate. Lot of students at dismissal. We don't take names. Leave a number first.”

**V04｜林乔 / Qiao**

“电话我留过了。还有别的门吗？”

“I already did. Is there another gate?”

**V05｜周师傅 / Mr. Zhou**

“后面有个小门。那个……按规定，这个点不能带外人进去。”

“A small one at the back. But, well… regulations say I can't let visitors in this late.”

**V06｜演出 / Direction**

他没有看钥匙，反而把杯子往纸中央推了推。林乔把手机屏幕按亮，又按灭。

He doesn't look at his keys. He slides the mug farther onto the paper instead. Qiao wakes her phone screen, then turns it off.

**V07｜选择 / Choice**

| 路径 | 玩家实际选项（中 / 英） | 选择后立即写入 |
|---|---|---|
| A | “把值班记录拿出来。我等你写清楚。” / “Get the duty log. I'll wait while you put this in writing.” | `route=A` |
| B | “先别让我进去。杯子下面是什么？” / “Don't let me in yet. What's under the mug?” | `route=B` |

两项选择都没有宣称弟弟去过后门；纸张仅是可见异常，不被旁白直接判定为罪证。

## A：让隐瞒留下记录

**A01｜周师傅 / Mr. Zhou**

“记录不是随便给人翻的。”

“The log isn't for visitors to browse.”

**A02｜林乔 / Qiao**

“那你写。我弟弟没回家，我来问；你查了哪扇门，没查哪扇门。写今天的日期。”

“Then you write it. My brother hasn't come home. I asked for help. Write down which gate you checked and which you didn't. Put today's date on it.”

**A03｜演出 / Direction**

周师傅拉出登记簿。笔尖停在日期后面，纸上洇开一个黑点。

Mr. Zhou pulls out the duty log. His pen stops after the date. A black spot spreads into the paper.

**A04｜周师傅 / Mr. Zhou**

“后门……没法查。摄像头放学前就坏了。我报过修。”

“The back gate… I can't check it. The camera broke before dismissal. I reported it.”

**A05｜林乔 / Qiao**

“你刚才可以先说这个。请写上：没有画面，不能说明他没走过。”

“You could've said that first. Write this down: no footage doesn't mean he didn't use that gate.”

**A06｜周师傅 / Mr. Zhou**

“我没说他没走过。……行，这句也写。”

“I didn't say he hadn't. …All right. I'll write that too.”

**A07｜演出 / Direction**

他写下故障和报修编号，签名，把簿子转向窗口。林乔拍下这一页。他在她按快门前收回了那张对折的纸。

He records the fault and the repair reference, signs the entry, and turns the log toward the window. Qiao photographs the page. Before she takes the picture, he pockets the folded paper.

即时结果：设置 `camera_fault_known=true`、`duty_note=true`、`guard_stance=FORMAL`。照片含故障、编号和门卫签名；没有报修回执原件或照片。林乔知道摄像头故障，仍不知道弟弟行踪。

**A08｜林乔 / Qiao**

“这张我留着。明天我还来，接班的人也要知道。”

“I'm keeping this. I'll be back tomorrow. Whoever takes over needs to know too.”

转 `EXIT`。

## B：从杯子下面取证

**B01｜周师傅 / Mr. Zhou**

“报修回执。跟你弟弟——我不是说他。是机器的事。”

“A repair ticket. It's nothing to do with your brother—I'm not saying I know that. It's the camera.”

**B02｜林乔 / Qiao**

“哪台？”

“Which camera?”

**B03｜周师傅 / Mr. Zhou**

“后门那台。放学前就黑了。没拍着，不等于他没从那儿走。我不知道。”

“The one at the back gate. Went black before dismissal. No picture doesn't mean he didn't go that way. I don't know.”

**B04｜林乔 / Qiao**

“我也不知道。我现在只有一个没回家的弟弟。把它展开，让我拍一张。”

“Neither do I. All I've got is a brother who hasn't come home. Open it. Let me take a picture.”

**B05｜周师傅 / Mr. Zhou**

“你别拿这个说我看见了什么。我什么也没看见。”

“Don't use it to say I saw something. I didn't see anything.”

**B06｜林乔 / Qiao**

“那就别替空白下结论。把杯子拿开。”

“Then don't tell me what a blank screen means. Move the mug.”

**B07｜演出 / Direction**

周师傅端起杯子。回执边缘有一道湿圈，故障时间和编号还清楚。林乔拍完，把纸推回去。他没有收，先把它擦干了。

Mr. Zhou lifts the mug. A wet ring stains the ticket's edge; the fault time and reference are still legible. Qiao takes a photograph and slides the paper back. He doesn't put it away. First, he dries it.

即时结果：设置 `camera_fault_known=true`、`ticket_photo=true`、`guard_stance=CAUTIOUS`。照片只证明已有报修记录，不证明失踪原因；没有门卫签名的询问记录。

**B08｜周师傅 / Mr. Zhou**

“明天换班前，你再来。我把这张放进交接夹。省得他们又让你等。”

“Come back before the shift changes tomorrow. I'll put this in the handover folder. So they don't leave you waiting again.”

转 `EXIT`。

## EXIT：共同出口与后续回声

**X01｜演出 / Direction**

校舍里有一盏灯灭了。林乔走下台阶，把刚拍的照片放大；照片里没有弟弟。

A light goes out in the school building. Qiao steps off the booth's stairs and enlarges the photograph she has just taken. Her brother isn't in it.

任务摘要同步显示（两语同义）：**已知后门录像缺失；林澈是否经过仍未确认。保留照片，次日换班前回访。 / The back-gate footage is unavailable. Whether Che used the gate remains unknown. Keep the photograph and return before tomorrow's shift change.**

触发后续场景 `VN_GATE_02`：完成 `VN_GATE_01` 后，选择“次日回访”。这是叙事转场，不要求玩家真实等待。每个分支只播放自己的一组，随后设置 `followup_seen=true`。

**XA01｜仅 route=A：周师傅 / Only route=A: Mr. Zhou**

“你拍的那页，我留了交接副本。今天按记录答。其他的，我没法替谁保证。”

“I left a handover copy of the page you photographed. Today we go by the record. Beyond that, I can't vouch for anyone.”

**XA02｜林乔 / Qiao**

“好。先核对编号。”

“Fine. Start with the reference.”

后续成本与收益：接班门卫可核对签名记录，正式核查入口 `official_record_check=true`；周师傅只答书面问题，不能调用 B 的私人协助台词。

**XB01｜仅 route=B：周师傅 / Only route=B: Mr. Zhou**

“回执在夹子第一页。我留到你来。你要核对报修时间，我可以陪你去值班办公室。”

“The ticket's at the front of the folder. I waited for you. If you want to check when the fault was reported, I can go with you to the duty office.”

**XB02｜林乔 / Qiao**

“现在就去。你不用替我猜，你把知道的说清楚。”

“Let's go now. I don't need guesses. Just tell me what you know.”

后续成本与收益：解锁 `guard_accompaniment=true`；由于没有签名询问记录，仍需在办公室补录才获得 `official_record_check`。陪同不是失踪线索，不让门卫突然知道真相。

## 重读、恢复与分支核对

| 实际入口 | 可达内容／携带物 | 后续需要的依据 | 结果 |
|---|---|---|---|
| 新周目 → A | A01—A08；值班页照片 | XA01 只引用值班页 | 可达，无需回执照片 |
| 新周目 → B | B01—B08；回执照片 | XB01 只引用回执 | 可达，无需值班签名 |
| 已完成 → 回看开场 | 文本只读，不修改主存档 | 回看停在 V07，可选“查看另一分支” | 在独立预览状态播放，明确标“回看”；不得把另一物品带回主线 |
| 已完成 → 重玩本段 | 从场景入口新建分支存档，先清空本段及其后续旗标 | 次日回声重新按新 route 生成 | 旧存档保留，不叠加两个结果 |
| 读档在选择后／照片后 | 恢复行号与完整状态 | 获取动作为幂等设置 true | 不重复发放、不会二次选路 |
| 跳读至出口 | 先完成一个选择，再跳过文字 | 摘要写出故障与未知行踪 | 不因跳读获得额外知识 |

不变量：`duty_note XOR ticket_photo=true` 在本段正常完成后成立；`route=A` 不拥有 B 的协助，`route=B` 不拥有 A 的签名；任何路径都不产生“弟弟从后门离开”事实。

核验记录：已做文本级双路径逐行走查、人物知识核对、稳定行号与中英成本／后果对照；两条路都取得核心事实且后续各有一处明确回声。英文进行了措辞与语域自审，未进行独立母语编辑、真人朗读或引擎内测试，不能据此宣称语言或可玩性已获人测验证。

来源与会话范围：依据本次指定 `prompts/vn.txt`、GDD Forge v5.7.0 `SKILL.md`，选择性读取参考 49、50 后原创生成。未读取评分资料、其他成品或其他运行；仅交付本文件，无游戏实现。
