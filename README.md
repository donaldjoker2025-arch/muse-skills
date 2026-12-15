# Agent Skills 通用包

**中文** | [English](README.en.md) | [日本語](README.ja.md)

一组在真实日常使用中沉淀、经脱敏改写的通用 Agent Skill，采用通行的
`SKILL.md` 格式（YAML frontmatter：`name` + `description`，正文为给
智能体的操作规程）。适用于 Muse、Muse 及其他兼容 SKILL.md
格式的智能体工具。

内容分三类，来源与许可证逐个标注在各 skill 文件与 `skills-lock.json`
中：自研改写（MIT）、第三方上游保留署名与原许可证（Apache-2.0 /
MIT / CC-BY-4.0）、受社区方法启发后原创重写的版本。包内不含任何个人
账号、内部机制或本地路径信息。

## Skill 一览（22 个）

| Skill | 用途 |
|---|---|
| [active-learning](skills/active-learning/SKILL.md) | 卡住时才学的轻量学习闭环：触发判定、候选评分、方法库沉淀 |
| [build-wiring-readback-audit](skills/build-wiring-readback-audit/SKILL.md) | 交付前接线审计：控件盘点、保存追踪、回读验证而非看响应码 |
| [coordinate-delegated-work](skills/coordinate-delegated-work/SKILL.md) | 多智能体委派协调：定 owner 与决策路由、阻塞即报、通知+ack |
| [frontend-design](skills/frontend-design/SKILL.md) | 有辨识度的前端视觉设计（第三方，Apache-2.0） |
| [long-work-status-checkpoints](skills/long-work-status-checkpoints/SKILL.md) | 长任务状态检查点：结果优先、量化进度、进展≠心跳 |
| [motion-design](skills/motion-design/SKILL.md) | UI 动效设计：时序/缓动/编排/迪士尼十二原则（第三方 LottieFiles，MIT） |
| [reverse-api-debugging](skills/reverse-api-debugging/SKILL.md) | 逆向/非官方接口失效分层排查：鉴权→额度→代理→请求体→上游 |
| [routine-telemetry-silence](skills/routine-telemetry-silence/SKILL.md) | 例行巡检静默：成功只记日志，异常只报一次 |
| [search-tutorial-eval](skills/search-tutorial-eval/SKILL.md) | 先搜索再行动：教程/工具六栏评估与候选流水线 |
| [verify-summaries](skills/verify-summaries/SKILL.md) | 摘要核验：原子断言分级、溯源到最早来源、数字按类型核 |
| [vid-assembly](skills/vid-assembly/SKILL.md) | 短视频组装：权利日志、脚本先行、配音混音、参考视频先行 |
| [video-understanding](skills/video-understanding/SKILL.md) | 视频理解轻量管线：按时长分档直读/索引，接收≠转载授权 |
| [web-research](skills/web-research/SKILL.md) | 检索编排：产物形态拆解、多语种扩词、三轮检索、证据分级 |
| [apple-design-space](skills/apple-design-space/SKILL.md) | 苹果风格网页 UI：统一面+发丝线、受控语义色、中文排版 |
| [canvas-ui-design](skills/canvas-ui-design/SKILL.md) | 深色节点画布 UI：色板/节点卡/检查器/运行抽屉/验收 |
| [dialogue-authoring-fidelity](skills/dialogue-authoring-fidelity/SKILL.md) | 剧本转换保真：逐字台词、flags 门、可达性检查脚本 |
| [cloud-deploy](skills/cloud-deploy/SKILL.md) | 轻量常驻服务云部署：平台判定、持久化验证、到期预案 |
| [account-registration-preflight](skills/account-registration-preflight/SKILL.md) | 账号注册预检：邮箱/密码归属/界面先定，避免卡死与乱填密码 |
| [operate-browser-accounts-safely](skills/operate-browser-accounts-safely/SKILL.md) | 浏览器账号安全运营：定界面、低节奏、写串行、警告即停 |
| [verify-space-updates-live](skills/verify-space-updates-live/SKILL.md) | 已部署应用更新验收：活基线、回读对账、快照差分回归门 |
| [social-post-editor-readback](skills/social-post-editor-readback/SKILL.md) | 社媒发帖编辑器回读：独占编辑器、空态验证、发一次读回确认 |
| [character-continuity](skills/character-continuity/SKILL.md) | AI 影片角色连续性圣经（第三方 Nagacash，CC-BY-4.0） |

## 安装

### 方式一：npx skills 类工具

兼容 `npx skills` 生态的工具可直接从本仓库安装（把 `donaldjoker2025-arch/muse-skills`
换成实际仓库地址）：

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
`motion-design` 为 MIT（LottieFiles），`character-continuity` 为
CC-BY-4.0（Nagacash），`apple-design-space` 原则源自 MIT 项目并已在
文件内署名。根目录 MIT 不覆盖这些第三方内容。
