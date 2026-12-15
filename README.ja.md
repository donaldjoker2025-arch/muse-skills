# Agent Skills 汎用パック

[中文](README.md) | [English](README.en.md) | **日本語**

実務の日常利用の中で蓄積し、公開用にサニタイズした汎用 Agent Skill の
コレクションです。広く使われている `SKILL.md` 形式（YAML frontmatter の
`name` + `description`、本文はエージェント向けの運用手順）を採用して
います。Muse、Muse、その他 SKILL.md 形式に対応したツールで
利用できます。

内容は3種類で、出典とライセンスは各 skill ファイルと
`skills-lock.json` に個別に明記しています：自作（MIT）、帰属と元の
ライセンスを保持したサードパーティ製 skill（Apache-2.0 / MIT /
CC-BY-4.0）、コミュニティの手法に着想を得て独自に書き直したもの。
個人アカウント、内部の仕組み、ローカルパスに関する情報は含まれて
いません。

## Skill 一覧（22個）

| Skill | 用途 |
|---|---|
| [active-learning](skills/active-learning/SKILL.md) | 詰まったときだけ学ぶ軽量な学習ループ：トリガー判定、候補スコアリング、手法ライブラリへの蓄積 |
| [build-wiring-readback-audit](skills/build-wiring-readback-audit/SKILL.md) | 納品前の配線監査：コントロール棚卸し、保存の追跡、ステータスコードではなく読み戻しによる検証 |
| [coordinate-delegated-work](skills/coordinate-delegated-work/SKILL.md) | マルチエージェント委任の調整：owner と意思決定ルートの明示、停滞の即時報告、通知+ack |
| [frontend-design](skills/frontend-design/SKILL.md) | 個性のあるフロントエンドのビジュアルデザイン（サードパーティ、Apache-2.0） |
| [long-work-status-checkpoints](skills/long-work-status-checkpoints/SKILL.md) | 長時間タスクのステータスチェックポイント：結果優先、定量化された進捗、進捗≠ハートビート |
| [motion-design](skills/motion-design/SKILL.md) | UI モーションデザイン：タイミング/イージング/振り付け、ディズニーの12原則（サードパーティ LottieFiles、MIT） |
| [reverse-api-debugging](skills/reverse-api-debugging/SKILL.md) | リバースエンジニアリング／非公式 API の層別デバッグ：認証→クォータ→プロキシ→ペイロード→上流 |
| [routine-telemetry-silence](skills/routine-telemetry-silence/SKILL.md) | 定例チェックの静音化：成功はログのみ、異常は一度だけ報告 |
| [search-tutorial-eval](skills/search-tutorial-eval/SKILL.md) | 行動前に検索：チュートリアル／ツールの6列評価と候補パイプライン |
| [verify-summaries](skills/verify-summaries/SKILL.md) | 要約の検証：原子的な主張の格付け、最古の出典への追跡、数値の種類別チェック |
| [vid-assembly](skills/vid-assembly/SKILL.md) | 短尺動画の組み立て：権利ログ、脚本優先、ナレーションのミックス、参考動画優先 |
| [video-understanding](skills/video-understanding/SKILL.md) | 軽量な動画理解パイプライン：長さに応じた直接読み取り／索引化、受信≠再配布の権利 |
| [web-research](skills/web-research/SKILL.md) | リサーチのオーケストレーション：成果物の形による分解、多言語クエリ展開、3ラウンド検索、証拠の格付け |
| [apple-design-space](skills/apple-design-space/SKILL.md) | Apple 風 Web UI：統一された面+ヘアライン、抑制されたセマンティックカラー、中国語タイポグラフィ |
| [canvas-ui-design](skills/canvas-ui-design/SKILL.md) | ダークなノードキャンバス UI：パレット、ノードカード、インスペクター、実行ドロワー、受け入れチェック |
| [dialogue-authoring-fidelity](skills/dialogue-authoring-fidelity/SKILL.md) | 脚本変換の忠実度：一字一句の台詞、フラグゲート、到達可能性チェッカー |
| [cloud-deploy](skills/cloud-deploy/SKILL.md) | 小規模な常時稼働サービスのクラウドデプロイ：プラットフォーム選定、永続化の検証、期限切れ対策 |
| [account-registration-preflight](skills/account-registration-preflight/SKILL.md) | アカウント登録の事前チェック：メールボックス、パスワードの所有、画面を先に決めて停滞と余計なパスワード要求を回避 |
| [operate-browser-accounts-safely](skills/operate-browser-accounts-safely/SKILL.md) | ブラウザアカウントの安全な運用：画面の固定、低速ペース、書き込みの直列化、警告で停止 |
| [verify-space-updates-live](skills/verify-space-updates-live/SKILL.md) | デプロイ済みアプリ更新の実地受け入れ：ライブベースライン、読み戻し照合、スナップショット差分による回帰ゲート |
| [social-post-editor-readback](skills/social-post-editor-readback/SKILL.md) | SNS 投稿エディタの読み戻し：エディタの専有、空状態の確認、一度投稿して読み戻して確認 |
| [character-continuity](skills/character-continuity/SKILL.md) | AI 映画向けキャラクター連続性バイブル（サードパーティ Nagacash、CC-BY-4.0） |

> 注：skill 本体は現在中国語で書かれています。本 README は中国語・
> 英語・日本語の3言語対応です。個別 skill の翻訳は今後追加される
> 可能性があります。

## インストール

### 方法1：`npx skills` 系ツール

`npx skills` エコシステムのツールであれば、本リポジトリから直接
インストールできます：

```bash
npx skills add donaldjoker2025-arch/muse-skills
# または単一の skill のみ：
npx skills add donaldjoker2025-arch/muse-skills --skill verify-summaries
```

### 方法2：手動コピー

必要な `skills/<name>/` ディレクトリ全体を、エージェントの skills
フォルダ（例：`~/.claude/skills/<name>/`、または使用ツールの
ドキュメントで指定された場所）にコピーし、`SKILL.md` と同梱の
`references/` / `scripts/` の相対構造をそのまま保ってください。
ツールは通常、frontmatter の `description` を見て skill を読み込む
タイミングを判断します。

## メンテナンス方針

- 毎週同期：実タスクで検証済みの改善だけをパックに取り入れ、
  未検証の変更は追いません。
- 同期のたびにサニタイズ審査（CONTRIBUTING.md 参照）を通し、
  `skills-lock.json` の sha256 を更新します。サードパーティ製 skill は
  上流の正式リリースに追随し、帰属表示を保持します。
- 陳腐化した、または上流に取って代わられた skill は、廃止理由を
  明記して削除します。黙って消えることはありません。

## ライセンス

自作コンテンツは MIT です。[LICENSE](LICENSE) を参照してください。
サードパーティ製 skill はそれぞれのライセンスを保持します：
`frontend-design` は Apache-2.0（同ディレクトリ内の LICENSE.txt 参照）、
`motion-design` は MIT（LottieFiles）、`character-continuity` は
CC-BY-4.0（Nagacash）、`apple-design-space` は MIT ライセンスの
プロジェクトに由来し、ファイル内に帰属表示があります。ルートの MIT
ライセンスはこれらのサードパーティコンテンツには適用されません。
