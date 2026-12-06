#!/usr/bin/env python3
"""教科書の章を、製品のリポジトリで読める Markdown に写す（図・写真・動画もいっしょに）。

使い方: python3 tools/export_md.py <本> <出すフォルダ> [<章のファイル>...]
例:     python3 tools/export_md.py pico ~/dev/crow/docs i-camera.md
        python3 tools/export_md.py db ~/apps/database/docs     （章を書かないと、付録でない章を全部）

<出すフォルダ>/作り方.md と、使う図・写真を images/、動画を videos/ に置く（使わなくなった物は消す）。
GitHub で読めない物は直す: 購入済の列は消す、担当の印（[role:…]）は文字に、切り替え（[roles]）は除く、3D は教科書のサイトへのリンク、
動画はファイルへのリンク、練習問題は除く。Commons の写真には撮影者とライセンスを付ける。
見出しへのリンク（README の手順に使う）を出し、<出すフォルダ>/../README.md の
作り方.md へのリンクの先の見出しがなければ、知らせて 1 で終わる（写すのは済ませる）。
各リポジトリの .github/workflows/sync-textbook.yml が毎日これを動かす。
"""
import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://yusuke1090.github.io/textbooks"
MEDIA = re.compile(r"!\[([^\]]*)\]\(((?:images|videos|3d)/[^)]+)\)")
ROLES = {"hw": "🔧 ハード担当", "sw": "💻 ソフト担当", "both": "🤝 2人"}   # [role:…]（2人で作るときの担当）


def slug(text, seen):
    """GitHub が見出しに付ける #リンク と同じ形にする。"""
    text = re.sub(r"[`*_]", "", text).strip().lower()
    s = "".join(c for c in text if c in " -" or unicodedata.category(c)[0] in "LMN" or unicodedata.category(c) == "Pc")
    s = s.replace(" ", "-")
    n = seen.get(s, 0)
    seen[s] = n + 1
    return s if n == 0 else f"{s}-{n}"


def main():
    book, out, files = sys.argv[1], Path(sys.argv[2]).expanduser(), sys.argv[3:]
    src = ROOT / "books" / book
    books = json.loads((ROOT / "books.json").read_text(encoding="utf-8"))
    books = books if isinstance(books, list) else books["books"]
    title = next(b["title"]["ja"] for b in books if b["id"] == book)
    chapters = json.loads((src / "chapters.json").read_text(encoding="utf-8"))
    names = {c["file"]: c["title"]["ja"] for c in chapters}
    files = files or [f for f, t in names.items() if not t.startswith("付録")]
    credits = {}
    if (src / "photos.json").exists():
        credits = {p["file"]: p for p in json.loads((src / "photos.json").read_text(encoding="utf-8"))}

    labels = [names[f].split(" ", 1)[0].rstrip(".") for f in files]
    which = f"{labels[0]}〜{labels[-1]}章" if len(labels) > 1 and all(x.isdigit() for x in labels) else "、".join(labels)
    lines = [f"> 教科書「{title}」の{which} を写したもの。教科書が変わると毎日 自動で写し直すので、"
             f"ここではなく教科書（[yusuke1090/textbooks](https://github.com/yusuke1090/textbooks)）を直す。", ""]
    used = set()
    for f in files:
        fence = skip = buy = False
        for line in (src / "ja" / f).read_text(encoding="utf-8").splitlines():
            if line.startswith("```"):
                fence = not fence
            elif not fence and line.startswith("#"):
                skip = line.strip() == "## 練習問題"
            if skip:
                continue
            if not fence:
                if line.strip() == "[roles]":
                    continue
                line = re.sub(r"\[role:(hw|sw|both)\]", lambda m: ROLES[m[1]], line)
                if line.startswith("| 購入済 |"):
                    buy = True
                if buy:
                    if line.startswith("|"):
                        line = "|" + line.split("|", 2)[2]
                    else:
                        buy = False
                m = MEDIA.fullmatch(line.strip())
                if m:
                    alt, path = m.groups()
                    if path.startswith("3d/"):
                        line = f"[🧊 {alt}]({SITE}/books/{book}/{path})"
                    else:
                        used.add(path)
                        line = f"[▶ {alt}]({path})" if path.startswith("videos/") else line
                        p = credits.get(Path(path).name)
                        if p:
                            line += (f"\n\n<sub>写真: {p['author']}（[{p['license']}]({p['license_url']})）、"
                                     f"[Wikimedia Commons]({p['page']})</sub>")
            lines.append(line)
        while lines and not lines[-1].strip():
            lines.pop()
        lines += [""]

    out.mkdir(parents=True, exist_ok=True)
    (out / "作り方.md").write_text("\n".join(lines), encoding="utf-8")
    for path in sorted(used):
        (out / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / path, out / path)
    for d in ("images", "videos"):
        for old in (out / d).glob("*") if (out / d).is_dir() else []:
            if old.is_file() and f"{d}/{old.name}" not in used:
                old.unlink()
    print(f"{out / '作り方.md'}（{len(lines)}行）、図・写真・動画 {len(used)}個")

    seen, fence, anchors = {}, False, set()
    for line in "\n".join(lines).splitlines():
        if line.startswith("```"):
            fence = not fence
        elif not fence and (m := re.match(r"(#{1,6}) (.+)", line)):
            anchors.add(a := slug(m[2], seen))
            if len(m[1]) <= 3:
                print(f"{'  ' * (len(m[1]) - 1)}- [{m[2]}](docs/作り方.md#{a})")

    readme = out.parent / "README.md"
    if readme.exists():
        bad = [a for a in re.findall(r"\]\(docs/作り方\.md#([^)]+)\)", readme.read_text(encoding="utf-8")) if a not in anchors]
        if bad:
            print("README の作り方のリンクの先の見出しがありません: " + "、".join(bad), file=sys.stderr)
            sys.exit(1)


if __name__ == "__main__":
    main()
