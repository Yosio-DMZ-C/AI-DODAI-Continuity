# AD&C — AI-DODAI & Continuity

<!-- ADNC-AGILE-EXECUTION-20261116 -->
**AD&Cはアジャイルで実施する。Draftは本人が明示指定したときだけ作る。** 既定の到達点は使える成果物・実運用。許可済みの小さな実装→実測→局所修正→保存・読戻しを進め、Draftに置いただけで完了にしない。途中結果・未検証・課題は既存案件へ残し、必要なら既存担当へ委任する。既存Draft履歴は消さず、勝手に正式採用・本番PASS扱いしない。公開・課金・機密送信・削除・重大な不可逆変更は必要な許可を守り、他の作業を止めない。専門Playbookは[共有KB](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge)の現行正本を優先し、一般実行に全件読込・追加承認を課さない。


> **AIを替えても、冒険は続く。**

**手順と道具を一度で揃える** → [目的別Playbook ZIP・動作条件・復旧](docs/OFFLINE_INSTALLER.md#playbook-zips)（導入済みの方も利用可）。

**📝 開発の記録・実践ブログ：** [Campsite7｜AD&C開発の記事一覧](https://campsite7.jp/category/memorandum/adc%E9%96%8B%E7%99%BA/) — 開発日誌、試行錯誤、実例を公開しています。技術仕様・現行の採用済み手順は、このGitHubと各Playbookを正本としてください。

**コンセプト副題：AgentOS-C（AIをエージェントにするOS）**。かつての製品名を思想の呼称として残します。正式名称・インストーラー版・新規KBの表記は**AD&C**に統一し、実際のPC向けOSや別のAIエージェント実行基盤を意味しません。旧ファイル名・URL・歴史的資料は互換性のため維持します。

**共同開発者・AI向けの現行優先入口（このリポジトリの最新mainを正本として確認）**：依頼された目的に合う**現行Playbookを必要な1件だけ**取得して実行してください。すべての標準・ワークシート・理念・Designer’s Noteを毎回読み込む必要はありません。低リスクで権限内の仕事を実行 → 変更対象を読戻し → 実物・問題・次の一手を既存案件へ記録します。未実行を完了と呼ばず、問題があっても成功部分を保持します。公開・権限変更・削除・課金・秘密の送信は実際の権限と本人の指示に従います。

- **現行AD&C実行経路（2026-12-18確認）**：旧共用tmpと旧独立巡回は本人の統合方針で停止中。現在有効なDot朝5:30／昼12:00／夜19:00は秘書・司書と案件差分照合・成果回収・復旧判断を担当するが、旧tmpの自動配送や別AI／実機の実行がそのまま継承されたわけではない。既存未完了JOBは元の正本・ID・専門条件を維持し、実受領・実行・結果返却の証拠がある場合だけ状態を進める。旧Taskの再開・新規Task追加はこの案内の対象外。詳細は[標準コミュニケーションの現行配送経路](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/communication-navigation/SKILL.md)を参照。
- 公開開発案件の再開は[統合タスクキューの現行タスク表](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/issues/13)で案件IDを確認してください。各タスク行が正本です。
- **導入済み個人KB（認可済み利用者のみ）**：接続済みの本人の保存先で、KBルート直下にある正式 `START_HERE.md` を**ファイルIDと親フォルダで照合して**直接取得し、「質問別入口」から進みます。検索結果の同名ファイル、旧AgentOS-C環境、実験用・履歴コピーを自動採用しません。個人KBの固定ID・直接URLは**非公開の既存入口側で確認**してください。公開READMEには掲載せず、未認可の場合は接続を求め、公開設定を変更しません。

- **組織標準の優先範囲**：組織が管理する共有領域の作業はその組織の正式標準を優先。組織へデータを入れるときは元データの提供条件と受入条件、出すときは元組織の持出条件と受入条件の双方を確認。複数組織の固定序列は作らず、具体的な範囲と例は[一般インストーラー §5.1](docs/AgentOS-C_設計・構築運用指示書_一般配布版.md#51-組織の正式標準が優先する作業領域と持込み持出しの境界2026-11-12適用範囲設計)。 組織データを渡す前に当該業務でのAI利用可否を確認し、禁止範囲では利用を止める。改訂・例外・矛盾は[組織規程の照合](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/development-research/SKILL.md#組織規程の照合)へ。
- **組織KBで業務を扱うとき（PJ・定例共通）**：[組織業務計画・進捗・貢献可視化Playbook](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/project-management/SKILL.md)を必要な場面で取得し、組織の正式標準を優先して**既存の計画正本を1件特定してから**実行・進捗更新・結果登録する。PJは1つのWBS、定例は1つの業務定義と回ごとの実績を再利用し、新しいWBS・定例タスク・並行進捗台帳を無断増設しない。単なる文書閲覧・軽微修正では新計画を作らない。
- **使うとき**：[共有KBの目的別Playbook案内](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/README.md#自然な依頼からのskill選択入口を取得できたai向け試験運用) → 該当する専門Playbook。通常の返答・次の一手は[標準コミュニケーション](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/communication-navigation/SKILL.md)。
- **実行先を一本にする（共有KBの既存入口へ接続）**：自然文の目的→[目的別索引と一本化手順](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/README.md#自然な依頼からのskill選択入口を取得できたai向け試験運用)→本人・組織・個人KBの優先条件に合う主Playbookを原則1本選択→その本文・ID・版を実取得→案件の主担当として固定→実行・検収。中断・AI交代の再開は、既存の`BUILD_PLAN`／Project・Area Contextに保存した主Playbook・既済成果・次の1工程を再取得して**同じ実行正本へ戻す**。補助ガイド・ループ方式は主担当から必要時だけ呼び、新Task・台帳・別Runbookを増やさない。実際に保存・読戻しできない環境では未実施と明記する。
- **秘書・PJ・定例の表示と復旧**：採用済み[HTMLレポート制作Playbook](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/html-report/SKILL.md)に統一書式・実行ツールの取得／配置／起動／復旧を集約。秘書の[汎用10欄生成器](skills/html-report/secretary_dashboard.py)は入力変換に限定し、利用者の既存秘書Playbook・権限・保存先を維持する。公開コードに個人データ・実行環境固有のIDを含めない。
- **作る・改訂するときだけ**：[Playbook更新プラクティス](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/docs/DEVELOPMENT_WORKFLOW_PRACTICES.md#playbookワークシートの作成更新作り込みは濃く運用は軽く2026-11-08-本人採用方針)・[作成・更新ワークシート](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/templates/PLAYBOOK_TEMPLATE.md#作成更新ワークシート編集担当専用必要なときだけ)と、対象に既存のDesigner’s Noteがあればその内容を参照。一般実行へ事前審査を増やさない。
- **本体を開発するとき**：必要な箇所だけ[共通実行標準](docs/PROJECT_EXECUTION_STANDARD.md)。詳細と長期の設計理由は既存正本へリンクし、この入口には複製しません。WORK60等の特定環境向け運用は全利用者の標準ではありません。
- **自然な改善・障害解消依頼**：「直して／改善して／動かない」は明示の「ループで」がなくても[ループ方式Playbook](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/loop-development/SKILL.md)の**同一実行内の小さな内×閉**（観測→修正→実測→必要なら再修正）を原則使用。初回で直れば終了し、定期タスクや別AIを自動新設しません。
- **全員向け：使っているAIに応じた自動委任の選択肢**：定期的な確認・日をまたぐ引継ぎ・別AIへの手渡しを要する仕事では、AI側に**実在する定期実行・案件ファイルの読書き・実作業ツール・他AIへの送信**があれば、指示の保存→定時の仕事受取→実行→結果保存・回収まで人間のコピペを減らす方式を必要なときに提案できる。実現可能性は**そのAIの機能・契約・接続先・権限次第**で、予定通知だけで別AIへの配送まで成功したとは言わない。既存の許可済み実行経路は再利用し、新規の定期実行や外部送信は本人が選ぶ場合だけ設定する。対応していない環境は部分的な自動化・一度の手動引継ぎに切替える。開発環境のtmpは一例であり、全利用者に同じTask IDを要求しない。[全利用者向け条件分岐](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/communication-navigation/SKILL.md#3-別チャット委任独立試験の共通キュー2026-11-13軽量な共用キュー)を参照。
- **独立試験・別チャット委任の共用tmpキュー（2026-11-13簡素化）**：許可済みの委任は各担当がまず既存案件KBへ完成指示文・JOB_ID・REPORT_TO・`READY_FOR_TMP`を保存・読戻し、既存毎時tmp（`Automation_df1ba2b8e2a081919d93a828d2d5e421`）のキュー末尾へ**担当自身が直接追記してよい**。同時更新の厳密なロックは使わず、書込前後のpeekと既存リーダー巡回（`6ae940cd74208191a8ff058f87c672cf`）による元KBとの未登録差分回収で復旧する。tmpは毎時のREADYから原則1件実行・固有REPORT_TOへ結果・読戻し後、確定したJOBだけ消費する。リーダーは漏れ・残留を救済する。時間は既存毎時・定期巡回で緩く連携し、正確な分単位の連結は要求しない。Automation全prompt更新の同時競合による指示消失は残り得るため、KB保全・差分回収が必要。副作用ある操作・Work60 UNKNOWNの無確認重複実行は禁止。仕様・詳細は[標準コミュニケーション](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/communication-navigation/SKILL.md)。
- **完成本文の全文アクセスと現行正本**：文章・指示文・カスタム指示などを作成／改訂したときは、本人が「全文」と言わなくても完成本文を取得可能にする。短文は全文表示、長文は全文確認／全文コピーの実動UIを標準にし、分割表示を基本としない。AD&Cの現行仕様・進捗は実取得した案件KB／採用済み決定・専門Playbookをメモリ・過去要約より優先し、AI製品内部のメモリの自動書換えは保証しない。詳細は[標準コミュニケーション](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/communication-navigation/SKILL.md)。

**AIを替えるたびに、仕事の続きを説明し直していませんか？** AD&Cは、知識・判断理由・作業状態を自分のMarkdownファイルに置き、ChatGPT・Claude・Geminiなど既存のAIで**続きを再開しやすくする**ための対話型インストーラーと運用の型です。新しいLLMや自律エージェントの実行環境ではありません。

**完璧なAIは、まだない。それでも、もっと役に立つようにはできる。** AD&Cは、AIが「できない」「完成した」と言ったときも、別の手段や実ファイルを確かめ、次の一手と結果を残すための**自然言語主体の運用の仕組み**です。特別なAI技術を新たに発明したものではなく、既存のAI、Markdown、保存先、手順、利用者の判断を組み合わせています。人間もAIも不完全だから、仕組みも改良を続けます。

**期待値について：** AD&CはAIの回答を必ず正しくしたり、すべての仕事を自動で完成させたりするものではありません。手戻りを減らし、成功しやすい条件を積み重ねることを目指しますが、全体の成功率やQOL向上はまだ数値で実証していません。**実際にできたこと・失敗したこと・未検証のことを分けて示します。** [実例と検証状況](docs/wiki/Verified-Results.md) ／ [この考え方の背景](docs/wiki/Future-Vision.md)

- **困りごと**：別チャットで前提が失われる／以前の決定や「やらないこと」が伝わらない／特定サービスの記憶に依存する。
- **始め方**：まず[QR画像](assets/adnc-installer-qr.png)をAIに写真として送り、`これを実行して`。AIが[現行の単一インストーラー本文](https://raw.githubusercontent.com/Yosio-DMZ-C/AI-DODAI-Continuity/main/docs/ADNC_Installer_Current.md)を実取得できたら保存先を選択し、確認して`進めて`。[詳しい3ステップ](QUICKSTART.md)
- **AIインターフェースの設計思想（検証中）**：「文脈ゲート」で本人の条件・採用済み決定を確認し、「道具棚」で既存の手順と実体を見つけ、「完了ゲート」で正本への反映・実行・検収を区別します。[共通実行標準](docs/PROJECT_EXECUTION_STANDARD.md)
- **専門Playbookの自動発見は試験中**：[共有KBの目的別入口](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/README.md#自然な依頼からのskill選択入口を取得できたai向け試験運用)から、該当する1件だけ実取得。例：[山歩きPlaybook](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/hiking-route-search/SKILL.md)。リンク公開だけで新チャットへの自動読込・正式Active配布が成立するわけではありません。
- **現在地：β版**。初期KB構築と保存・読戻しを限定的に確認しています。異なるAIでの無条件な継続、自動実装や効果は保証しません。[検証結果](docs/wiki/Verified-Results.md)／[現行インストーラー版（唯一の版数正本）](docs/updates/LATEST.json)

**In English:** AD&C is an open-source conversational installer and operating pattern to keep personal knowledge, decisions, and work state in Markdown files you control, so you can resume work with different AI assistants. It is **not** a new LLM or agent runtime. **Beta:** initial setup and save/read-back have limited verification; reliable cross-AI continuity remains under testing. [Quick Start](QUICKSTART.md)

**開発状態：AD&C全体がβ版（2026-10-23）。** 小さく試す→実物を検査する→失敗した対象だけ元に戻す→学んで続ける、を開発の基本とします。未完成の機能は明示し、他のAI・導入済みKBで自動的に動くとは主張しません。[共通β開発・失敗復旧の契約](docs/PROJECT_EXECUTION_STANDARD.md)と[利用停止・復帰仕様](docs/USER_LIFECYCLE_AND_ROLLBACK.md)を参照。Git履歴やKBの変更前版で戻せる範囲と、公開・送信など元に戻せない操作は区別します。

**AD&C（旧製品名／コンセプト副題：AgentOS-C）**は、**既存のAIをオペレーターとして、知識・判断・作業状態を自分が管理するファイルに残して活用するための「対話型インストーラー＋運用の型」**です。新しいLLMやエージェント実行環境を作るものではありません。

**AI-DODAI**の「DODAI」は日本語の「土台」。知識・判断履歴・作業状態を人間の管理するファイルに置き、各AIが共通ルールと記録を読みながら、その推論能力を使って進めるという考え方です。TRPGのルールブックと冒険の記録をGMが引き継ぐ、という比喩で説明できます。ただし、AIをまたぐ継続動作は現在も検証中です。

**以下は名称変更・移行当時の履歴説明です（現行操作手順ではありません）。** 現在の導入・専門Playbook選択は上部の「共同開発者・AI向けの軽量入口」と「始め方」を優先し、ここに記された過去時点の検証結果や旧URLを現行保証・最新経路として扱わないでください。\n\n**名称変更済み（2026-10-14）：** 本体リポジトリは [AI-DODAI-Continuity](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity) に改名しました（旧名：AgentOS-C）。配布タグ `guides-current` と既存の配布ファイル名は維持しています。2026-10-25に従来配布URLを使うGitHub Actionsで、現行共通ガイドの実ダウンロードとSHA-256一致、および旧無料版ファイルの保全を確認しました。[実行結果](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/actions/runs/40161518361)／[移行計画](docs/ADNC_NAME_MIGRATION_PLAN.md)を参照してください。

入口はシンプルです。**[QR画像](assets/adnc-installer-qr.png)を写真としてAIへ送り、`これを実行して`**。QRから[現行の単一インストーラー本文](https://raw.githubusercontent.com/Yosio-DMZ-C/AI-DODAI-Continuity/main/docs/ADNC_Installer_Current.md)を取得できれば、保存先選択 → `進めて`。読み取れない場合はMarkdown添付に切り替えます。保存先への直接接続が使えるかどうかはAIが確認し、クラウド連携／ローカル手動保存へ分岐します。インストーラーはAIへ渡すMarkdownファイルであり、端末にインストールする実行アプリではありません。ファイル生成・外部保存・次回再開の対応範囲はAI環境によって異なります。

## AD&Cの基本理念

> **どんな玄人も、専門外では素人だ。**
>
> **玄人の「当たり前」はAIが案内。人間は、その先の判断に集中する。**

**人間の判断をAIに置き換えるのではない。人間が判断すべきことを、もっと上質にする。** 各分野の基礎知識、標準手順、判断基準を出典や適用条件とともに共有することを目指します。AIが基本の確認事項を案内し、利用者は目的・価値観・最終選択を担います。「誰もが玄人になれる」という意味ではありません。共有知の正式Active項目はまだ0件で、現時点の効果は検証中です。詳しくは[設計・構築運用指示書](docs/AgentOS-C_設計・構築運用指示書_一般配布版.md)を参照してください。

## 何のためのインストーラー？

**As-Is：** 知識やアイデアがあっても、AIごとに前提が散らばり、調査の再実施やITの設定・連携に時間を取られる。

**To-Be：** 専門家も一般の利用者も、本人が考えるべき課題に集中する。AIが参照資料・作業手順・判断理由を扱えるようにし、知識の引き継ぎと再利用を容易にする。

**長期目標は、より良い人生の選択を支えること。** 医師・研究者・教育者などが、ITの利用障壁に足止めされず、自分の知見を実務や共有知に生かせるなら、社会全体の知的生産にもつながるはずです。これは目指す効果であり、実証済みの生産性向上ではありません。

## 写真を送るだけで始める（QR画像・試験中）

**標準の配布入口（英数字URL）：** [英数字のみのAD&CインストーラMarkdown直リンク](https://raw.githubusercontent.com/Yosio-DMZ-C/AI-DODAI-Continuity/main/docs/ADNC_Installer_Current.md)を使用します。既存の日本語パスと**同じ本文・同じ版**を配布するミラーで、別仕様のインストーラーではありません。日本語パスは互換用に維持します。標準QRも英数字URLを指すよう更新します。元ファイルの更新時には[同期ワークフロー](.github/workflows/sync-adnc-installer-ascii.yml)で英数字パスと標準QRを同期します。

**最初に、このQR画像を保存して普段のAIのチャットに写真として送り、`これを実行して` と伝えてください。** AIがQRから**現行の単一Markdownインストーラー本文**を取得できた場合は、保存先選択から始まります。GitHubの操作・URL手入力は不要です。

[![AD&C共通インストーラーのQR画像（写真として保存・共有できます）](assets/adnc-installer-qr.png)](https://raw.githubusercontent.com/Yosio-DMZ-C/AI-DODAI-Continuity/main/docs/ADNC_Installer_Current.md)

[QR画像を開く](assets/adnc-installer-qr.png) ／ [QRのリンク先：共通インストーラー本文（Markdown直リンク）](https://raw.githubusercontent.com/Yosio-DMZ-C/AI-DODAI-Continuity/main/docs/ADNC_Installer_Current.md)

**確認ポイント**：写真送信／QRのURL解読／正規MD本文・版の実取得／保存先選択／本人の`進めて`承認／実保存と読戻しは別工程です。QR画像を送れたことだけで導入完了としません。本文を取得できないAIでは、[Markdownをファイル添付する方法](docs/wiki/Upload-File.md)に切り替えます。2026-11-01のMuse試験ではGitHubリンクを404とする報告があり、代替文書へ誘導されたため、異なるAIでの同じ手順の再現性は**未検証**です。

## 会社・制限環境：手動添付の一括キット

GitHubのページは見えてもAIが外部Markdown本文を直接読めない場合は、**[制限環境向けオフライン導入ZIP](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_Offline_Installer_Current.zip)** を人間がダウンロードして、組織のポリシーで許可された方法でAIに添付します。ZIPが読めないAIには **[単一Markdown代替](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_Offline_Installer_Current.md)** を添付してください。ZIPに現行インストーラー・§6.3.2〜§6.3.3の共通標準・版マニフェスト・更新資料・初回案内を含み、各ファイルのSHA-256を検査します。

これは**導入資料の搬送用スナップショット**であり、構築済みKBや外部共有KBの全内容ではありません。AIがZIP／Markdownの本文を読めたことと、指定された保存先へのKB構築・読戻し完了は別検査です。GitHubの最新mainとの一致も、外部接続できない環境では自動確認できません。[同梱物・手順・制限](docs/OFFLINE_INSTALLER.md)。

## まず試す：3ステップ

1. **[QR画像を保存する](assets/adnc-installer-qr.png)**。普段使うAIに写真として送り、`これを実行して` と伝える。QRを読めないAIでは[現行Markdownを添付](docs/wiki/Upload-File.md)する。
2. AIが**正式なMarkdown本文と配布版を取得できたこと**を確認し、保存先を選ぶ。AIが実際の読書き可否を確認し、作成案を提示する。
3. 内容を確認して `進めて` と送る。生成されたKBを受け取り、保存できたことを確認する。

[**はじめての方へ**](docs/wiki/Home.md) ／ [**Quick Start**](QUICKSTART.md) ／ [**導入済みKBの更新入口**](docs/updates/UPDATE.md)

**現行共通インストーラーの版数は[`LATEST.json`](docs/updates/LATEST.json)を正本として確認してください。** 導入済みKBは再インストールせず、上記の更新入口で今回のFROMからの連続差分を確認してください。更新の実検収は個々のKBごとに別判定です。Grok・Muse A/B・調査担当等の監査で**採用した設計判断と、実装先・棄却理由・未実験の区別**は[2026年暫定アーキテクチャ決定／実装照合表](docs/archive/ADNC_2026_PROVISIONAL_STATE_DESIGN_20261025.md)に保存しました。繰り返し同じ設計を提案する前に、現行の表と新しい反例を照合します。


## 検証に協力してくださる方へ（任意）

AD&Cを初めて使う方に、**インストーラーの `実行` → 保存先選択 → `進めて` → KB作成**を試していただくための追加手順を公開しています。通常の導入に追加検証は必要ありません。

- **[① 初めての方向け・構築と検証ガイド（Draft）](docs/volunteer-testing/ADC_FirstTime_Test_Guide_v0.1_DRAFT.md)**：初回操作と、実際にファイルを受け取り開けたかの確認。
- **[② 構築後テスト・レポート生成指示文（Draft）](docs/volunteer-testing/ADC_PostInstall_Test_Prompt_v0.1_DRAFT.md)**：構築した**同じチャット**でAIへ渡し、確認できた範囲の検査結果をMarkdownにまとめます。

**ZIP形式の検証キットを取得する必要はありません。** 各MarkdownをGitHubから個別に保存・添付して使えます。検証できなかった箇所も有用な結果です。個人KB、チャット全文、実名や非公開URLは公開しないでください。共有する場合は、本人が確認した匿名化済みの結果だけを任意に提供してください。


## 動画制作を継続したい方へ（任意）

シリーズで動画を作る場合は、PPTXの見本・色・正式ロゴ等を自分の**非公開KBの初期設定**に保存しておくと、次のAIが既存のデザインを復元しやすくなります。[共有KBの動画制作・PPT初期設定Skill（Draft）](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/video-production-setup/SKILL.md)を参考にできます。**新規KBの通常インストールに動画設定は不要**で、本人の素材を共有KBへ提出する必要もありません。独立AIでの一行制作は引き続き検証段階です。

## どんなことができる？

- **知識の引き継ぎ：** 資料や判断の経緯をまとめ、説明のやり直しを減らす。
- **作業の再開：** 完了した作業と未完了の作業を残し、続きから取り組みやすくする。
- **ファイルの管理：** AIのチャットだけに依存せず、PCやクラウドで知識を保管する。

**現在、限定的に確認できているのはKBの初期構築と外部への保存・読戻しです。** 別チャットでの再開には成功例もありますが、安全な継続更新やAI間移植の再現性は検証中です。成果物ごとの成功・失敗・未実施を分けて記録しています。

## ひとつのインストーラーで利用環境に対応

**入口は[AD&Cインストーラー（単一版）](docs/AgentOS-C_設計・構築運用指示書_一般配布版.md)の1つです。** 無料／有料、Claude／ChatGPT等で別のインストーラーを選ぶ必要はありません。

- **クラウド連携モード：** AIから指定した保存先への直接読書きが実際に確認できた場合に利用します。
- **ローカル手動保存モード：** 直接書き込めない場合は、生成したZIPまたは復元可能なMarkdown/TXTを本人が保存します。

旧「AI無課金ユーザー版」は**廃止済み**です。旧Markdownファイルと固定Releaseの `AgentOS-C_Free_Guide.md` は、古い手順を実行しないための**廃止案内**に置換しました。新規導入は上記の**現行共通インストーラー1本だけ**を使用します。配布ファイル名の互換性は維持し、保存先の接続可否によって動作を分岐します。利用手順の詳細は[補足ガイド](docs/wiki/Getting-Started.md)を参照してください。

[実動作の検証結果](docs/wiki/Verified-Results.md)では、Claude・Gemini・Grokなどで試した内容を紹介しています。利用できる機能はAIサービスや接続環境によって異なります。

## 中身は普通のファイル

AD&Cでは、主に次のようなファイルを使います。

| ファイル・フォルダ | 役割 |
|---|---|
| `START_HERE.md` | AIが最初に読む、KBの入口 |
| `BUILD_PLAN.md` | 作業の進行状況と次の手順 |
| `00_system/registry.json` | ファイルや記録を探すための管理情報 |
| `20_knowledge/`・`30_contexts/` | 整理した知識と用途別の引き継ぎ情報 |

最初からすべてのフォルダを用意する必要はありません。必要な範囲から始められます。

## 開発調査から始め、知識の共有へ広げる

**先行利用できる例（Draft）：** [開発調査・技術選定Skill v0.1.3-preview](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/development-research/SKILL.md)。課題の整理 → 公式仕様の確認 → 現実的な1案 → 未知の操作だけ検証 → 判断理由の記録、という手順をAIへ渡せます。限定的な接続検証例がありますが、**正式Active版ではなく、省力化の効果も未計測**です。

この先は、以下を検証・整備する構想です。

- **組織標準KB：** 会社や団体の正式な規程・社内文書・手順を、業務時に一般的な情報より優先して参照する。
- **インストーラKB：** 組織の既存資料を、根拠と例外を残したまま使いやすいKBへ導入する。
- **共有知：** 主張・根拠・反論・未解決点を比較し、専門知を他の人も再利用できる形にする。
- **Core Life Skills・専門家への接続：** 子育て、医療、契約、防災など、重要な場面の初動や相談準備を助ける。

共有知の正式なActive項目は現時点で0件です。**構想と実装済み機能を混同せず、小さな実例から育てます。** [詳しい構想を見る](docs/wiki/Future-Vision.md)

## 資料と開発情報

- [AD&Cインストーラー（現行・単一版）](docs/AgentOS-C_設計・構築運用指示書_一般配布版.md)
- [詳しい導入ガイド](docs/wiki/Getting-Started.md)
- [対応状況・技術的な検証記録](docs/COMPATIBILITY_STATUS.md)
- [開発・調査支援の共通標準](docs/PROJECT_EXECUTION_STANDARD.md)
- [APIキーの保存方式・初回登録・自動再利用ガイド](docs/API_SECRET_HANDLING.md)
- [先行開発調査Skill（Draft）](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/development-research/SKILL.md)
- [共有知プロジェクト](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge)
- [Core Life Skillsのロードマップ](docs/CORE_LIFE_SKILLS.md)
- [紹介スライド v1.3](https://docs.google.com/presentation/d/1oOroO3_Ry_AyJMZlITOoG5Lpg6AH83t8/edit?usp=sharing)

## 将来構想：経験と知識がつながり、土台が育つ

AD&Cは、記録をAIの外に置くだけでなく、日々の対話や活動から**判断の理由・本人の仮説や予測・実際の行動・体感・確認できた結果**を残し、後から照合して次の判断に役立てることを目指します。

個人の経験と一般的な知識、未検証の仮説と確認済みの根拠は区別します。個人の記録は本人の管理下に置き、共有知への反映は本人の承認と独立した確認を前提とします。**これは将来構想であり、自動記録・効果・AI間での継続利用が実証済みという意味ではありません。** [詳しい構想](docs/wiki/Future-Vision.md)

---

AD&Cは、実際に使える仕組みから試しながら開発しています。[AD&Cインストーラーを使う](docs/AgentOS-C_設計・構築運用指示書_一般配布版.md)。

本体は[MIT License](LICENSE)で公開しています。共有知は[別リポジトリ](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge)をご覧ください。
