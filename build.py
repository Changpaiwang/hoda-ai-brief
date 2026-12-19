#!/usr/bin/env python3
"""禾大AI早報｜今日連結：讀 links.json（新的在最前）產生 index.html。
每天出片後：在 links.json 最前面加一筆 {date,title,video,links:[[名稱,網址],...],article:[段落,...]}（article 選填：當天的圖文文章），跑 python3 build.py，git commit＋push。"""
import json, html, os
d = os.path.dirname(os.path.abspath(__file__))
items = sorted(json.load(open(os.path.join(d, 'links.json'), encoding='utf-8')), key=lambda x: x['date'], reverse=True)
e = html.escape
def card(it, first):
    lis = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in it['links'])
    tag = '<span class="new">今天</span>' if first else ''
    paras = ''.join(f'<p>{e(x)}</p>' for x in it.get('article', []))
    art = (f'<details class="art"{" open" if first else ""}><summary>📖 讀今天的文章</summary>{paras}</details>' if paras else '')
    return (f'<section><div class="date">{e(it["date"])} {tag}</div><h2>{e(it["title"])}</h2>'
            f'{art}<ul>{lis}</ul><a class="vid" href="{e(it["video"])}" target="_blank" rel="noopener">▶ 看這支影片</a></section>')
body = ''.join(card(it, i == 0) for i, it in enumerate(items))
page = f'''<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>禾大AI早報｜今日連結</title>
<style>
body{{margin:0;font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;background:#f6f7f9;color:#1d2433}}
header{{background:#0f2a4a;color:#fff;padding:18px 16px}}header h1{{margin:0;font-size:22px}}header p{{margin:6px 0 0;opacity:.85;font-size:14px}}
main{{max-width:640px;margin:0 auto;padding:12px}}
section{{background:#fff;border-radius:14px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.date{{color:#6b7280;font-size:13px}}.new{{background:#e11d48;color:#fff;border-radius:6px;padding:1px 6px;margin-left:4px}}
h2{{font-size:17px;margin:6px 0 10px;line-height:1.4}}ul{{list-style:none;padding:0;margin:0}}
li a{{display:block;padding:12px 10px;margin:6px 0;border:1px solid #dbe3ee;border-radius:10px;color:#0b57d0;text-decoration:none;font-size:15px;line-height:1.4}}
.vid{{display:inline-block;margin-top:8px;color:#b91c1c;text-decoration:none;font-size:14px}}
.art{{margin:0 0 10px}}.art summary{{cursor:pointer;color:#0f2a4a;font-weight:600;padding:6px 0}}.art p{{font-size:15px;line-height:1.75;margin:8px 0}}
footer{{text-align:center;color:#6b7280;font-size:12px;padding:16px}}
</style></head><body>
<header><h1>禾大AI早報｜今日連結</h1><p>短片裡提到的下載與官方連結都在這裡，直接點就能開。</p></header>
<main>{body}</main>
<footer>點數、免費額度與授權以各官網當下公告為準。本頁為資訊分享，非投資或採購建議。<br>YouTube：@hoda_ai_brief</footer>
</body></html>'''
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page)
print('ok', len(items), 'items')
