#!/usr/bin/env python3
"""AD&C secretary checks: index-coverage check + basic system diagram.

Canonical tool for the 1.7.0 secretary standard (see
docs/updates/upgrade-1.6.0-to-1.7.0.md). Standard library only.

This program only transforms supplied data. It does not fetch accounts,
save source records, send mail, schedule work, publish, or grant approvals.
The caller fetches the target KB's registry.json and index (INDEX.md) with
its own authorized connector, saves them as local files, and passes the
paths here. No personal file IDs, paths, or credentials belong in this file.

Usage:
    python3 secretary_checks.py --registry registry.json --index INDEX.md \
        [--out-dir out]

Outputs in --out-dir: checks_result.json, checks_report.md,
system_diagram.svg. On failure the result records status=FAILED and the
exit code is 2; a failure is never reported as zero findings or complete.
The index is never edited automatically; unlisted candidates are reported
for a human decision.
"""
from __future__ import annotations

import argparse
import collections
import datetime
import hashlib
import json
import pathlib
import re
import sys
from html import escape


def index_check(records, idx_text):
    """List Playbook/tool records not referenced (by id or fileId) in the index."""
    # Complete identifier tokens prevent false positives from similar IDs.
    index_ids = set(re.findall(r"(?<![\w-])[A-Za-z0-9][\w-]*(?![\w-])", idx_text))
    missing = []
    for r in records:
        title = r.get("title") or ""
        path = r.get("path") or ""
        is_pb = ("Playbook" in path or "プレイブック" in title
                 or r.get("type") in ("runbook", "procedure")
                 or path.startswith("50_skills/")
                 or path.startswith("70_scripts/"))
        if not is_pb:
            continue
        if r.get("id") and str(r["id"]) in index_ids:
            continue
        if r.get("fileId") and str(r["fileId"]) in index_ids:
            continue
        missing.append({"id": r.get("id"), "path": path, "title": title})
    return missing


def make_diagram_svg(records, dest, today):
    """Basic system diagram (SVG) from registry data: flow + counts by location."""
    counts = collections.Counter(
        (r.get("path") or "(なし)").split("/")[0] for r in records)
    top = counts.most_common(10)
    maxc = top[0][1] if top else 1
    width, row_h = 980, 34
    height = 240 + row_h * max(len(top), 1) + 30
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
        f'height="{height}" viewBox="0 0 {width} {height}">',
        f'<rect width="{width}" height="{height}" fill="#0f172a"/>',
        f'<text x="{width/2}" y="44" fill="#facc15" font-size="24" '
        f'font-weight="bold" text-anchor="middle">'
        f'AD&amp;C 基本システム図（台帳{len(records)}件から生成 {today}）</text>',
    ]
    boxes = ["START_HERE", "統合索引", "Playbook／ツール実体", "制作・検証"]
    bw, gap, y0 = 210, 36, 76
    x = (width - (bw * 4 + gap * 3)) / 2
    for i, label in enumerate(boxes):
        bx = x + i * (bw + gap)
        parts.append(
            f'<rect x="{bx}" y="{y0}" width="{bw}" height="56" rx="10" '
            f'fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>'
            f'<text x="{bx + bw/2}" y="{y0 + 35}" fill="#e2e8f0" '
            f'font-size="17" font-weight="bold" text-anchor="middle">'
            f'{escape(label)}</text>')
        if i < 3:
            parts.append(
                f'<text x="{bx + bw + gap/2}" y="{y0 + 37}" fill="#7dd3fc" '
                f'font-size="22" text-anchor="middle">→</text>')
    parts.append(
        f'<text x="40" y="196" fill="#7dd3fc" font-size="19" '
        f'font-weight="bold">台帳の置き場所別件数（実データ）</text>')
    for i, (name, c) in enumerate(top):
        y = 226 + i * row_h
        bar_w = c / maxc * 520
        parts.append(
            f'<text x="40" y="{y + 16}" fill="#e2e8f0" font-size="15">'
            f'{escape(name)}</text>'
            f'<rect x="300" y="{y}" width="{bar_w:.1f}" height="20" '
            f'fill="#38bdf8"/>'
            f'<text x="{308 + bar_w:.1f}" y="{y + 16}" fill="#facc15" '
            f'font-size="15" font-weight="bold">{c}</text>')
    parts.append("</svg>")
    dest.write_text("\n".join(parts) + "\n", encoding="utf-8")
    return dict(top)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--registry", required=True,
                    help="local registry.json fetched from the target KB")
    ap.add_argument("--index", required=True,
                    help="local index file (e.g. INDEX.md) fetched from the target KB")
    ap.add_argument("--out-dir", default="out")
    args = ap.parse_args(argv)
    out = pathlib.Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    now = datetime.datetime.now().astimezone().isoformat(timespec="seconds")
    result = {"checked_at": now, "status": "FAILED"}
    try:
        reg_bytes = pathlib.Path(args.registry).read_bytes()
        idx_bytes = pathlib.Path(args.index).read_bytes()
        if not reg_bytes or not idx_bytes:
            raise RuntimeError("registry or index file is empty")
        if reg_bytes.lstrip().startswith(b'{"error"'):
            raise RuntimeError("registry file contains an error JSON")
        reg = json.loads(reg_bytes.decode("utf-8-sig"))
        records = reg["records"]
        idx_text = idx_bytes.decode("utf-8-sig")
        missing = index_check(records, idx_text)
        top = make_diagram_svg(records, out / "system_diagram.svg", now[:10])
        result.update({
            "status": "DONE",
            "registry_records": len(records),
            "registry_sha256": hashlib.sha256(reg_bytes).hexdigest(),
            "index_bytes": len(idx_bytes),
            "index_missing_count": len(missing),
            "index_missing": missing,
            "diagram": "system_diagram.svg",
            "diagram_top_counts": top,
            "dashboard_card": {
                "id": "CHK-1", "title": "索引欠落チェック／基本システム図生成",
                "priority": "P1" if missing else "OTHER",
                "status": f"実施済み（索引未掲載候補{len(missing)}件）",
                "period": now[:10], "owner": "秘書",
                "next_action": ("未掲載候補を索引へ載せるか判断"
                                if missing else "対応不要"),
                "evidence": (f"台帳{len(records)}件・索引{len(idx_bytes)}"
                             "バイト実取得、システム図生成済み"),
            },
        })
    except Exception as e:  # recorded as FAILED, never as zero/complete
        result["error"] = str(e)
        result["dashboard_card"] = {
            "id": "CHK-1", "title": "索引欠落チェック／基本システム図生成",
            "priority": "P1", "status": "FAILED（取得または生成に失敗）",
            "period": now[:10], "owner": "秘書",
            "next_action": "失敗原因を確認して再実行",
            "evidence": str(e)[:200],
        }
    (out / "checks_result.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [f"# 索引欠落チェック／基本システム図生成 {now}", "",
             f"状態: {result['status']}"]
    if result["status"] == "DONE":
        lines += [f"台帳: {result['registry_records']}件"
                  f"（SHA256 {result['registry_sha256'][:16]}…）",
                  f"索引未掲載の候補: {result['index_missing_count']}件", ""]
        lines += [f"- {m['id']} | {m['path']} | {m['title']}"
                  for m in result["index_missing"]]
        lines += ["", f"システム図: {result['diagram']}"]
    else:
        lines += [f"エラー: {result.get('error')}"]
    (out / "checks_report.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items()
                      if k != "index_missing"}, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "DONE" else 2


if __name__ == "__main__":
    sys.exit(main())
