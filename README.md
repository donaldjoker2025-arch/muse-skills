# Agent Skills 通用包

一组在真实日常使用中沉淀、经脱敏改写的通用 Agent Skill，采用通行的
`SKILL.md` 格式（YAML frontmatter：`name` + `description`，正文为给
智能体的操作规程）。适用于 Muse、Muse、Cursor、Copilot
及其他兼容 SKILL.md 格式的智能体工具。

[English](README.en.md) · [日本語](README.ja.md)

## 为什么值得装

这些 skill 不是提示词模板，而是**防坑规程**：每一条都对应一种真实
发生过的失败——帖子发了图片静默丢失、摘要数字是编的、任务派出去
石沉大海、回执填空表显示满分。装上之后，智能体在对应场景会先走
规程（预检、回读、核对、静默），而不是凭感觉宣称完成。

- 25 个自研 skill（MIT），方法论与工具型兼备；
- 3 个第三方 skill 免费附带，保留原作者署名与许可证，不进付费包；
- 包内不含任何个人账号、内部机制或本地路径信息；
- description 中英双语，触发词按用户真实说法覆盖。

## 自研 Skill（25 个）

| Skill | 卖点 | 适用场景 | 触发示例 |
|---|---|---|---|
| [dialogue-authoring-fidelity](skills/dialogue-authoring-fidelity/SKILL.md) | 逐字保真+flags门设计，带可达性检查脚本 | 视觉小说/互动叙事作者把剧本转可玩对话 | 「把这章剧本转成节点图，别改台词」 |
| [web-research](skills/web-research/SKILL.md) | 从搜到结论的完整流水线：多源检索、证据分级、引用纪律 | 做调研报告、事实核实、来源追溯 | 「帮我核实这个说法，出处要能追溯」 |
| [verify-summaries](skills/verify-summaries/SKILL.md) | 可审计的摘要回源核对，防AI编造 | 长文档/会议纪要/委派汇报转述前 | 「这份摘要的数字都核对过吗」 |
| [build-wiring-readback-audit](skills/build-wiring-readback-audit/SKILL.md) | 防「以为好了其实没通」：控件盘点+保存回读 | 独立开发者交付app/页面前 | 「这个按钮点了没反应，查一下」 |
| [long-work-status-checkpoints](skills/long-work-status-checkpoints/SKILL.md) | 结果优先量化检查点，长任务不静默 | 跑长任务/后台/委派工作的agent用户 | 「进度到哪了，做完了吗」 |
| [coordinate-delegated-work](skills/coordinate-delegated-work/SKILL.md) | 派单/ack/督促/升级闭环，防静默停滞 | 多agent编排、跨聊天委派 | 「派给子智能体的活没回音了」 |
| [account-registration-preflight](skills/account-registration-preflight/SKILL.md) | 邮箱/密码归属/界面先定，防卡死在OTP | 批量注册、接入新服务、建agent账号 | 「帮我注册这个服务拿API key」 |
| [operate-browser-accounts-safely](skills/operate-browser-accounts-safely/SKILL.md) | 低频节奏+写串行+警告即停，防风控 | 托管社媒账号日常运营巡检 | 「每天帮我看看这个账号」 |
| [social-post-editor-readback](skills/social-post-editor-readback/SKILL.md) | 发后独立回读，确认图片真落地（静默丢失是真痛点） | 网页编辑器发带图帖子 | 「发这条帖子，图片别丢」 |
| [verify-space-updates-live](skills/verify-space-updates-live/SKILL.md) | 保活数据更新+部署后回读验证 | 更新已部署web app/空间页 | 「更新这个页面，别弄丢用户数据」 |
| [active-learning](skills/active-learning/SKILL.md) | 卡住才学的轻量闭环，不为日常问题烧上下文 | 方法反复失败、评估新工具 | 「这个方法老失败，找个更好的」 |
| [apple-design-space](skills/apple-design-space/SKILL.md) | 现成苹果风设计规范：统一面/发丝线/受控语义色 | 做单页应用/空间页追求高级克制 | 「把这个页面改成苹果风」 |
| [canvas-ui-design](skills/canvas-ui-design/SKILL.md) | 深色节点画布组件套路：节点卡/连线/检查器/运行态 | 做可视化工作流编辑器 | 「做个节点画布编辑器界面」 |
| [cloud-deploy](skills/cloud-deploy/SKILL.md) | 免费层路线与坑位清单（带更新日期） | 独立开发者部署轻量常驻服务 | 「把这个服务免费部署到云上」 |
| [reverse-api-debugging](skills/reverse-api-debugging/SKILL.md) | 非官方接口失效判定模式库：鉴权/额度/代理/上游分层 | 接口401/422/502、账号池失效排查 | 「这个接口突然502了」 |
| [search-tutorial-eval](skills/search-tutorial-eval/SKILL.md) | 先搜教程再动手的纪律与评估框架 | 新工具/新技能/陌生领域动手前 | 「先查查这个工具值不值得用」 |
| [video-understanding](skills/video-understanding/SKILL.md) | 按时长分档的轻量管线，成本有界 | 短视频直读、长视频转写+抽帧索引 | 「总结这个视频讲了什么」 |
| [vid-assembly](skills/vid-assembly/SKILL.md) | 脚本先行剪辑+旁白混音+渲染验收，含授权登记 | 拼装带旁白短视频 | 「把这些片段拼成带旁白的短片」 |
| [routine-telemetry-silence](skills/routine-telemetry-silence/SKILL.md) | 只报异常不刷屏，巡检降噪 | cron/watchdog/探针报告淹没聊天 | 「别再刷屏报正常了」 |
| [prompt-lexicon-first](skills/prompt-lexicon-first/SKILL.md) | 写提示词前先查已验证索引分面借词，治凭记忆现编 | 生图/生视频提示词写作 | 「帮我写生图提示词，表情别空洞」 |
| [honest-channel-attribution](skills/honest-channel-attribution/SKILL.md) | requested/actual双字段+MISMATCH标记，兜底不冒充首选 | 多渠道/多档位生成与路由 | 「这次到底走的哪个渠道」 |
| [approval-coverage-loop](skills/approval-coverage-loop/SKILL.md) | 未覆盖卡unmatched诊断+升级给人+真卡验证，治静默漏卡 | 已授权的审批自动化维护 | 「有张审批卡脚本没点掉」 |
| [no-fake-metrics](skills/no-fake-metrics/SKILL.md) | 未知显示未知不假满分、回执null判无效、估算带校准 | 自报状态看板/驾驶舱/健康分 | 「这个满分是怎么算出来的」 |
| [scripted-backfill-no-transcription](skills/scripted-backfill-no-transcription/SKILL.md) | 固化脚本传文件引用+回读校验，禁止agent转录大JSON | 状态/额度/价格同步回填 | 「把这份大JSON同步到空间里」 |
| [tunnel-fast-fail-reconnect](skills/tunnel-fast-fail-reconnect/SKILL.md) | 短超时快速判死+退避有上限+单owner重建验证 | SSH隧道/端口转发运维 | 「隧道又断了半天没恢复」 |

## 第三方免费附带（3 个，保留署名与原许可证）

| Skill | 卖点 | 适用场景 | 触发示例 | 许可证 |
|---|---|---|---|---|
| [frontend-design](skills/frontend-design/SKILL.md) | 有辨识度的前端视觉设计 | 新建/改版UI的审美方向与排版 | 「这个界面太模板化了」 | Apache-2.0 |
| [motion-design](skills/motion-design/SKILL.md) | UI动效时序/缓动/编排（迪士尼原则适配） | 动画/转场/微交互/Lottie | 「给这个按钮加个有质感的动效」 | MIT (LottieFiles) |
| [character-continuity](skills/character-continuity/SKILL.md) | AI影片角色跨镜头一致性圣经 | 多镜头AI影片/广告角色防漂移 | 「主角在第三个镜头变脸了」 | CC-BY-4.0 (Nagacash) |

## 安装

### 方式一：npx skills 类工具

```bash
npx skills add donaldjoker2025-arch/muse-skills
# 或只装单个：
npx skills add donaldjoker2025-arch/muse-skills --skill verify-summaries
```

### 方式二：手动复制

把需要的 `skills/<name>/` 整个目录复制到你的智能体的 skills 目录
（例如 `~/.claude/skills/<name>/`，或所用工具文档规定的位置），
保持 `SKILL.md` 及同目录 `references/`、`scripts/` 相对结构不变即可。
工具通常按 frontmatter 的 `description` 判断何时加载该 skill。

## 维护口径

- 每周同步一次：源技能有验证过的改进才同步进包，不追未验证的改动。
- 每次同步过脱敏审查（见 CONTRIBUTING.md）并更新 `skills-lock.json`
  的 sha256；第三方 skill 只同步上游正式版本并保留署名。
- 失效或被上游取代的 skill 标注退役原因后移除，不静默消失。

## 许可证

自研内容 MIT，见 [LICENSE](LICENSE)。第三方 skill 保留各自许可证：
`frontend-design` 为 Apache-2.0（见其目录内 LICENSE.txt），
`motion-design` 为 MIT（LottieFiles，见其目录内 LICENSE），
`character-continuity` 为 CC-BY-4.0（Nagacash），
`apple-design-space` 原则源自 MIT 项目并已在文件内署名。
根目录 MIT 不覆盖这些第三方内容。
