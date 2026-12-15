# 维护与脱敏口径

## 同步节奏

- 每周同步一次。只同步已在真实任务中验证过的改进；未验证的想法先在
  源头试用，不直接进包。
- 每次同步更新 `skills-lock.json`（路径 + sha256 + 来源说明），并在
  提交信息里写明改了哪个 skill、为什么。

## 脱敏审查（每次同步必过）

逐文件检查，命中即改写为通用表述或剔除该段：

- 邮箱、账号名、人名/角色名、个人偏好与私人场景；
- 内部机制：组织结构、汇报/队列路径、内部工具名与本地文件路径
  （如家目录绝对路径）；
- token / key / password 等任何凭据值（提及"凭据"概念可以，值不行）；
- 备份文件（`.bak-*`）、内部元数据（如带证据链的 skill.yaml）一律
  不打包；
- 脚本逐个审查后再决定带不带：带凭据逻辑、内部路径或账号逻辑的
  脚本不带；通用脚本改写为通用格式后可带。

同步后全包 grep 复查敏感词零残留再提交。

## 第三方内容

- 保留原署名与许可证文件；改动第三方文件时在文件头注明改了什么
  （如"移除了本地适配段"）。
- 许可证不明的上游不整段复制：只保留自研改写部分，并在
  `skills-lock.json` 注明"受启发、原创重写"。
- 新引入第三方 skill 前先核许可证兼容性（MIT / Apache-2.0 /
  CC-BY 可入包并署名；NC/ND/SA 需单独评估）。

## 质量口径

- 每个 skill 只讲通用方法：触发条件、流程、判定标准、失败处置。
  具体案例只留可迁移的判定模式，不留私人细节。
- description 写清"何时用、何时不用"，供智能体正确触发。
- 退役 skill 标注原因后移除，README 表格与 lock 文件同步更新。

## English summary

This pack is synced weekly from skills verified in real tasks. Every
sync passes a sanitization review (no emails, account names, internal
mechanisms, local paths, or credential values; no backup or internal
metadata files), updates `skills-lock.json` hashes, and greps the whole
pack for sensitive terms before committing. Third-party skills keep
their attribution and license; upstream content with unclear licensing
is rewritten from scratch rather than copied. Retired skills are
removed with the reason noted, and the README table and lock file are
updated in the same commit.
