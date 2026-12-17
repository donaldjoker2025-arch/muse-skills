---
name: web-research
description: "Web research orchestration: multi-source search, evidence grading, source tracing and citation discipline for reliable reports. 开放信息检索编排：需求按产物形态拆解、实体图谱多语种扩词、分平台路由、三轮检索、证据分级、候选入库。找作品/主题相关数字资产、现实原型地、同人/开源作品、事实核实与来源追溯时使用。"
---


# Web Research（检索编排器）

定位：上游编排——定义搜什么、去哪搜、如何扩词、如何回源，输出
**候选记录**进收集索引。不代替图片搜索（视觉召回）、热点雷达、
下载工具与解码核验。

## 1. 任务规格化：先列产物形态（form-first）

把需求按最终形态拆开，每种形态配一套关键词与平台，不要只搜一个词：
可下载模型/工程 · 游戏地图/存档 · CG/渲染/VR（仅观看）· 2D 插画/
设定图 · 实景全景/原型地 · 文字（考据/访谈/台词出处）· 代码/数据集。
输出覆盖矩阵（形态 × 优先级 × 归属）。形态混淆是头号坑：渲染截图/
教程录屏/壁纸/单体模型 ≠ 可复用整项目。

## 2. 实体图谱扩词

每个核心实体建关系表，再与形态词交叉：

- 作品：中/英/日正式名、罗马字、俗名、错别字、粉丝简称
- 下位节点：地点、场景、建筑、角色、创作者/制作公司、现实原型地、
  平台内 ID/标签/作者账号
- 形态词用本地社区真实表达，不只翻译：日语 3Dモデル/配布/ワールド/
  マップ/背景美術/美術設定/舞台探訪/聖地巡礼/再現/メイキング；
  英语 3D model/map/save/panorama/fan art/tutorial/asset
- 每轮命中的新作者/新标签/新地名回灌实体表再发下一轮

## 3. 平台与渠道路由

| 形态 | 优先平台 | 补充 |
|---|---|---|
| 通用建筑/材质/HDRI | Poly Haven、ambientCG、BlenderKit | Sketchfab、Fab |
| 作品 3D/场景还原 | Sketchfab、ArtStation、VRChat 世界页 | CGTrader、DeviantArt、Behance |
| 游戏地图/模组 | Steam Workshop、ModDB、Nexus Mods | itch.io、CurseForge |
| 代码/数据/工具 | GitHub、Hugging Face | GitLab、Zenodo、作者主页 |
| 图片/设定/同人 | 官方站、Wikimedia Commons、Pixiv、X | ArtStation、DeviantArt |
| 视频/制作过程 | YouTube、B站、Niconico | Vimeo、作者主页 |
| 原型地/街景 | 官方旅游/市政、地图街景、OSM | Mapillary、Panoramax |

渠道口径：公开内容优先公开渠道读取；登录态只做正常浏览，不批量
刮削；不用喂 cookie 的工具与付费刮削；账号级风控即停。需登录/付费
项不放弃发现——记录入口与前置条件，标 availability，不违规抓取。
注意：资产许可开放 ≠ 允许任意抓站（如 CC0 站点条款另有约束，走
正常下载/API）；平台可下载性逐项判定，不做平台级认定。

## 4. 三轮检索 + 查询式

1. 宽搜定位：多语种实体词并行，摘要只判断"有没有、在哪"，记站点/
   作者/时间。
2. 形态深挖：实体 × 形态词交叉，带正向约束与负向词，如
   `"<地名>" ("3Dモデル" OR Blender) (配布 OR download)`、
   `"<作品名>" "背景美術" -感想`。负向词按查询族记录有效性，
   不全局固定。
3. 站内定向：`site:{域名} {实体} {形态词}`；GitHub 用
   repo:/org:/language:/path: 限定符，Commons 用
   filetype:/incategory:。site: 召回不稳定，与平台内搜索对照。

精读抽样按覆盖单元与边际收益，不固定前 3–5 条（防 SEO/热度/语言
偏差）。

## 5. 回源与证据分级

从二手报道/镜像/聚合页追到原始发布页（作者主页/工坊页/原帖），
保留来源链：发现页→原始页→文件/许可页。镜像不继承原始许可。

- E0 只有搜索摘要（不得进"已核实"输出）
- E1 已打开页面
- E2 已确认一手来源、形态、作者、可获取性
- E3 已取得文件并完成 decode/ffprobe、格式、SHA-256 核验
- E4 许可/作者授权证据归档，版本与来源链完整

硬门槛（进索引前）：实体确认、形态确认（非标题猜测）、打开原始页、
作者可识别、可获取性实查、用途范围明确（未知降参考）。许可未知是
用途限制，不并入相关度评分。官方剧照 usage_scope=reference_only；
同人未授权 permission_status=required，不因可下载升级可生产。

## 6. 候选入库

输出候选 JSONL 交收集索引认领与 URL 去重；文件取得后补 SHA-256 与
解码结果。候选字段：
canonical_url / discovery_url / source_platform / source_item_id /
entity_ids / matched_aliases / artifact_form /
scope(whole_scene|building|prop|character|reference_only) /
availability(direct_download|account_required|paid|view_only|dead_link|unknown) /
source_tier(primary|author_repost|secondary|mirror) /
evidence_level(E0-E4) / license_expression / license_url /
permission_status(confirmed|required|not_applicable|unknown) /
usage_scope(production|reference_only|research_only) /
published_at / checked_at / query_id / version / expected_formats

状态流：discovered → source_verified → claimed → acquired → decoded →
accepted（旁支 unavailable/rejected/superseded）。入库前跑字段校验，
不重复收集已认领 URL。

## 7. 未找到标注与停止条件

未找到分开写原因：官方未公开 / 本次范围内未发现（附平台、语言、
查询式、日期——不写"平台无此资源/不存在"）/ 仅付费或私域 / 检索
滞后。区分"未公开"与"没人做"；死链/私链显式提示风险；网页存档
只证明历史存在，不恢复许可。

查询日志记 query_id/语言/实体/形态/平台/查询式/新增 canonical 数/
新增有效数/新别名。停止：连续两轮无新平台或新实体节点；连续两轮
新增有效 <5%（初值，待回放校准）；高优先级覆盖单元均有结果或明确
失败原因；达时间/额度上限。

## 自查清单

- [ ] 覆盖全部产物形态而非只搜最显眼一类？
- [ ] 实体图谱含多语种别名与下位节点，结果新词已回灌？
- [ ] 关键入口打开原文核实（E2+），非只凭摘要？
- [ ] 链接追到一手来源，来源链完整？
- [ ] 未把渲染/教程/单体误标为模型/整项目？
- [ ] 未找到项标注原因与检索范围？
- [ ] 下载前置条件（版本/平台/授权/付费）已标？
- [ ] 候选已校验并进索引认领，未重复收集？
