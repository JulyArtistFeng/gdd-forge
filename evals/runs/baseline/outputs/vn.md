# 《关门之后》：门卫室可玩场景

以下为原创场景提案，范围是一场争执及两条后续回声。用户事实锁定：姐姐只知弟弟未归；门卫知道后门录像损坏，隐瞒这一证据，不知道失踪真相。任何分支都不能把故障当成绑架证据。

姐姐林岑短句、具体称呼，紧张时重复问题，不作侦探式断言；门卫老周用“登记、手续”回避，句子常中断，手始终压着抽屉。其隐瞒动机提案：怕因未及时报修受处分。目标是让玩家在正式留痕与争取合作之间选择。

## 场景正文／SC_GATE_01

【夜，门卫室。雨点敲着铁窗。柜内一台监视器亮着，屏幕内容不向玩家展示。】

**G01 林岑：**“我弟弟没回家。先别关门。”  
“My brother hasn't come home. Please leave the gate open.”

**G02 老周：**“找学生得先登记。姓名、班级。一样一样来。”  
“Missing student enquiries go in the log. Name, class. One thing at a time.”

**G03 林岑：**“林澈，二班。登记完，你能让我看今天的录像吗？”  
“Lin Che. Class Two. Once I've signed, can I see today's footage?”

**G04 老周：**“录像有手续。我这儿不能随便——你先填。”  
“There are procedures for that. I can't just—fill this in first.”

【他将表格推来，另一只手抵住抽屉。林岑没有伸手去抢。显示两个选项；无计时压力。】

### A／CHOICE_FORMAL：要求留下书面答复

选项：“请写明为什么不能看；我带去报案。”  
“Put the reason in writing. I'll take it to the police.”

**A01 林岑：**“你不必替我找人。把你知道的写下来。”  
“You don't have to find him for me. Just write down what you know.”

**A02 老周：**“后门那台坏了。不是我说不给你看，是没录上。我……早该报修。”  
“The back-gate camera's broken. I'm not refusing. It didn't record. I should've reported it sooner.”

【他写下故障说明并签名，拒绝继续私下交谈。获得“签字说明”；不获得弟弟出入信息。】

### B／CHOICE_COOPERATE：给他解释的余地

选项：“我先填表。你能陪我去后门看看吗？”  
“I'll fill it in. Will you come with me to the back gate?”

**B01 老周：**“后门……没录像。机器坏了。我一直没报。”  
“There's no footage from there. The camera's broken. I never reported it.”

**B02 林岑：**“这件事我会如实说。现在，你带路。”  
“I'll have to tell them that. For now, show me the way.”

【他拿起钥匙。获得陪同查看通行路线的机会；没有签字材料。】

## 状态与后续

初始 `scene_done=false; camera_known=false; route=NONE`。选择提交后原子写入 `camera_known=true; scene_done=true`；A写`route=FORMAL; signed_note=true; escort=false`，B写`route=COOPERATE; signed_note=false; escort=true`。两路互斥，故障事实相同。

下一场A由接案人员引用签字说明，安排正式取证；门卫只答程序问题。B由门卫陪行，指出路线分岔，玩家仍需核实弟弟是否走过；之后可正式补录故障，不能因未选A锁死主线。共同任务日志：“录像存在缺口；去核对放学后的目击信息。”

重读从选择前快照开始，清除本场及后续派生状态；历史界面只读，不把另一条线所得信息写进角色知识。跳过对白仍停在选择，提交后展示任务日志。中文、英文与两分支已覆盖；尚未做母语审校、真人朗读或引擎验证，不能称为整部剧本完成。
