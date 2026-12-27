"""Run against an empty extraction and an independent per-file source copy."""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile
from pathlib import Path

from build_offline_installer import ROOT, sha
from playbook_packages import CORE, RECOVERY, packages, selections, validate


def trial(name, cwd):
    def run(*cmd):
        return subprocess.run(cmd, cwd=cwd, stdout=subprocess.PIPE, check=True, timeout=90).stdout
    def py(*args):
        return run(sys.executable, *args)
    def data(path):
        return (cwd/path).read_bytes()
    example = selections()[name][-1].split()
    if name == "communication-navigation":
        (cwd/"request.json").write_text('{"WHAT":"架空"}')
    if name == "3d-print-practical":
        run("openscad", "-o", "sample.stl", "-D", 'part="rib"', "skills/3d-print-practical/parts/parts.scad")
        return data("sample.stl")
    if name == "style-bootstrap":
        import xml.etree.ElementTree as ET
        svg = ET.parse(cwd/"assets/ppt_icon_reference_sheet.svg")
        assert svg.getroot().get("viewBox") and b"Lucide" in data("skills/video-production-setup/PRODUCTION_ASSETS_GENERAL_SPEC_v0.1.md")
        return data("assets/ADNC_COMMON_GRAPHIC_STYLE_v1.0.md").splitlines()[0]
    result = py(*example[1:])
    if name == "html-report":
        js = json.loads(data("sample/secretary_dashboard.json"))
        assert js["outputs"]["html"] == "PASS"
        return data("sample/secretary_dashboard.html")+data("sample/morning_report.txt")
    if name == "development-research":
        result += py("scripts/sync_playbook_shared.py", "--check")
        result += py("templates/check_designer_note.py", "--self-test")
        result += py("skills/common-rule-version-gate/check.py", "--self-test")
        py("scripts/test_check_kb.py")
        py("scripts/adnc_resume_preflight.py", "--self-test")
        (cwd/"a").write_text("短文")
        (cwd/"b").write_text("短文改")
        delta = py("skills/markdown-auto-pilot/check_playbook_diff.py", "--baseline", "a", "b")
        assert json.loads(delta)["human_text_changed"]
    if name == "environment-setup":
        py(example[1], "apply", "sample")
        return py(example[1], "check", "sample")
    if name in ("project-management", "visual-docs"):
        if name == "project-management":
            py("templates/ontology_lite_tool.py", "--self-test")
        return data("sample.html")
    if name == "legacy-data-recovery":
        return py("-c", """import runpy
f=runpy.run_path('skills/legacy-data-recovery/tools/jtd_text_extract.py')['extract_text']
s=f(b'SsmgV.01CTextV.01 '+chr(31).encode('utf-16be')+'架空'.encode('utf-16be'))
assert s=='架空'
print(s)""")
    if name == "video-production-setup":
        py("-c", """from PIL import Image
Image.new('RGB',(30,30),'green').save('fixture.png')""")
        (cwd/"test.json").write_text(json.dumps({"assets":dict.fromkeys(["host","mascot","logo"],"fixture.png")}))
        py(example[1], "--manifest", "test.json", "--outdir", "sample", "--guide-only")
        return data("sample/guide_1280x720.png")
    return result


def main(folder):
    for bad in ("../x", "/x", "a/./b", "C:/x", "X", "x/y", "x\\y"):
        try:
            validate(["x", bad])
        except ValueError:
            continue
        raise AssertionError(bad)
    packages(ROOT, folder, sha, verify=True)
    failures = []
    total = 0
    for name in selections():
        try:
            with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
                start = time.monotonic()
                with zipfile.ZipFile(folder/f"ADNC_{name}.zip") as z:
                    z.extractall(a)
                    elapsed = (time.monotonic()-start)*1000
                    if name in ("development-research", "environment-setup", "loop-development", "communication-navigation"):
                        assert all(p in z.namelist() for p in RECOVERY), name
                        assert all((Path(a)/p).is_file() for p in RECOVERY), name
                    for row in json.loads(z.read("MANIFEST.json"))["files"]:
                        p = row["path"]
                        src = ROOT if row["repository"] == CORE else ROOT/"vendor/shared-kb"
                        dst = Path(b)/p
                        dst.parent.mkdir(parents=True, exist_ok=True)
                        shutil.copyfile(src/p, dst)
                        data = dst.read_bytes()
                        assert sha(data) == row["sha256"]
                        assert hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() == row["blob"]
                        total += 1
                start = time.monotonic()
                x = trial(name, Path(a))
                runtime = (time.monotonic()-start)*1000
                y = trial(name, Path(b))
                assert x and x == y, (x[:100], y[:100])
                print("MATCH", name, round(elapsed, 2), "ms", len(x), sha(x), "trial_ms", round(runtime, 2))
        except Exception as exc:
            print("FAIL", name, exc)
            failures.append(name)
    print("Source blobs checked:", total)
    if failures:
        raise SystemExit(str(failures))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
