# 舱外维修：8句中英对白与分支状态

情境提案：燃料异常已被探测，但泄漏源尚未定位；维修员和AI都不能宣称知道哪条管路坏了。引擎、平台未定。维修员口语短、用手边动作说话，紧张时开一点干涩玩笑；AI使用完整条件句，区分检测与推断，不用人类恐惧作修辞。`{pilot}` 是驾驶员显示名，不等于维修员名。

## 正文

共8条配对对白：01—04为共同段，选A后播05—06，选B后播07—08。每次实际流程播放6句，8句是全分支作者覆盖量。两按钮另列，不充当额外对白。

|稳定Key|说话者/条件|中文|English|
|---|---|---|---|
|repair.01|维修员/共同|{pilot}，先别点火。我可不想连着扳手一起飞。|{pilot}, hold ignition. I'd rather not take this wrench for a spacewalk.|
|repair.02|AI/共同|点火已锁定。燃料读数异常；泄漏源尚未确认。|Ignition is locked. Fuel readings are abnormal. The leak source remains unconfirmed.|
|repair.03|维修员/共同|手套上没油，眼睛也没看见。别替我把“没找到”填成“没有”。|Nothing on my gloves. Nothing I can see. Don't log “not found” as “no leak.”|
|repair.04|AI/共同|已记录为未定位。当前供氧估算剩余{minutes}分钟；请在切断燃料和继续排查之间选择。|Logged as unlocated. Estimated oxygen time remaining, in minutes: {minutes}. Choose fuel isolation or continued inspection.|
|repair.05|维修员/A|切断。主推进器停着，总比我倒着好。返航那笔账，回来再算。|Cut it off. Better a dead main engine than a dead mechanic. We'll sort out the trip home when I'm back.|
|repair.06|AI/A|燃料总阀已关闭，主推进器锁定。泄漏源仍未知。请返回气闸；返航需要拖援。|The main fuel valve is closed. Main propulsion is locked. The leak source is still unknown. Return to the airlock. The journey home will require a tow.|
|repair.07|维修员/B|我再查一段。别替我打勾；到了氧气保留线，就叫我回去。|I'll check one more section. Don't mark it done for me. Call me back at the oxygen reserve.|
|repair.08|AI/B|继续排查已登记，主推进器保持锁定。{pilot}，拖援信标延后发送；达到供氧保留线将强制召回维修员。|Continued inspection is logged. Main propulsion remains locked. {pilot}, the tow beacon is delayed. The mechanic will be recalled at the oxygen reserve.|

03的“没油”仅描述手套，不能当成检测结论。05是维修员的风险比喻，不是AI死亡判定；06明确关阀并不等于确认或修复泄漏源。08未承诺必能找到源。

## 选择与状态契约

入场：`leak_detected=true; source=UNKNOWN; fuel_valve=OPEN; ignition=LOCKED; path=NONE; beacon=NOT_SENT; repair_complete=false`。AI有总阀及召回控制权限；这项权限为本场景提案，须项目批准后才能成为世界规则。

|Key|中文按钮|English label|即时与后续代价|
|---|---|---|---|
|choice.isolate|关闭总阀，立即求援〔失去主推进〕|Close the main valve and call for a tow [Lose main propulsion]|原子提交`path=ISOLATE; fuel_valve=CLOSED; propulsion=UNAVAILABLE; beacon=SENT; recall=ACTIVE`，播05—06。后续进入气闸等待拖援；不得再出现靠主推进返航选项|
|choice.inspect|继续排查，延后求援〔消耗供氧余量〕|Continue inspection and delay the tow request [Spend oxygen reserve]|提交`path=INSPECT; beacon=DELAYED; recall=ARMED`，播07—08。氧气余量继续下降，返航等待更晚开始；不能同时拿到立即求援的时间优势|

无论选择何项，`source`仍为`UNKNOWN`，`repair_complete=false`，主推进均不能点火。B只保留未排除故障前的检查机会，不解锁危险推进。后续检查成功必须由独立检测事件写入来源，本对白不凭空发放“修好了”。

B在本场景中不增加额外选项：到达供氧保留线，或玩家主动离开维修交互时，关闭总阀、发送尚未发送的信标、召回；取消未执行扫描并进入 `RETURN_TO_AIRLOCK`。A直接走同一返回状态。到气闸后由自动回收装置收回维修员，转为稳定等待拖援；不要求玩家一直在线操作才能结束挂起效果。信标幂等，只发送一次。保留线和回收耗氧须由项目氧气模型提供；当前不填虚构平衡值。

选项前无输入时，达到保留线默认执行A并显示系统原因“供氧保留线已到，执行预先声明的应急隔离”；按钮出现时同时展示此规则。暂停菜单冻结物理时间；读档恢复剩余氧气、阶段和同一信标状态，不重置余量。若项目尚无氧气模型，纸面原型用“到保留线”事件卡推进，不能声称真实分钟倒计时已实现。

## 占位符与术语边界

|项|数据与排版规则|两语对应|
|---|---|---|
|`{pilot}`|非空、已清理控制符的纯文本显示名；运行时只插值一次，不把名字当模板再解析。超长名换行；不截断存储值|01、08两语各出现一次，位置可移动，拼写不变|
|`{minutes}`|非负整数，是氧气模型给出的保守估算分钟值；0显示“0”，不改成“安全”或自动加时。没有值时阻止本段进入，先修数据|04两语各一次；英语用“in minutes: 数值”避开单复数歧义，不让调用者传“1 minutes”之类完整短语|
|燃料总阀|main fuel valve|关闭总阀不代表定位泄漏|
|供氧保留线|oxygen reserve|触发强制返舱的安全边界，不译成“剩余时间耗尽”|
|拖援|tow / tow request|不是修理已完成，也不是立即抵达|

## 审校记录

已做作者文本层面的两轮检查：先核机械事实，再调整英语声线。04把倒计时写成估算；06保留拖援成本；08保留延后发送和强制召回，两语选择没有“中文付代价、英文免费”的差异。英语让维修员使用缩约与具体物件，让AI用条件和状态陈述；对03的检测范围和05的夸张语气进行了语义对照。表内8个对白Key唯一，CN/EN一一对应；占位符位置人工逐行核对一致。此为人工逐行文本核对，不是已运行的自动化检查。

纸面回放A：隔离→信标一次→主推进不可用→返回；B：排查未成功→保留线→隔离→信标一次→返回；选项前无人输入→预告的应急A；重载B不恢复供氧、不重复信标。发现任一路写出“已知泄漏源”或B保留了立即求援优势，即判失败。

尚缺合格英语母语编辑、演员朗读、无标签辨声、字体/字幕字宽、目标UI插值和引擎内氧气/存档验证。没有冒充母语审校或实机测试；8句样本也不足以证明全作角色声线稳定。
