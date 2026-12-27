"""Explicit file selections for the offline builder. Never walk a private workspace."""
import json
import re
import subprocess
import zipfile
from pathlib import Path

CORE = "Yosio-DMZ-C/AI-DODAI-Continuity"
SHARED = "Yosio-DMZ-C/AD-C-Shared-Knowledge"
HTML = "skills/html-report/"
REPORT = [HTML + x for x in ("render_report.py", "example_synthetic.json", "html_to_pdf.py")]
MODEL = ["templates/ontology_lite.json", "templates/ontology_lite_tool.py", "templates/ONTOLOGY_LITE_TOOL_GUIDE.md"]
WORKSHOP = MODEL + ["templates/playbook_workshop.py", "templates/check_designer_note.py",
                    "templates/PLAYBOOK_TEMPLATE.md", "templates/DESIGNER_NOTE.md"]
STYLE = ["assets/ppt_icon_reference_sheet.svg", "assets/ADNC_COMMON_GRAPHIC_STYLE_v1.0.md",
         "skills/video-production-setup/PRODUCTION_ASSETS_GENERAL_SPEC_v0.1.md"]
ENV = "skills/development-research/playbooks/ENVIRONMENT_SETUP.md"
COMM = "skills/communication-navigation/SKILL.md"
LOOP = "skills/loop-development/SKILL.md"
RECOVERY = [COMM, LOOP, ENV]
DIFF = "skills/markdown-auto-pilot/check_playbook_diff.py"
SYNC = ["scripts/sync_playbook_shared.py", "docs/DEVELOPMENT_WORKFLOW_PRACTICES.md",
        "skills/development-research/cases/chatgpt-gdrive-native-doc-20261009.md",
        "skills/document-authoring/SKILL.md", "skills/video-production-setup/SKILL.md",
        "skills/style-bootstrap/SKILL.md", DIFF]
PDF = "PDF任意: Playwright + Chromium・日本語フォント、検査はPyMuPDF、秘書代替はReportLab"
RENDER = "python3 skills/html-report/render_report.py skills/html-report/example_synthetic.json sample.html"
TEST = "python3 templates/playbook_workshop.py --self-test"


def selections():
    # entry, additional shared files, core files, external resources, synthetic check
    kits = {}

    def add(name, extra, check, needs="", core=(), entry=None):
        entry = entry or f"skills/{name}/SKILL.md"
        if name in ("development-research", "environment-setup", "loop-development", "communication-navigation"):
            extra = list(dict.fromkeys([*extra, *[p for p in RECOVERY if p != entry]]))
        kits[name] = (entry, [entry, *extra, "LICENSE.md"], [*core, "LICENSE"] if core else [], needs, check)

    add("html-report", REPORT + [HTML+"secretary_runtime.py"],
        "python3 skills/html-report/secretary_dashboard.py skills/html-report/example_synthetic.json --date 2026-11-20 --no-pdf --out-dir sample",
        "JST tzdata、本人認可済み入力のみ。"+PDF, [HTML+"secretary_dashboard.py"])
    add("development-research", WORKSHOP + SYNC + [ENV, "skills/development-research/standards/OneShot_Standard_v1.md",
        "templates/settings_tool_example.py", "skills/common-rule-version-gate/check.py"], TEST,
        "同期の実反映には対象Git作業コピーと書込許可。外部照合は通信許可",
        ["scripts/check_kb.py", "scripts/test_check_kb.py", "scripts/adnc_resume_preflight.py"])
    add("environment-setup", ["skills/development-research/SKILL.md",
        "templates/settings_tool_example.py",
        "skills/development-research/standards/OneShot_Standard_v1.md", DIFF],
        "python3 templates/settings_tool_example.py init sample",
        "端末・OS別の道具と変更権限は個別確認。例は架空設定のみ", ["docs/PROJECT_EXECUTION_STANDARD.md"], ENV)
    add("loop-development", ["skills/loop-development/navigation.py"],
        "python3 skills/loop-development/navigation.py --self-test", "外部反復には対象別許可")
    add("communication-navigation", ["skills/communication-navigation/request_worksheet.py"],
        'python3 skills/communication-navigation/request_worksheet.py request.json',
        '試験用request.jsonを {"WHAT":"架空"} で新規作成。UIはホスト依存')
    add("hiking-route-search", ["skills/hiking-route-search/route_qa.py"],
        "python3 skills/hiking-route-search/route_qa.py --self-test", "実行時に最新地図・気象・規制情報を別途確認")
    add("legacy-data-recovery", ["skills/legacy-data-recovery/tools/jtd_text_extract.py"],
        "python3 skills/legacy-data-recovery/tools/jtd_text_extract.py --help", "許可されたJTD複製のみ。原本保全")
    add("project-management", REPORT + MODEL, RENDER, "組織KB権限・正本指定。"+PDF)
    add("visual-docs", REPORT + ["guides/guide-layout-example.html", "guides/assets/adnc-unified.css",
        "guides/assets/adnc-official-logo.svg"], RENDER, PDF)
    add("design-interview", WORKSHOP, TEST)
    add("document-authoring", WORKSHOP + STYLE, TEST, "納品形式に応じOfficeまたはDocs権限・利用可能な素材")
    add("style-bootstrap", STYLE + ["skills/style-bootstrap/DESIGNER_NOTE.md"],
        "確認用に架空シリーズ名で代表作の選定条件を本文§2に沿って記述し、共通スタイルと照合", "許諾済み見本")
    add("video-production-setup", STYLE + ["skills/video-production-setup/"+x for x in
        ("tools/thumbnail_compose.py", "AUDIO_ONLY_COMPREHENSION_STANDARD.md", "THUMBNAIL_ONE_LINE.md")],
        "python3 skills/video-production-setup/tools/thumbnail_compose.py --help",
        "Pillow、Noto Sans CJK Bold、許諾済み素材とmanifest。動画出力は別途編集環境")
    parts = "skills/3d-print-practical/"
    add("3d-print-practical", [parts+x for x in ("DFAM_REFERENCE.md", "parts/README.md", "parts/parts.scad",
        "parts/tests/assembly.scad", "parts/verify.py")],
        "openscad -o sample.stl -D 'part=\"rib\"' skills/3d-print-practical/parts/parts.scad",
        "OpenSCAD CLI。全形状のverify.pyはtrimesh、numpy等が必要。試用、印刷前に寸法検査")
    return kits


def validate(paths):
    seen = set()
    for path in paths:
        if not all(re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", x) and not x.endswith(".")
                   for x in path.split("/")) or path.lower() in seen:
            raise ValueError(f"unsafe or duplicate path: {path}")
        seen.add(path.lower())
    if any(str(parent).lower() in seen for p in paths for parent in Path(p).parents):
        raise ValueError("file/directory collision")


def payload(root, name, sha):
    entry, shared, core, needs, check = selections()[name]
    validate(shared + core + ["MANIFEST.json", "00_READ_ME_FIRST.md"])
    files, records = {}, []
    for repo, base, paths in [(SHARED, root/"vendor/shared-kb", shared), (CORE, root, core)]:
        if not paths:
            continue
        def git(*args):
            return subprocess.check_output(["git", "-C", str(base), *args])
        if Path(git("rev-parse", "--show-toplevel").decode().strip()).resolve() != base.resolve():
            raise ValueError("independent Git checkout required")
        commit = git("rev-parse", "HEAD").decode().strip()
        for path in paths:
            mode, kind, blob, actual = git("ls-tree", commit, "--", path).decode().split()
            if kind != "blob" or mode not in ("100644", "100755") or actual != path:
                raise ValueError(path)
            data = git("cat-file", "blob", blob)
            if not data or re.search(rb"-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30}|AKIA[A-Z0-9]{16}|AIza[\w-]{35}|version https://git-lfs", data):
                raise ValueError("blocked content: "+path)
            data.decode("utf-8")
            files[path] = data
            records.append(dict(path=path, repository=repo, commit=commit, blob=blob,
                                sha256=sha(data), bytes=len(data)))
    requirements = "Python 3.11以上推奨・空の作業ディレクトリへの書込。" + needs
    files["00_READ_ME_FIRST.md"] = f"""# AD&C | {name}

[実行入口]({entry})。原文の採用・試用区分、組織標準、利用条件と権限を維持。取得・展開は実行承認を兼ねません。
{requirements}

対象キットに共通復帰資料が同梱されている場合は、標準コミュニケーション・ループ・環境構築の必要箇所をローカル参照できます。モデルへの適用と実行認可は別に検収します。

許可後、展開先直下での確認例
```
{check}
```
終了状態と生成物・判定を本文の検収条件で確認。端末作業はコマンドを優先し、結果を画面・保存先・認可済み回収経路へ。失敗時は原本を保持し、再取得は原則1回。MANIFEST.jsonのrepository/commit/pathから個別取得しSHA-256を照合。未確認の処理は止めて結果と次の一手を返す。
共有文書はAgentOS-C Shared Knowledge contributors、CC BY-SA 4.0。自作コードは同梱の許諾参照。出典はMANIFEST.json。原文変更なし。
""".encode()
    files["MANIFEST.json"] = json.dumps(dict(name=name, entry=entry, requirements=requirements,
        example=check, files=records, readme_sha256=sha(files["00_READ_ME_FIRST.md"])),
        ensure_ascii=False, indent=2).encode()
    return files


def packages(root, outdir, sha, verify=False):
    outdir.mkdir(parents=True, exist_ok=True)
    for name in selections():
        files = payload(root, name, sha)
        target = outdir/f"ADNC_{name}.zip"
        if not verify:
            with zipfile.ZipFile(target, "w") as z:
                for path, data in files.items():
                    z.writestr(zipfile.ZipInfo(path), data, compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(target) as z:
            if z.namelist() != list(files) or z.testzip() or any(z.read(p) != d for p, d in files.items()):
                raise ValueError(f"archive mismatch: {target}")
        print("PASS", name, len(files)-2, target.stat().st_size, sha(target.read_bytes()))
