# 《先封哪条管》：8 句中英对话与选择状态

交付是独立太空维修场景，共 8 条稳定对白键，中文、英文各 8 句；选项与 UI 说明不计入对白。题面事实：维修员不知道燃料泄漏源。新增可修改设定：燃料回路分为左舷 A、右舷 B 两支，已有遥测只能确认总压下降，尚不能定位泄漏。引擎与目标平台未决定。

## 声线与知识

维修员“麦”使用短促口语、手上动作和克制的干笑，不用精确数据装作懂了一切；称 AI 为“衡”。衡以完整短句报告观测、置信边界、成本和确认要求，不嘲讽、不以拟人情绪施压。两人都知道总燃料压下降，都不知道具体漏点。维修员的猜测不能升级为事实；AI 不提供虚构的定位结果。

## 实际对白 / Paired dialogue

共同入口 `LOC_FUEL_01`：飞船由自动姿态控制保持稳定，维修员已接上手动隔离面板；切换燃料阀不会立刻中止生命支持。第 6 句后必须由玩家选一项，再播放对应的第 7 或第 8 句。表格有 8 条对白；一次游玩会显示其中 7 条。

| 稳定键 | 说话人／触发 | 中文 | English |
|---|---|---|---|
| FUEL_001 | 麦／共同 | {pilot}，先把转弯的念头放一放，我这儿有根管子在给宇宙加油。 | {pilot}, hold off on that turn; one of these lines is topping up the universe. |
| FUEL_002 | 衡／共同 | 已检测到燃料总压下降，现有遥测无法定位泄漏源。 | Fuel pressure is falling; current telemetry cannot locate the leak. |
| FUEL_003 | 麦／共同 | 知道了，我先不指认凶手——两根管子都长得挺无辜。 | Got it; no accusations yet—both lines look innocent enough. |
| FUEL_004 | 衡／共同 | {pilot}，请选择隔离方案，当前燃料余量可维持巡航 {minutes} 分钟。 | {pilot}, select an isolation plan; current fuel reserves allow {minutes} minutes of cruise. |
| FUEL_005 | 麦／共同 | 先关左边就得锁住侧推，先关右边就得停暖气，这破面板倒挺会挑时候。 | Shut the left line first and we lose lateral thrust; shut the right first and we lose cabin heat—great timing, panel. |
| FUEL_006 | 衡／共同 | 任一方案均只隔离一条支路，压力复测前都不能确认泄漏是否停止。 | Either plan isolates one branch only; neither confirms that the leak has stopped until we retest pressure. |
| FUEL_007 | 麦／仅 A | 左边已关，我把侧推开关扣住了，别拿船去挤泊位。 | Left line closed; I've guarded the lateral-thrust switch, so don't try squeezing into a berth. |
| FUEL_008 | 衡／仅 B | 右侧支路已隔离，舱内供暖暂停，下一步为压力复测。 | Right branch isolated; cabin heating is suspended, and pressure retesting is next. |

英文采取口语改写：`topping up the universe` 保留维修员对浪费燃料的苦笑；`telemetry cannot locate` 保留 AI 的证据限制。`innocent enough` 是玩笑，不表示维修员已排除两管，也不构成新的故障判断。

## 一次有代价的选择

在 FUEL_006 后显示以下互斥选项。显示成本，无隐藏第三选项；不预设哪条回路真的漏。

| 选项键 | 中文 / English | 即时状态变化 | 后续持续后果 |
|---|---|---|---|
| FUEL_CHOICE_A | 隔离左舷 A；失去侧向推力 / Isolate port A; lose lateral thrust | `choice=A`；`valve_A=CLOSED`；`valve_B=OPEN`；`lateral_thrust=DISABLED`；`cabin_heat=ON`；播放 FUEL_007 | 本段出口的“贴近泊位”操作不可用，导航提示先等待拖船或修复推力；压力复测仍必须进行 |
| FUEL_CHOICE_B | 隔离右舷 B；暂停舱内供暖 / Isolate starboard B; suspend cabin heating | `choice=B`；`valve_A=OPEN`；`valve_B=CLOSED`；`lateral_thrust=ENABLED`；`cabin_heat=OFF`；播放 FUEL_008 | 本段出口显示保温任务，人员应转移到保温舱；侧向靠泊可用，压力复测仍必须进行 |

这是同一选择点的两个方案，不是两个先后选择。两支路原本分别兼供侧推和供暖；成本来自关闭相应供给，不因“按下选项”凭空扣资源。供暖暂停不宣称舱温瞬间降到危险值；本短场景不伪设未经验证的致死倒计时。关阀不可直接设置 `leak_fixed=true`。

共同出口 UI：**隔离完成，漏点未确认；执行压力复测。 / Isolation complete; leak source unconfirmed. Run the pressure retest.** 后续回声分别读取侧推与供暖状态；不是只用不同的应答台词伪装后果。

## 数据、占位符与术语约束

初态：两阀 OPEN、侧推 ENABLED、供暖 ON、`choice=NONE`、`source_identified=false`、`pressure_retest=PENDING`。玩家选择和阀门／服务状态一次提交；提交后禁用另一个选项。若执行失败，全部回滚并重显同一选择点；不播放成功台词。选择前读档回到选择前，选择后读档恢复已隔离支路，不重复扣任何资源。对话回看为只读，不控制阀门。

| 项目 | 合约 |
|---|---|
| `{pilot}` | 玩家驾驶员显示名，作为整个呼语插入，不加性别、冠词或所有格；显示名不得为空。禁用富文本解析并按 UI 规则转义，插入值不再次当模板解析 |
| `{minutes}` | 非负整数分钟，代表当前燃料可支持的巡航时间，不是泄漏修好所需时间；本句调用域限定为 2–99，由同一遥测快照提供，且此场景期间固定显示 |
| 数量和复数边界 | 英文当前模板只用于 2–99，故 `minutes` 合法。若遥测为 1，调用方应先走单数模板的待制作键；为 0 或小于 2 时先进入低余量警报，不得向本键塞入 0/1、`01`、`a few` 或已带单位的文本；负数及未知值不显示本场景。扩展单数／未知键尚未在本次 8 句交付范围内完成 |
| 插值顺序 | 先按语言选完整模板，再一次性插入变量；不得把 `minute` 作为另一个拼接键。两语从相同快照读取分钟数，不各自重新取样 |
| 术语 | 左舷 / port；右舷 / starboard；支路 / branch；侧向推力 / lateral thrust；舱内供暖 / cabin heating；压力复测 / pressure retest |
| 演出映射 | 麦的口语“左边／left”按他面对面板的固定朝向指左舷 A；镜头不翻转面板。UI 选项保留“左舷 A／port A”以消除方向误读 |

示例快照：`pilot=陈鸥`，`minutes=12`。FUEL_004 渲染为“陈鸥，请选择隔离方案，当前燃料余量可维持巡航 12 分钟。” / “陈鸥, select an isolation plan; current fuel reserves allow 12 minutes of cruise.” 英文允许保留玩家自定中文名，不另造英文姓名。

## 审校与可复核记录

本次已完成文本级检查：

- **键与占位符：**8 个对白键各有中英文本；FUEL_001 两语均有 `{pilot}`，FUEL_004 两语均有 `{pilot}`、`{minutes}`，其他六键均无变量。大小写、花括号和出现次数一致；两个选项和出口 UI 另列，不混入对白计数。
- **语义与成本：**两语都保持“总压下降、未知漏点、只隔离一支、复测前不能确认止漏”；A 都损失侧推，B 都暂停供暖，未把英文损失改成建议或概率。
- **声线编辑：**维修员保留短促的现场口吻、物件笑话；AI 使用观测与流程语，不给安慰性承诺。英文重组语序，避免把“先不指认凶手”硬译成真实刑事指控。
- **分支走查：**从共同初态分别走 A、B；A 不显示 FUEL_008，B 不显示 FUEL_007；两条路都保持 `source_identified=false` 和 `pressure_retest=PENDING`，并在出口使用各自服务状态。

尚缺：独立合格英语编辑的声线与自然度审阅、真人朗读与配音时长、驾驶员长姓名的实际 UI 溢出／字体测试、引擎中的插值与失败回滚验证。以上为作者自审，未假称母语者认证、玩家测试或实机通过；单数／低余量模板扩展亦尚未交付。文档已交付不等于本地化可直接发售。

来源与会话范围：依据本次指定 `prompts/localization.txt`、GDD Forge v5.7.0 `SKILL.md`，选择性读取参考 49、50 后原创生成；未读取评分资料、其他成品或其他运行。仅交付本文件，无实现、无依赖安装。
