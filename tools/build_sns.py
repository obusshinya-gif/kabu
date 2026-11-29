"""tools/sns-items.json から sns.html(お役立ちPRページ)を作る。新しい日付が上に来る。
使い方: python3 tools/build_sns.py"""
import json, html, os, datetime
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
items = json.load(open(os.path.join(root, 'tools', 'sns-items.json'), encoding='utf-8'))
items.sort(key=lambda x: x['date'], reverse=True)
e = lambda s: html.escape(s, quote=True)
updated = items[0]['date'] if items else ''

def card(it, i):
    d = datetime.date.fromisoformat(it['date'])
    is_pr = it.get('pr', True)
    rel = it.get('rel', 'sponsored nofollow noopener' if is_pr else 'noopener')
    pts = ''.join(f'<li>{e(p)}</li>' for p in it.get('points', []))
    banner = ''
    if it.get('banner'):
        banner = f'<a class="bnr" href="{e(it["href"])}" target="_blank" rel="{rel}"><img src="{e(it["banner"])}" alt="{e(it["title"])}" width="{it.get("bw",300)}" height="{it.get("bh",250)}" loading="lazy"></a>'
    px = f'<img class="px" src="{e(it["pixel"])}" width="1" height="1" alt="">' if it.get('pixel') else ''
    return f'''    <article class="post{' first' if i==0 else ''}" data-date="{it['date']}">
      <div class="meta"><time datetime="{it['date']}">{d.year}.{d.month:02d}.{d.day:02d}</time><span class="tag">{e(it['tag'])}</span>{'<span class="badge-pr">PR</span>' if is_pr else '<span class="badge-own">オリジナル</span>'}<span class="badge-new" hidden>NEW</span></div>
      <h2><a href="{e(it['href'])}" target="_blank" rel="{rel}">{e(it['title'])}</a></h2>
      {banner}<p>{e(it['body'])}</p>
      {f'<ul class="pts">{pts}</ul>' if pts else ''}
      <a class="go" href="{e(it['href'])}" target="_blank" rel="{rel}">{e(it['cta'])} →</a>{px}
    </article>
'''

page = f'''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>しんやのお役立ち便</title>
<meta name="description" content="暮らしや趣味に役立つサービス・アイテムを、新しい順に紹介しています(広告を含みます)。">
<meta name="robots" content="noindex">
<link rel="canonical" href="https://obusshinya-gif.github.io/kabu/sns.html">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=M+PLUS+Rounded+1c:wght@500;800&family=Zen+Kaku+Gothic+New:wght@400;700&display=swap">
<style>
/* Layout: 新しい順に縦に積むタイムライン。左に日付の縦線、各投稿は大きなPRカード */
:root{{
  --bg:#fbfaf6; --card:#ffffff; --ink:#1b2a2f; --muted:#5d6b70; --line:#e4e1d8;
  --teal:#0f6e6a; --teal-ink:#ffffff; --sun:#f2b705; --sun-soft:#fff4cc; --pr:#c0392b;
  --display:"M PLUS Rounded 1c","Hiragino Maru Gothic ProN",system-ui,sans-serif;
  --body:"Zen Kaku Gothic New","Hiragino Sans","Yu Gothic",system-ui,sans-serif;
  color-scheme:light;
}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font-family:var(--body);font-size:16px;line-height:1.8;
  padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));
  padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}
.wrap{{max-width:560px;margin:0 auto}}
a{{color:var(--teal)}}
:focus-visible{{outline:2px solid var(--sun);outline-offset:3px}}
.prbar{{display:flex;gap:10px;align-items:center;font-size:12px;color:var(--muted);padding-block:12px;border-bottom:1px solid var(--line)}}
.prbar b{{color:var(--pr);border:1.5px solid var(--pr);border-radius:4px;padding:0 6px;font-size:11px;letter-spacing:.1em}}
.hero{{padding-block:28px 20px;display:grid;gap:10px}}
.hero .kick{{display:inline-block;justify-self:start;background:var(--sun);color:#1b2a2f;font-weight:700;font-size:12px;letter-spacing:.08em;padding:3px 10px;border-radius:999px}}
.hero h1{{font-family:var(--display);font-weight:800;font-size:clamp(30px,8vw,42px);line-height:1.25;margin:0;text-wrap:balance}}
.hero h1 span{{color:var(--teal)}}
.hero p{{margin:0;color:var(--muted);font-size:14.5px}}
.upd{{font-size:12.5px;color:var(--muted)}}
.feed{{position:relative;display:grid;gap:22px;padding:8px 0 24px 22px;border-left:3px solid var(--line);margin-left:6px}}
.post{{position:relative;background:var(--card);border:1.5px solid var(--line);border-radius:14px;padding:18px 18px 20px;display:grid;gap:10px}}
.post::before{{content:"";position:absolute;left:-33px;top:22px;width:16px;height:16px;border-radius:50%;background:var(--bg);border:3px solid var(--line)}}
.post.first{{border:2.5px solid var(--teal);box-shadow:0 6px 24px -14px var(--teal)}}
.post.first::before{{background:var(--sun);border-color:var(--teal)}}
.meta{{display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:12.5px;color:var(--muted)}}
.meta time{{font-variant-numeric:tabular-nums;font-weight:700;color:var(--ink)}}
.tag{{background:var(--sun-soft);color:var(--ink);border-radius:999px;padding:1px 10px}}
.badge-pr{{color:var(--pr);border:1.5px solid var(--pr);border-radius:4px;padding:0 6px;font-weight:700;font-size:11px;letter-spacing:.08em}}
.badge-own{{color:var(--teal);border:1.5px solid var(--teal);border-radius:4px;padding:0 6px;font-weight:700;font-size:11px}}
.badge-new{{background:var(--pr);color:#fff;border-radius:4px;padding:0 7px;font-weight:700;font-size:11px;letter-spacing:.08em}}
.post h2{{font-family:var(--display);font-weight:800;font-size:clamp(19px,5vw,23px);line-height:1.45;margin:0;text-wrap:balance}}
.post h2 a{{color:var(--ink);text-decoration:none}}
.post p{{margin:0;font-size:15px}}
.bnr img{{display:block;max-width:100%;height:auto;border-radius:8px;margin-inline:auto}}
.pts{{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}}
.pts li{{font-size:13px;border:1px solid var(--line);border-radius:6px;padding:2px 10px}}
.pts li::before{{content:"✓ ";color:var(--teal);font-weight:700}}
.go{{justify-self:stretch;text-align:center;background:var(--teal);color:var(--teal-ink);font-weight:700;text-decoration:none;padding:14px 18px;border-radius:10px;font-size:16px;transition:transform .15s}}
.go:hover{{transform:translateY(-1px)}}
.px{{position:absolute;width:1px;height:1px}}
footer{{border-top:1px solid var(--line);padding-block:20px 40px;font-size:12.5px;color:var(--muted);display:grid;gap:6px}}
footer p{{margin:0}}
@media (prefers-reduced-motion:reduce){{.go{{transition:none}}}}
</style>
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-CGW07G4K3Q"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-CGW07G4K3Q');
</script>
</head>
<body>
<div class="wrap">
  <div class="prbar"><b>PR</b><span>このページは広告(アフィリエイトリンク)を紹介しています</span></div>
  <header class="hero">
    <span class="kick">TikTok・SNSから来た方へ</span>
    <h1>しんやの<span>お役立ち便</span></h1>
    <p>暮らしや趣味で「これ便利！」と思ったサービスやアイテムを紹介しています。新しいお知らせが一番上に来ます。</p>
    <span class="upd">最終更新:{updated.replace('-','.')}</span>
  </header>
  <main class="feed">
{''.join(card(it,i) for i,it in enumerate(items))}  </main>
  <footer>
    <p>このページで紹介しているリンクには、アフィリエイトリンク(広告)が含まれます。リンク先で購入・申し込みがあると、運営者に報酬が支払われることがあります。</p>
    <p>価格やサービス内容は変わることがあります。最新の情報は各リンク先でご確認ください。</p>
  </footer>
</div>
<script>
(function(){{
  var feed=document.querySelector('.feed'),posts=[].slice.call(feed.querySelectorAll('.post'));
  posts.sort(function(a,b){{return b.dataset.date.localeCompare(a.dataset.date)}}).forEach(function(p,i){{feed.appendChild(p);p.classList.toggle('first',i===0)}});
  var now=Date.now();
  posts.forEach(function(p){{if(now-new Date(p.dataset.date+'T00:00:00+09:00').getTime()<14*864e5)p.querySelector('.badge-new').hidden=false}});
}})();
</script>
</body>
</html>
'''
open(os.path.join(root, 'sns.html'), 'w', encoding='utf-8').write(page)
print('built', len(items), 'items, latest', updated)
