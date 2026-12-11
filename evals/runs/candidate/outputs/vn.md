# 《后门的空白》：可玩双语场景

本场原创提案。玩家扮演姐姐林岚；她入场只知道弟弟昨夜没回家。门卫老周知道后门录像坏了，为免追究失职而遮掩；他不知道弟弟下落。玩法假设：让玩家在保住合作与留下可追责记录之间取舍，观察一次隐瞒怎样改变查找路径。

林岚短句、追问具体事实，不先说客套话；老周爱用“按规定”、被动句，手总压住值班簿。雨夜门卫室；触发 `SC_GATE`：首次与老周交谈。以下每行 `ZH / EN` 共用稳定键，切换语言不改变进度。

| 键／说话者 | 中文 / English |
|---|---|
| G01 林岚 | 我弟弟没回家。让我看昨晚的录像。 / My brother didn't come home. Let me see last night's footage. |
| G02 老周 | 按规定，要先登记。姓名，来访事由。 / Procedure first. Name and reason for visit. |
| G03 林岚 | 找人。这个理由够不够？ / I'm looking for someone. Is that a reason? |
| G04 动作 | 他把簿子往灯下挪，盖住底下一张折纸。 / He slides the log under the lamp, covering a folded slip. |
| G05 老周 | 录像这事，得等负责人。 / The footage will have to wait for the supervisor. |
| G06 林岚 | 你刚才看的是那张纸。不是电话。 / You looked at that paper. Not the phone. |

此处暂停，无倒计时；屏幕保留两项选择及代价提示。

**A `CHOICE_PRIVATE`：先听他说，不公开姓名。 / Hear him out. Keep his name out of it.** 提示：获得合作，但暂时没有正式回执。

| 键／说话者 | 中文 / English |
|---|---|
| A01 林岚 | 我先不写你的名字。把纸拿出来。 / I'll leave your name out for now. Show me the paper. |
| A02 老周 | 后门的，报修单。昨晚就没录上。别说成我看见了什么。 / Repair slip. Rear camera. It wasn't recording last night. Don't say I saw anything. |
| A03 林岚 | 我问的是录像。你没看见，就只说没看见。 / I asked about the footage. If you saw nothing, say that. |

老周递出报修单供拍照：即时获知录像故障、得到报修编号；退出状态 `route=private, camera_fault_known=true, repair_id=true, complaint=false`。下一场他主动开维修柜，提供报修签收时间；仍不能证明弟弟走过后门。代价是调查簿不留下门卫签字证言。

**B `CHOICE_RECORD`：要求正式登记拒绝提供录像。 / Put the refusal on record.** 提示：取得回执，门卫停止私下协助。

| 键／说话者 | 中文 / English |
|---|---|
| B01 林岚 | 写下来：家属申请查看，值班员未提供。给我回执。 / Write it down: family requested access; footage was not provided. I want a receipt. |
| B02 老周 | ……不是不提供。后门设备坏了。这里签字。 / …It isn't being withheld. The rear camera failed. Sign here. |
| B03 林岚 | 故障时间也写。空着的地方，划掉。 / Add when it failed. Cross out the blank spaces. |

即时取得故障登记回执；`route=record, camera_fault_known=true, repair_id=false, complaint=true`。下一场老周说“走办公室”，不开放维修柜；玩家凭回执向办公室取得同一报修编号，多一次交涉，无永久卡关。

共同出口：林岚把照片或回执收入手机：“没有录像，不等于没有别的记录。 / No footage doesn't mean no other records.”任务栏更新“核对后门维修记录”。没有人推断失踪原因。

状态由剧情存档持有；`route` 初始 `unset`，只能二选一，提交选择与道具写入一次性事务。历史记录可从 G01 重读已见文字，隐藏未选分支，不改 flag。想体验另一条路线须载入选择前自动存档，恢复该快照全部变量；通关后的分支回放使用沙盒，不写主存档。

纸面核对覆盖两条出口及补偿路线；尚未做人类盲辨声线、英文母语审校与引擎验证。验收可失败项：任何路线若让角色宣称知道弟弟去向、重读发放第二份道具，或 B 路无法取得报修编号，即退回修订。
