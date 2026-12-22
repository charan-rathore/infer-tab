"""Films the side-by-side view, one word at a time: python3 scripts/film_readme.py (needs the page on port 3055)."""
from playwright.sync_api import sync_playwright
import io
from PIL import Image
frames=[];dur=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport=dict(width=1028,height=1500),device_scale_factor=1.25)
    pg.goto('http://localhost:3055',wait_until='networkidle',timeout=90000)
    pg.add_style_tag(content='nextjs-portal{display:none!important}.both .panel{min-height:158px!important}.generated,.output-row{display:none!important}*{animation-play-state:paused!important}')
    pg.get_by_text('Run both').first.click(); pg.wait_for_timeout(400)
    box=pg.locator('.both').bounding_box(); live=pg.locator('.live-count').bounding_box()
    clip=dict(x=box['x']-18,y=box['y']-6,width=box['width']+36,height=live['y']+live['height']-box['y']+8)
    def snap(ms):
        frames.append(Image.open(io.BytesIO(pg.screenshot(clip=clip))).convert('RGB')); dur.append(ms)
    def seek(t): pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})",t)
    snap(900)
    for step in range(6):
        pg.get_by_role('button',name='Next token').click()
        pg.wait_for_timeout(60)
        for t in range(0,900,60): seek(t); snap(60)
        seek(0); snap(900 if step<5 else 3200)
    b.close()
print(len(frames),frames[0].size,{f.size for f in frames})
frames[0].save('docs/images/keep-or-rebuild.webp',save_all=True,append_images=frames[1:],duration=dur,loop=0,quality=70,method=4)
frames[-1].save('docs/images/keep-or-rebuild.png')
