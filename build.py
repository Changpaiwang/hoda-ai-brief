#!/usr/bin/env python3
"""禾大AI早報｜今日連結：讀 links.json（新的在最前）產生 index.html。
每天出片後：在 links.json 最前面加一筆 {date,title,video,links:[[名稱,網址],...],article:[{t:秒數,p:段落},...]}（article 選填；t＝這段在影片裡從第幾秒開始，看 vo_edge.vtt 對時間，對不到可省略 t，每段仍會連回影片），跑 python3 build.py，git commit＋push。"""
import re, json, html, os
d = os.path.dirname(os.path.abspath(__file__))
items = sorted(json.load(open(os.path.join(d, 'links.json'), encoding='utf-8')), key=lambda x: x['date'], reverse=True)
e = html.escape
CH = 'https://www.youtube.com/@hoda_ai_brief'
def card(it, first):
    lis = ''.join(f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in it['links'])
    tag = '<span class="new">今天</span>' if first else ''
    m = re.search(r'(?:shorts/|v=|youtu\.be/)([\w-]{11})', it['video'])
    def para(x):
        t, txt = (x.get('t'), x['p']) if isinstance(x, dict) else (None, x)
        if not m: return f'<p>{e(txt)}</p>'
        u = f'https://www.youtube.com/watch?v={m.group(1)}' + (f'&t={t}s' if t is not None else '')
        lab = f'▶ 回影片看這段（{t//60}:{t%60:02d}）' if t is not None else '▶ 回影片看這段'
        return f'<p>{e(txt)} <a class="back" href="{e(u)}" target="_blank" rel="noopener">{lab}</a></p>'
    paras = ''.join(para(x) for x in it.get('article', []))
    art = (f'<details class="art"{" open" if first else ""}><summary>📖 讀今天的文章</summary>{paras}</details>' if paras else '')
    return (f'<section><div class="date">{e(it["date"])} {tag}</div><h2>{e(it["title"])}</h2>'
            f'{art}<ul>{lis}</ul><a class="vid" href="{e(it["video"])}" target="_blank" rel="noopener">▶ 看這支影片</a>'
            f'<div class="subrow">喜歡這篇？<a href="{CH}?sub_confirmation=1" target="_blank" rel="noopener">訂閱禾大AI早報</a>，每天一則 AI 新知。</div></section>')
body = ''.join(card(it, i == 0) for i, it in enumerate(items))
page = f'''<!doctype html><html lang="zh-Hant-TW"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>禾大AI早報｜今日連結</title>
<style>
body{{margin:0;font-family:-apple-system,"PingFang TC","Noto Sans TC",sans-serif;background:#f6f7f9;color:#1d2433}}
header{{background:#0f2a4a;color:#fff;padding:14px 16px 18px}}header h1{{margin:0;font-size:22px}}
.top{{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px}}
.ch{{display:flex;align-items:center;gap:8px;color:#fff;text-decoration:none;font-weight:600;font-size:15px}}
.ch b{{display:inline-flex;align-items:center;justify-content:center;width:30px;height:22px;background:#ff0000;border-radius:6px;font-size:11px}}
.sub{{background:#ff0000;color:#fff;text-decoration:none;border-radius:18px;padding:7px 14px;font-size:14px;font-weight:600;white-space:nowrap}}
.back{{color:#b91c1c;text-decoration:none;font-size:13px;white-space:nowrap}}.subrow{{margin-top:10px;font-size:14px}}.subrow a{{color:#b91c1c;text-decoration:none;font-weight:600}}header p{{margin:6px 0 0;opacity:.85;font-size:14px}}
main{{max-width:640px;margin:0 auto;padding:12px}}
section{{background:#fff;border-radius:14px;padding:14px 16px;margin:12px 0;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.date{{color:#6b7280;font-size:13px}}.new{{background:#e11d48;color:#fff;border-radius:6px;padding:1px 6px;margin-left:4px}}
h2{{font-size:17px;margin:6px 0 10px;line-height:1.4}}ul{{list-style:none;padding:0;margin:0}}
li a{{display:block;padding:12px 10px;margin:6px 0;border:1px solid #dbe3ee;border-radius:10px;color:#0b57d0;text-decoration:none;font-size:15px;line-height:1.4}}
.vid{{display:inline-block;margin-top:8px;color:#b91c1c;text-decoration:none;font-size:14px}}
.art{{margin:0 0 10px}}.art summary{{cursor:pointer;color:#0f2a4a;font-weight:600;padding:6px 0}}.art p{{font-size:15px;line-height:1.75;margin:8px 0}}
footer{{text-align:center;color:#6b7280;font-size:12px;padding:16px}}
</style></head><body>
<header><div class="top"><a class="ch" href="{CH}" target="_blank" rel="noopener"><b>▶</b>禾大AI早報 頻道</a><a class="sub" href="{CH}?sub_confirmation=1" target="_blank" rel="noopener">訂閱</a></div><h1>禾大AI早報｜今日連結</h1><p>短片裡提到的下載與官方連結都在這裡，直接點就能開。</p></header>
<main>{body}</main>
<footer>點數、免費額度與授權以各官網當下公告為準。本頁為資訊分享，非投資或採購建議。<br>YouTube：<a href="{CH}" target="_blank" rel="noopener">@hoda_ai_brief</a></footer>
</body></html>'''
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page)
print('ok', len(items), 'items')
