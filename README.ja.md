# Agent Skills パック

実日常の使用から蒸留し、個人情報を除去して書き直した汎用 Agent
Skill 集。標準の `SKILL.md` 形式（YAML frontmatter：`name` +
`description`、本文はエージェント向け運用手順）。Muse、Muse
CLI、Cursor、Copilot など SKILL.md 互換ツールで使えます。

[中文](README.md) · [English](README.en.md)

## 入れる価値

プロンプトテンプレートではなく**落とし穴防止の手順書**です。各 skill
は実際に起きた失敗に対応します：投稿したのに画像が静かに消えた、
要約の数字が捏造だった、委任した仕事が無音になった、空の報告が
満点表示された。入れると、エージェントは感覚で完了宣言せず手順
（事前確認・読み戻し・照合・沈黙）を踏みます。

- 自研 25 skill（MIT）、方法論とツール型の両方；
- 第三方 3 skill は無料特典として同梱、原作者表示とライセンス保持、
  有料バンドルには含みません；
- 個人アカウント・内部機構・ローカルパスは含みません；
- description は英中二言語、ユーザーの実際の言い方でトリガー。

## 自研 Skill（25）

| Skill | 売り | 適用場面 | トリガー例 |
|---|---|---|---|
| [dialogue-authoring-fidelity](skills/dialogue-authoring-fidelity/SKILL.md) | 台詞・ビート逐字保真、flagsゲート設計、到達可能性チェック付き | ビジュアルノベル作者の台本→再生可能対話変換 | 「この章を台詞そのままでノードグラフにして」 |
| [web-research](skills/web-research/SKILL.md) | 検索から結論までの完全パイプライン：多源検索・証拠格付け・引用規律 | 調査レポート、事実確認、出典追跡 | 「この主張を追跡可能な出典で検証して」 |
| [verify-summaries](skills/verify-summaries/SKILL.md) | 監査可能な要約の原典照合、AIの捏造防止 | 長文・議事録・委任報告の転述前 | 「この要約の数字は全部照合済み？」 |
| [build-wiring-readback-audit](skills/build-wiring-readback-audit/SKILL.md) | 「できたつもりで繋がっていない」防止：控件棚卸し＋保存読み戻し | 個人開発者の納品前 | 「このボタン反応しない、配線を調べて」 |
| [long-work-status-checkpoints](skills/long-work-status-checkpoints/SKILL.md) | 結果優先の定量チェックポイント、長時間作業が沈黙しない | 長時間・背景・委任作業の利用者 | 「進捗は？もう終わった？」 |
| [coordinate-delegated-work](skills/coordinate-delegated-work/SKILL.md) | 指示/ack/督促/エスカレーションの閉環、静かな停滞防止 | マルチエージェント編成 | 「サブエージェントの仕事が無音になった」 |
| [account-registration-preflight](skills/account-registration-preflight/SKILL.md) | メール/パスワード帰属/画面を先に決め、OTPで詰まらない | 一括登録、新サービス接続、agentアカウント作成 | 「このサービスに登録してAPIキーを取って」 |
| [operate-browser-accounts-safely](skills/operate-browser-accounts-safely/SKILL.md) | 低頻度＋書き込み直列化＋警告で即停止、リスク制御回避 | 托管SNSアカウントの日常運用 | 「毎日このアカウントを見て」 |
| [social-post-editor-readback](skills/social-post-editor-readback/SKILL.md) | 送信後の独立読み戻しで画像の実着地を確認 | Webエディタでの画像付き投稿 | 「これを投稿して、画像が落ちないように」 |
| [verify-space-updates-live](skills/verify-space-updates-live/SKILL.md) | 実データ保持＋デプロイ後読み戻し検証 | デプロイ済みWebアプリの更新 | 「ユーザーデータを消さずにこのページを更新して」 |
| [active-learning](skills/active-learning/SKILL.md) | 詰まった時だけ学ぶ軽量ループ、日常で文脈を燃やさない | 方法の反復失敗、新ツール評価 | 「この方法が何度も失敗する、良い方法を探して」 |
| [apple-design-space](skills/apple-design-space/SKILL.md) | 既成のApple風デザイン規格：統一面/ヘアライン/制御された色 | 単一ページアプリを上品に | 「このページをApple風にして」 |
| [canvas-ui-design](skills/canvas-ui-design/SKILL.md) | ダークなノードキャンバスの部品套路：カード/辺/インスペクタ/実行状態 | ビジュアルワークフローエディタ制作 | 「ノードキャンバス編集画面を作って」 |
| [cloud-deploy](skills/cloud-deploy/SKILL.md) | 無料枠ルートと落とし穴リスト（更新日付き） | 個人開発者の軽量常駐サービス | 「このサービスを無料クラウドにデプロイして」 |
| [reverse-api-debugging](skills/reverse-api-debugging/SKILL.md) | 非公式API失効の判定パターン：認証/枠/プロキシ/上流の層別 | 401/422/502、アカウントプール失効 | 「このAPIが突然502になった」 |
| [search-tutorial-eval](skills/search-tutorial-eval/SKILL.md) | 作る前に調べる規律と評価フレームワーク | 新ツール/新領域に着手する前 | 「このツールを使う価値があるか先に調べて」 |
| [video-understanding](skills/video-understanding/SKILL.md) | 長さ別階層の軽量パイプライン、コスト上限あり | 短動画直読、長動画の文字起こし＋フレーム索引 | 「この動画の内容を要約して」 |
| [vid-assembly](skills/vid-assembly/SKILL.md) | 脚本先行編集＋ナレーション混合＋レンダリング验收、権利記録付き | ナレーション付き短編の組立 | 「この素材をナレーション付き短編にして」 |
| [routine-telemetry-silence](skills/routine-telemetry-silence/SKILL.md) | 異常だけ報告、巡回ノイズ削減 | cron/watchdog報告がチャットを埋める時 | 「正常報告で埋めるのをやめて」 |
| [prompt-lexicon-first](skills/prompt-lexicon-first/SKILL.md) | 検証済みプロンプト索引を面ごとに引いてから書く、記憶で捏造しない | 画像/動画プロンプト作成 | 「表情が空洞でない画像プロンプトを書いて」 |
| [honest-channel-attribution](skills/honest-channel-attribution/SKILL.md) | requested/actual二重字段＋MISMATCH明示、代替が本命を装わない | 多チャネル/多階層の生成ルーティング | 「これは実際にどのチャネルで生成された？」 |
| [approval-coverage-loop](skills/approval-coverage-loop/SKILL.md) | 未対応カードのunmatched診断＋人へエスカレーション＋実カード検証 | 認可済み承認自動化の保守 | 「承認カードがスクリプトをすり抜けた」 |
| [no-fake-metrics](skills/no-fake-metrics/SKILL.md) | 未知は未知のまま偽満点なし、null報告は無効、推定に校正台帳 | 自己申告ダッシュボード/健康スコア | 「この満点はどう計算された？」 |
| [scripted-backfill-no-transcription](skills/scripted-backfill-no-transcription/SKILL.md) | 固化スクリプトでファイル参照＋読み戻し検証、agentに大JSON転記させない | 状態/枠/価格の同期回填 | 「この大きなJSONをアプリに同期して」 |
| [tunnel-fast-fail-reconnect](skills/tunnel-fast-fail-reconnect/SKILL.md) | 短タイムアウトで即死判定＋上限付きバックオフ＋単一owner再建検証 | SSHトンネル/ポート転送運用 | 「トンネルが切れて復旧が遅い」 |

## 第三方・無料特典（3、表示とライセンス保持）

| Skill | 売り | 適用場面 | トリガー例 | ライセンス |
|---|---|---|---|---|
| [frontend-design](skills/frontend-design/SKILL.md) | 辨識度のあるフロントエンド視覚デザイン | 新規/改版UIの審美方向と組版 | 「この画面がテンプレっぽい」 | Apache-2.0 |
| [motion-design](skills/motion-design/SKILL.md) | UIモーションのタイミング/イージング/編成 | アニメーション/遷移/マイクロインタラクション | 「このボタンに質感のある動きを付けて」 | MIT (LottieFiles) |
| [character-continuity](skills/character-continuity/SKILL.md) | AI映像のショット間キャラクター一貫性バイブル | 多ショットAI映像/広告の顔ドリフト診断 | 「主役が3カット目で顔が変わった」 | CC-BY-4.0 (Nagacash) |

## インストール

### 方法1：npx skills

```bash
npx skills add donaldjoker2025-arch/muse-skills
# 単体のみ：
npx skills add donaldjoker2025-arch/muse-skills --skill verify-summaries
```

### 方法2：手動コピー

必要な `skills/<name>/` ディレクトリ全体をエージェントの skills
フォルダ（例：`~/.claude/skills/<name>/`）へコピーし、`SKILL.md` と
同階層の `references/`・`scripts/` 構造を保ってください。ツールは通常
frontmatter の `description` で読み込み判定をします。

## メンテナンス方針

- 週次同期：検証済みの改善だけを取り込み、未検証の変更は追いません。
- 同期ごとに非識別化レビュー（CONTRIBUTING.md）と
  `skills-lock.json` の sha256 更新；第三方は上流正式版に追随し表示保持。
- 退役 skill は理由を明記して削除し、静かに消しません。

## ライセンス

自研内容は MIT、[LICENSE](LICENSE) 参照。第三方 skill は各自の
ライセンスを保持：`frontend-design` Apache-2.0（フォルダ内
LICENSE.txt）、`motion-design` MIT（LottieFiles、フォルダ内
LICENSE）、`character-continuity` CC-BY-4.0（Nagacash）、
`apple-design-space` は MIT プロジェクト由来の原則でファイル内表示済み。
ルートの MIT は第三方内容をカバーしません。
