# AD&C｜外部資料取得に制限のあるAI向けオフライン導入キット

**正式名称**：AD&C — AI-DODAI & Continuity  
**コンセプト副題**：AgentOS-C（AIをエージェントにするOS）  
**対象**：外部GitHub Markdown本文をAIが直接取得できないが、利用者によるファイル添付が許されている環境

## 配布入口（固定URL）

- **[一括ZIP｜ADNC_Offline_Installer_Current.zip](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_Offline_Installer_Current.zip)**
- **[単一Markdown代替｜ADNC_Offline_Installer_Current.md](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_Offline_Installer_Current.md)**（ZIPを展開・内部読取できないAI向け）
- [最新版の正本（LATEST.json）](updates/LATEST.json)
- [GitHub Actions配布ワークフロー](../.github/workflows/publish-guides.yml)
- [自動生成・SHA-256検証スクリプト](../scripts/build_offline_installer.py)

## 対象範囲

一括ZIPには、最初に読む案内、現行共通インストーラー本文、PROJECT_EXECUTION_STANDARD.md（§6.3.2〜§6.3.3）、**共有KBの標準コミュニケーションPlaybookと改善ループPlaybook各1件の取得時点スナップショット**、LATEST.json、README／QUICKSTART、添付方法・初回導入の案内、更新手順、LICENSE、SHA-256一覧のMANIFEST.json、および主要ファイルを結合したALL_IN_ONE.mdを収録します。単一Markdown代替にもこの2 Playbookを含めます。共有KBの全資料を同梱するものではありません。

これは**導入資料の搬送キット**であり、利用者の構築済みKB／バックアップ、共有KBの全Playbook／素材、任意の動画制作資材、社内の規定文書を含みません。インストール済みKBの再利用・同期・個人データ移行も自動的には実施しません。

**同梱共有Playbookの状態**：ZIPと単一Markdownに含める2 Playbookの出典commitをMANIFEST.jsonに記録します。更新時に取得されたスナップショットであり、社内利用中に公開GitHubの最新版へ自動追随するわけではありません。

**現行インストーラーの版**は同梱LATEST.jsonと、インストーラー先頭の配布版・ADNC_INSTALLER_VERSIONの一致で検査します。ファイルのSHA-256・ZIP CRC・展開内容をビルド時とReleaseアップロード後に照合します。外部接続不能な環境では、同梱スナップショットが公開mainの真の最新状態かどうかまでは保証できません。

## 社内利用の手順

1. 人間が社内規定に従ってZIPを入手し、許可されたAIの添付機能で渡す。最初に`00_READ_ME_FIRST.md`を読み、`MANIFEST.json` と各資料を確認する。
2. ZIPをAIが開けない・内部のMarkdownを読めない場合は、単一Markdown代替を添付する。ZIPを展開しただけで全文を読めたことにはしない。
3. AIへ`実行`と指示する。新規の場合は保存先選択→接続・読書き実測→推奨案1件→本人の`進めて`→構築・保存・読戻しへ進む。許可されない外部アクセスや書込みは試行しない。
4. **既存KBの場合**、新規構築を繰り返さず、同梱`updates/UPDATE.md` または `updates/ADOPT_LEGACY.md`から更新確認を始める。更新には別途本人の承認が必要。

## 記録する検証結果

| 項目 | 判定対象 |
|---|---|
| ZIP添付／展開 | アップロードと展開・内容列挙を個別確認 |
| 原文読取 | `INSTALLER.md` と `PROJECT_EXECUTION_STANDARD.md` の本文を読めたか |
| 同梱版一致 | `LATEST.json` の版と配布版・ADNC_INSTALLER_VERSIONの一致 |
| 公開mainの最新版一致 | 外部アクセスが不可なら`NOT_RUN` |
| 保存先／構築 | 実際に必要な権限と本人承認があるか |
| 保存／読戻し | 作成した本人KBの実ファイル・内容を再取得できたか |

個人・組織の**優先適用手順が未設定**なら標準手順を使用します。未設定のみでFAILにしません。§6.3.3の手順書開発用の独立コールドスタート検査を通常インストールに一律の追加ゲートとして強制しません。新規手順書の作成・重要改訂時には別途適用します。

## 版・名称・運用上の注意

正式製品名は**AD&C**。**AgentOS-C（AIをエージェントにするOS）**は旧名としての履歴と、設計思想を示す副題として残します。これはOSソフトウェアの配布・システム権限取得・新しいLLMランタイム提供を意味しません。旧名入りの互換ファイル名や歴史資料を一斉削除・改名せず、公開インストーラーを1本に維持します。

GitHub Releaseの`guides-current`に、既存の共通ガイドと旧無料ガイド廃止案内に加えて、ZIP／単一Markdownを自動更新・再公開します。直接リンクは固定ですが、更新後の同梱版・SHAはManifestに記録します。会社の情報セキュリティ規則、Web・ダウンロード制限、ファイル検査・添付制約を迂回しません。

## Playbook ZIPs

必要な行の左端から1個取得します。Git正本の公開部分をまとめたスナップショットです。元の採用・試用区分を維持し、正式Activeへの昇格や自動導入は行いません。単体利用できるチャット引継ぎ・買い物・サードパーティ選定は[従来の個別入口](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge)から。

| 一括取得 | 正本・個別復旧 | 主な外部条件 |
|---|---|---|
| [秘書・HTMLレポート](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_html-report.zip) | [skills/html-report/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/html-report/SKILL.md) | JST tzdata、本人認可済み入力のみ。PDF任意: Playwright + Chromium・日本語フォント、検査はPyMuPDF、秘書代替はReportLab |
| [開発調査・作成改訂・同期差分](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_development-research.zip) | [skills/development-research/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/development-research/SKILL.md) | 同期の実反映には対象Git作業コピーと書込許可。外部照合は通信許可 |
| [環境構築・端末復旧](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_environment-setup.zip) | [skills/development-research/playbooks/ENVIRONMENT_SETUP.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/development-research/playbooks/ENVIRONMENT_SETUP.md) | 端末・OS別の道具と変更権限は個別確認。例は架空設定のみ |
| [ループ開発](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_loop-development.zip) | [skills/loop-development/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/loop-development/SKILL.md) | 外部反復には対象別許可 |
| [標準コミュニケーション](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_communication-navigation.zip) | [skills/communication-navigation/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/communication-navigation/SKILL.md) | 試験用request.jsonを {"WHAT":"架空"} で新規作成。UIはホスト依存 |
| [山歩き](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_hiking-route-search.zip) | [skills/hiking-route-search/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/hiking-route-search/SKILL.md) | 実行時に最新地図・気象・規制情報を別途確認 |
| [旧形式データ復旧](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_legacy-data-recovery.zip) | [skills/legacy-data-recovery/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/legacy-data-recovery/SKILL.md) | 許可されたJTD複製のみ。原本保全 |
| [組織PJ管理](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_project-management.zip) | [skills/project-management/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/project-management/SKILL.md) | 組織KB権限・正本指定。PDF任意: Playwright + Chromium・日本語フォント、検査はPyMuPDF、秘書代替はReportLab |
| [ガイド・報告の統一](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_visual-docs.zip) | [skills/visual-docs/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/visual-docs/SKILL.md) | PDF任意: Playwright + Chromium・日本語フォント、検査はPyMuPDF、秘書代替はReportLab |
| [設計インタビュー](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_design-interview.zip) | [skills/design-interview/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/design-interview/SKILL.md) | 標準ライブラリ |
| [文書制作](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_document-authoring.zip) | [skills/document-authoring/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/document-authoring/SKILL.md) | 納品形式に応じOfficeまたはDocs権限・利用可能な素材 |
| [スタイル構築](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_style-bootstrap.zip) | [skills/style-bootstrap/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/style-bootstrap/SKILL.md) | 許諾済み見本 |
| [動画制作・サムネイル](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_video-production-setup.zip) | [skills/video-production-setup/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/video-production-setup/SKILL.md) | Pillow、Noto Sans CJK Bold、許諾済み素材とmanifest。動画出力は別途編集環境 |
| [3D実用品・部品](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/download/guides-current/ADNC_3d-print-practical.zip) | [skills/3d-print-practical/SKILL.md](https://github.com/Yosio-DMZ-C/AD-C-Shared-Knowledge/blob/main/skills/3d-print-practical/SKILL.md) | OpenSCAD CLI。全形状のverify.pyはtrimesh、numpy等が必要。試用、印刷前に寸法検査 |

開発調査・環境構築・ループ開発・標準コミュニケーションの各ZIPは、共通の判断・復帰に必要な上記3 Playbook本文を相互参照用に同梱します。ローカル配置・更新は環境構築本文「ローカルPlaybookの配置・更新と復帰」を使用し、同梱・検査・実際のAI利用は別判定します。

### 利用と復旧

1. 組織標準と持込・持出の許可を確認。取得・展開と実行許可は別です。[Release](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/releases/tag/guides-current)の対象ファイルのSHA-256と手元の値を照合し、空のフォルダへ展開します。
2. `00_READ_ME_FIRST.md` と `MANIFEST.json` の入口・個別条件・正本commitを確認。実行時はPython 3.11以上推奨。外部環境、認証、案件の原本、非公開素材は別途用意。編集用参照や別業務への分岐は必要時に取得します。
3. 許可後に同梱例と本文の検収を実行し、結果・未実施・次の一手を既存案件に返します。同期は開発調査ZIP直下で `python3 scripts/sync_playbook_shared.py --check`。実反映は別途認可されたGit作業コピーで行います。
4. 不一致・欠落なら停止。再取得は原則1回。manifestの各 `repository` の `commit` から `path` を復元し、個別SHA-256を照合。最新版が必要ならリンク先mainとの差分も確認します。旧版の正常な作業先を保全してください。

### 作成・更新担当

[既存生成器](../scripts/build_offline_installer.py)の通常呼出しは導入キット専用です。専門ZIPは[選択関数](../scripts/playbook_packages.py)の明示パスを再利用。依存を増減したら同じ箇所と[合成試験](../scripts/test_playbook_packages.py)を更新し、公開条件・秘密・実データの混入を差分レビュー。共有部品の参照先を含め全件を再生成します。公開Gitのコミット済みファイルのみが対象です。

本体と共有KBをそれぞれ本体直下と `vendor/shared-kb` に独立してチェックアウトし、新しい出力先で実行します。全件検査にはPillow・OpenSCAD CLIも必要です。

```sh
python3 scripts/build_offline_installer.py --playbooks --outdir kits
python3 scripts/test_playbook_packages.py kits
```

本体側の対象パスのmain反映で[既存の配布Action](https://github.com/Yosio-DMZ-C/AI-DODAI-Continuity/actions/workflows/publish-guides.yml)が起動します。共有KBのみの変更時は同Actionをmainから手動実行します。リポジトリ横断の書込鍵は不要です。事前比較、Releaseの再取得・バイト照合、再取得版の隔離試験まで確認します。失敗時は該当ジョブを確認し、誤った変更だけを修正して再実行してください。導入キットの成功だけで専門ZIPの成功とは判定しません。
