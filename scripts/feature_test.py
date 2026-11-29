import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
deck=Path(sys.argv[1]).resolve().as_uri(); res={}
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1600,"height":900}); pg.goto(deck); pg.wait_for_timeout(800)
    pg.evaluate("go(0)"); pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(300); res["方向鍵翻頁"]=pg.evaluate("i")==1
    pg.click("text=目錄"); pg.wait_for_timeout(700); res["目錄打開"]=pg.evaluate("TOC.classList.contains('open')")
    pg.click(".toc li:nth-child(9)"); pg.wait_for_timeout(1000); res["目錄跳頁到第9頁"]=pg.evaluate("i")==8
    pg.click("text=隱藏中文"); pg.wait_for_timeout(300); res["隱藏中文"]=pg.evaluate("document.body.classList.contains('no-zh')")
    pg.screenshot(path="feat_nozh.png"); pg.click("text=顯示中文")
    # 2026-11-29：不再寫死頁碼，自己找第一個有展開按鈕的頁、第一個有測驗答案的頁（第六篇加入後頁碼移動）
    ke=pg.evaluate("[...S].findIndex(s=>s.querySelector('.expand'))")
    if ke < 0:
        res["展開完整句"]="略過（這份簡報沒有用 ... 縮短的英文）"
    else:
        pg.evaluate(f"go({ke})"); pg.wait_for_timeout(1000)
        q="document.querySelector('.slide.active .expand').parentElement.querySelector('.entext').textContent"
        before=pg.evaluate(q); pg.click(".slide.active .expand"); pg.wait_for_timeout(300); after=pg.evaluate(q); res["展開完整句"]=len(after)>len(before) and "..." not in after; res["完整句內容"]=after
    pg.click("text=A+"); res["字體放大"]=pg.evaluate("getComputedStyle(document.documentElement).getPropertyValue('--fs').trim()")
    kq=pg.evaluate("[...S].findIndex(s=>s.querySelector('.reveal'))"); pg.evaluate(f"go({kq})"); pg.wait_for_timeout(1000); pg.click(".slide.active .reveal >> nth=0"); res["翻開答案"]=pg.evaluate(f"S[{kq}].querySelector('.a').classList.contains('shown')")
    pg.screenshot(path="feat_quiz.png"); b.close()
for k,v in res.items(): print(k, v)
