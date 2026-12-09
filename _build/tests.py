import os,re,json
from playwright.sync_api import sync_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); A='file://'+os.path.join(HERE,'artifact','index.html'); ST=os.path.abspath(os.environ.get('OUT',os.path.join(HERE,'site')))
S=json.load(open(ST+'/schools.json')); res=[]
def t(name,ok,detail=""): res.append((name,bool(ok),detail)); print(("PASS" if ok else "FAIL"),name,detail)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':800}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(A,wait_until='domcontentloaded'); pg.wait_for_timeout(500)
    vis=lambda:pg.evaluate('[...document.querySelectorAll("#v-home .row")].filter(r=>!r.hidden).map(r=>r.querySelector(".n").textContent)')
    t("1 Home page loads with no script errors",not errs and pg.locator("#v-home h1").is_visible(),str(errs))
    t("2 All 46 schools are listed",len(vis())==46,str(len(vis())))
    cnt=pg.evaluate('Object.fromEntries([...document.querySelectorAll("#v-home .state")].map(g=>[g.querySelector(".sth span").textContent,g.querySelectorAll(".row").length]))')
    t("3 Schools are grouped and labeled by state",cnt=={"Washington":8,"Oregon":6,"Idaho":1,"California":31},str(cnt))
    pg.fill("#q","whit"); r=vis(); t("4 Search 'whit' finds Whitman, Whitworth, Whittier",sorted(r)==["Whitman","Whittier","Whitworth"],str(r))
    pg.fill("#q","tacoma"); r=vis(); t("5 Search by city 'tacoma' finds both Tacoma schools",sorted(r)==["Pacific Lutheran","Puget Sound"],str(r))
    pg.fill("#q","zzzz"); t("6 A search with no match shows a clear message",len(vis())==0 and pg.locator("#empty").is_visible() and pg.locator("#count").text_content()=="0 schools")
    pg.fill("#q",""); out={}
    for c in ("NWC","SCIAC","C2C","GNAC","CCAA","PW",""):
        pg.click(f'.fc[data-c="{c}"]'); out[c or "all"]=len(vis())
    dv={}
    for d in ("D2","D3",""):
        pg.click(f'.fd[data-d="{d}"]'); dv[d]=len(vis())
    t("7 Conference and division pickers filter correctly",out=={"NWC":9,"SCIAC":9,"C2C":1,"GNAC":6,"CCAA":14,"PW":7,"all":46} and dv=={"D2":27,"D3":19,"":46},str(out))
    bad=[];over=[]
    for s in S:
        pg.goto(A+'#'+s['slug']); pg.wait_for_timeout(120)
        v=pg.locator(f'#v-{s["slug"]}')
        if not(v.is_visible() and v.locator("h1").text_content()==s["name"] and v.locator(".venue").count()>=1 and pg.locator("#v-home").is_hidden()): bad.append(s['slug'])
        if pg.evaluate('document.documentElement.scrollWidth')>390: over.append(s['slug'])
    t("8 Every school page opens with its own venues",not bad,str(bad))
    links=pg.evaluate('[...document.querySelectorAll(".venue .go,.src a,.btns a")].map(a=>a.href)')
    nomap=pg.evaluate('[...document.querySelectorAll(".venue")].filter(v=>!v.querySelector("a.go")||!v.querySelector("dd").textContent.trim()).length')
    nosrc=pg.evaluate('[...document.querySelectorAll(".view .src")].filter(x=>x.querySelectorAll("a").length<1).length')
    t("9 Every venue has a map link and every page links its sources",nomap==0 and nosrc==0 and all(l.startswith("https://") for l in links),f"{len(links)} links")
    # --- convenience features
    pg.goto(A+'#pacific-lutheran'); pg.wait_for_timeout(200); V='#v-pacific-lutheran'
    pg.click(V+' .sp[data-s="Football"]'); fb=pg.evaluate('[...document.querySelectorAll("'+V+' .venue")].filter(v=>!v.hidden).map(v=>v.dataset.venue)')
    pg.click(V+' .sp[data-s="Basketball"]'); bb=pg.evaluate('[...document.querySelectorAll("'+V+' .venue")].filter(v=>!v.hidden).map(v=>v.dataset.venue)')
    pk={}
    for slug,sport in (("saint-martins","Baseball"),("george-fox","Basketball")):
        pg.goto(A+'#'+slug); pg.wait_for_timeout(200); pg.click(f'#v-{slug} .sp[data-s="{sport}"]')
        pk[slug]=pg.evaluate('[...document.querySelectorAll("#v-'+slug+' .venue")].filter(v=>!v.hidden).map(v=>v.dataset.venue)')
    t("11 Sport picker shows only that sport's venue",fb==["Sparks Stadium"] and bb==["Olson Auditorium, Names Family Court"] and pk=={"saint-martins":["Saints Baseball Field"],"george-fox":["Miller Gymnasium, Wheeler Sports Center"]},str(fb)+str(bb)+str(pk))
    txt=pg.evaluate('vsShare(document.querySelector("'+V+' .venue:not([hidden])"))')
    t("12 Group-chat message has the school, sport, venue and parking","Pacific Lutheran basketball: Olson Auditorium" in txt and "Park: " in txt and "Where: " in txt and txt.endswith("\nhttps://williamalseth10.github.io/visiting-section/"),repr(txt[-60:]))
    dirs=pg.evaluate('[...document.querySelectorAll(".venue a.go")].map(a=>a.href)')
    t("13 Every venue has a one-tap Directions link",len(dirs)>=160 and all(d.startswith("https://www.google.com/maps/dir/?api=1&destination=") and len(d)>60 for d in dirs),str(len(dirs)))
    pg.goto(A); pg.wait_for_timeout(200); pg.select_option('#team','george-fox'); pg.wait_for_timeout(100)
    tr=pg.evaluate('[...document.querySelectorAll("#tripsb .row .n")].map(x=>x.textContent)'); h=pg.locator('#tripsh').text_content()
    pg.reload(); pg.wait_for_timeout(300); tr2=pg.evaluate('[...document.querySelectorAll("#tripsb .row .n")].map(x=>x.textContent)')
    t("14 Picking a team lists its 8 conference away trips and is remembered",len(tr)==8 and "George Fox" not in tr and "Linfield" in tr and h=="Away trips for George Fox families" and tr2==tr,str(tr))
    pg.click('#clearteam'); pg.wait_for_timeout(100)
    t("15 Change team clears the list",pg.locator('#trips').is_hidden() and pg.evaluate('document.getElementById("team").value')=="")
    hu=pg.evaluate('document.querySelectorAll(".view .headsup").length'); pb=pg.evaluate('document.querySelectorAll(".view .basic").length')
    t("16 Complete pages lead with a heads-up, partial pages are flagged",hu==34 and pb==12,f"{hu} {pb}")
    pg.set_viewport_size({'width':1280,'height':900}); pg.goto(A+'#willamette'); pg.wait_for_timeout(200); wide=pg.evaluate('document.documentElement.scrollWidth')<=1280 and pg.locator('#v-willamette .venue').first.is_visible()
    pg.emulate_media(color_scheme='dark'); pg.wait_for_timeout(100); bg=pg.evaluate('getComputedStyle(document.body).backgroundColor'); fg=pg.evaluate('getComputedStyle(document.body).color'); pg.emulate_media(color_scheme='light')
    t("17 Works on a laptop screen and in dark mode",wide and bg!=fg and bg=="rgb(13, 21, 17)",bg+" "+fg)
    pg.set_viewport_size({'width':390,'height':800})
    pg.goto(A); pg.wait_for_timeout(200); w=pg.evaluate('document.documentElement.scrollWidth')
    miss=[]
    for s in S:
        f=f'{ST}/{s["slug"]}/index.html'
        if not os.path.exists(f) or 'href="../"' not in open(f).read(): miss.append(s['slug'])
    hrefs=re.findall(r'class="row"[^>]*href="([^"]+)"',open(ST+'/index.html').read())
    miss+=[h for h in hrefs if not os.path.exists(f'{ST}/{h}index.html')]
    pg.goto('file://'+ST+'/whitman/index.html'); pg.wait_for_timeout(200)
    pg.goto(A+'#about'); pg.wait_for_timeout(150); ab=pg.locator('#v-about h1').is_visible(); pg.goto(A+'#privacy'); pg.wait_for_timeout(150); pr=pg.locator('#v-privacy h1').is_visible(); pg.goto(A+'#terms'); pg.wait_for_timeout(150); pr=pr and pg.locator('#v-terms h1').is_visible()
    miss+=[x for x in('about','privacy','terms','advertise') if not os.path.exists(f'{ST}/{x}/index.html')]+([] if ab and pr else ['about/privacy view'])
    t("10 Fits a phone screen, About, Privacy and Terms open, hosting files link up",w<=390 and not over and not miss and len(hrefs)==46 and not errs,f"overflow={over} missing={miss} errs={errs}")
    pg.goto(A); pg.wait_for_timeout(300); pg.select_option("#team","george-fox"); pg.screenshot(path='t1.png',full_page=True); pg.click("#clearteam"); pg.fill("#q",""); pg.click('.fd[data-d="D2"]'); pg.screenshot(path='t2.png',full_page=True)
    pg.goto(A+'#pacific-lutheran'); pg.wait_for_timeout(300); pg.click('#v-pacific-lutheran .sp[data-s="Baseball"]'); pg.screenshot(path='t3.png',full_page=True)
    b.close()
print(sum(r[1] for r in res),"of",len(res))
