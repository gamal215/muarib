#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mkpack.py — builds مُعْرِب content packs from a JSONL of {t: title, x: text}.

Pack file format (version 1), a single file, UTF-8:

  line 1 : header, one JSON object
           {"pack":"<id>","v":1,"name":"<arabic name>","count":N,"bytes":B,
            "sha256":"<sha256 of the body bytes>","built":"YYYY-MM-DD"}
  body   : N lines, each one JSON object {"t": title, "x": text}

Reading side (app): read line 1, check sha256 while streaming the body, then
read body lines one at a time. Nothing needs the whole file in memory.

Usage:
  python3 mkpack.py --src wiki.jsonl --id lugha --name "اللغة العربية" \
      --match "نحو,صرف,بلاغة,لغة عربية,إعراب" --limit 2000 --out packs/lugha.pack
  python3 mkpack.py --manifest packs          # rewrite packs/manifest.json
"""
import argparse, hashlib, json, os, re, sys

CLEAN = [
    (re.compile(r"<ref[^>]*>.*?</ref>", re.S), " "),
    (re.compile(r"<ref[^>]*/>"), " "),
    (re.compile(r"\{\{[^{}]*\}\}"), " "),
    (re.compile(r"\[\[([^\]|]*)\|([^\]]*)\]\]"), r"\2"),
    (re.compile(r"\[\[([^\]]*)\]\]"), r"\1"),
    (re.compile(r"'{2,}"), ""),
    (re.compile(r"<[^>]+>"), " "),
    (re.compile(r"\]\]"), " "),
    (re.compile(r"\s+"), " "),
]

def clean(s, cap=1400):
    for pat, rep in CLEAN:
        s = pat.sub(rep, s)
    s = s.strip()
    return s[:cap].strip()

def build(src, pid, name, match, limit, out):
    keys = [k.strip() for k in match.split(",") if k.strip()]
    n = 0
    body_parts = []
    with open(src, encoding="utf-8") as f:
        for line in f:
            if n >= limit:
                break
            try:
                rec = json.loads(line)
            except ValueError:
                continue
            t = (rec.get("t") or "").strip()
            x = clean(rec.get("x") or "")
            if not t or len(x) < 80:
                continue
            if keys and not any(k in x or k in t for k in keys):
                continue
            body_parts.append(json.dumps({"t": t, "x": x}, ensure_ascii=False))
            n += 1
    body = ("\n".join(body_parts) + "\n").encode("utf-8")
    head = {"pack": pid, "v": 1, "name": name, "count": n,
            "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest(),
            "built": __import__("datetime").date.today().isoformat()}
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "wb") as f:
        f.write((json.dumps(head, ensure_ascii=False) + "\n").encode("utf-8"))
        f.write(body)
    print(json.dumps(head, ensure_ascii=False))
    return head

def manifest(folder):
    packs = []
    for fn in sorted(os.listdir(folder)):
        if not fn.endswith(".pack"):
            continue
        with open(os.path.join(folder, fn), "rb") as f:
            head = json.loads(f.readline().decode("utf-8"))
        head["file"] = fn
        head["size"] = os.path.getsize(os.path.join(folder, fn))
        packs.append(head)
    mpath = os.path.join(folder, "manifest.json")
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump({"v": 1, "packs": packs}, f, ensure_ascii=False, indent=1)
    print("manifest:", mpath, len(packs), "packs")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--src")
    ap.add_argument("--id")
    ap.add_argument("--name", default="")
    ap.add_argument("--match", default="")
    ap.add_argument("--limit", type=int, default=2000)
    ap.add_argument("--out")
    ap.add_argument("--manifest")
    a = ap.parse_args()
    if a.manifest:
        manifest(a.manifest)
    else:
        if not (a.src and a.id and a.out):
            sys.exit("need --src --id --out (or --manifest DIR)")
        build(a.src, a.id, a.name or a.id, a.match, a.limit, a.out)
