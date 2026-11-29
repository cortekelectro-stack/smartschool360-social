import os,json
exec(open('gen.py').read().split('P={}')[0])
DEV='<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Mukta:wght@500;700;800&display=block">'
_page=page
def page(cls,body,grain=True): return _page(cls,body,grain).replace('</head>',DEV+'</head>')
P={}
BC="'Barlow Condensed'"


def cta2(i,n,eyebrow,title,lines,size=138):
    ls=''.join(f'<div style="display:flex;align-items:center;gap:24px;padding:24px 0;border-top:3px solid rgba(11,9,7,.14)"><span style="flex:none;width:58px;height:58px;border-radius:16px;background:var(--ink);color:var(--lime);display:flex;align-items:center;justify-content:center;font:800 34px {BC}">{k+1}</span><span style="font:800 50px/1 {BC}">{t}</span></div>' for k,t in enumerate(lines))
    return page('lime', top(cnt(i,n))+f'<div class=eyebrow>{eyebrow}</div><div class="title h" style="font-size:{size}px">{title}</div><div style="position:absolute;left:var(--m);right:var(--m);top:560px">{ls}</div><div class=cta><div class=l>Book a free online demo<small>WhatsApp 98349 75938</small></div><span class=btn>smartschool360.co.in</span></div>')

# ---------- 1. Which clock is right? (single) ----------
def face(h,m,size=250,ring='#fff',hand='#fff',accent='var(--lime)'):
    ha=(h%12)*30+m*0.5; ma=m*6
    ticks=''.join(f'<line x1="0" y1="-88" x2="0" y2="{-78 if i%3 else -70}" stroke="{ring}" stroke-width="{3 if i%3 else 6}" transform="rotate({i*30})"/>' for i in range(12))
    return (f'<svg width="{size}" height="{size}" viewBox="-100 -100 200 200"><circle r="94" fill="none" stroke="{ring}" stroke-opacity=".35" stroke-width="5"/>{ticks}'
            f'<line x1="0" y1="10" x2="0" y2="-46" stroke="{hand}" stroke-width="9" stroke-linecap="round" transform="rotate({ha})"/>'
            f'<line x1="0" y1="14" x2="0" y2="-72" stroke="{accent}" stroke-width="5" stroke-linecap="round" transform="rotate({ma})"/>'
            f'<circle r="8" fill="{accent}"/></svg>')
clocks=[('Office','10:02',10,2,0),('Staff room','09:58',9,58,0),('Your phone','10:00',10,0,1)]
cc=''.join(f'<div style="background:{"var(--lime);color:var(--ink)" if on else "#171411"};border:2px solid {"transparent" if on else "#24201C"};border-radius:28px;padding:30px 20px 30px;text-align:center">'
           f'{face(h,m,250,"#0B0907" if on else "#fff","#0B0907" if on else "#fff","#0B0907" if on else "var(--lime)")}'
           f'<div style="margin-top:18px;font:800 72px/1 {BC};letter-spacing:-1px">{t}</div><div style="margin-top:8px;font:700 19px Barlow;letter-spacing:3px;text-transform:uppercase;opacity:.7">{l}</div></div>' for l,t,h,m,on in clocks)
P['post-1-which-clock']=[page('dark',top(chip('For principals'))
 +'<div class=eyebrow>Three clocks, one school</div><div class="title h" style="font-size:132px">Which one rings<br><span>your bell?</span></div>'
 +f'<div style="position:absolute;left:var(--m);right:var(--m);top:590px;display:grid;grid-template-columns:repeat(3,1fr);gap:20px">{cc}</div>'
 +'<div style="position:absolute;left:var(--m);right:var(--m);top:1075px;font:500 34px/1.4 Barlow;color:#BDB7AF">Smart School 360 <b style="color:#fff">sets its time from the internet</b> over Wi-Fi. Every bell follows the right time, not the nearest wall clock.</div>'
 +bottom(1,1,'#fff',URL))]

# ---------- 2. 4 myths carousel ----------
n=6
myths=[('Only big schools<br>need one.','Our Z2 model is built for small schools, with 2 speaker zones. Bigger campuses pick Z4 or Z5.','Z2 · Z4 · Z5'),
       ('Power cut =<br>no bells.','Inbuilt battery backup keeps every bell, prayer and announcement on schedule.','Battery backup'),
       ('Changing a timing<br>needs a technician.','Edit any bell on the 7-inch touchscreen in your office. A password keeps it safe.','Touchscreen + password'),
       ('It needs internet<br>to work.','It runs standalone. Wi-Fi only sets the correct time and brings updates.','Runs standalone')]
x='<svg width=46 height=46 viewBox="0 0 46 46"><path d="M10 10l26 26M36 10L10 36" stroke="currentColor" stroke-width="6" stroke-linecap="round"/></svg>'
ok='<svg width=46 height=46 viewBox="0 0 46 46"><path d="M9 24l9 9 19-21" stroke="currentColor" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def myth(i,k,m,f,tag):
    th='light' if k%2==0 else 'dark'
    mc='#B23A2A' if th=='light' else '#FF7A5C'
    return page(th, top(cnt(i,n))
      +f'<div class=eyebrow>Myth {k+1} of 4</div>'
      +f'<div style="position:absolute;left:var(--m);right:var(--m);top:250px;display:flex;gap:22px;align-items:center;color:{mc};font:700 22px Barlow;letter-spacing:4px">{x}MYTH</div>'
      +f'<div class=h style="position:absolute;left:var(--m);right:var(--m);top:320px;font-size:124px;opacity:.5;text-decoration:line-through;text-decoration-thickness:8px;text-decoration-color:{mc}">{m}</div>'
      +f'<div style="position:absolute;left:var(--m);right:var(--m);top:700px;border-radius:32px;padding:56px 52px 60px;background:{"var(--ink);color:#fff" if th=="light" else "var(--lime);color:var(--ink)"}">'
      +f'<div style="display:flex;gap:22px;align-items:center;color:{"var(--lime)" if th=="light" else "var(--ink)"};font:700 22px Barlow;letter-spacing:4px">{ok}FACT</div>'
      +f'<div style="margin-top:26px;font:600 52px/1.28 Barlow">{f}</div>'
      +f'<div style="margin-top:34px"><span class=chip style="background:{"var(--lime);color:var(--ink)" if th=="light" else "var(--ink);color:var(--lime)"}">{tag}</span></div></div>'
      +bottom(i,n,'var(--ink)' if th=='light' else '#fff',nxt()), grain=th!='light')
big4='<div class=circle style="right:80px;top:190px;width:400px;height:400px"><div class=n>4</div><div class=l>Myths</div></div>'
P['post-2-four-myths']=[cover_graphic(1,n,'Myth vs fact','4 myths about<br><span>automatic<br>school bells</span>','We hear these on almost every first call. <b>Here is what is actually true.</b>',big4,top_px=640,size=140)]+[myth(k+2,k,*mm) for k,mm in enumerate(myths)]+[cta2(6,n,'Myths busted','The short<br>version.',['A model for small schools','Bells ring through power cuts','You edit timings yourself','Runs without internet'])]

# ---------- 3. Last-classroom test (single, AI photo cover) ----------
chk=''.join(f'<div style="display:flex;align-items:center;gap:18px;padding:18px 26px;border-radius:22px;background:#171411;border:2px solid #2a2622"><span style="flex:none;width:44px;height:44px;border-radius:12px;border:3px solid var(--lime)"></span><span style="font:800 38px {BC}">{t}</span></div>' for t in ['The last classroom','The far corridor','The playground'])
rooms=''.join(f'<div style="position:absolute;left:{80+k*118}px;top:300px;width:106px;height:150px;border-radius:14px;background:{"#171411" if k<7 else "var(--lime)"};border:2px solid {"#2a2622" if k<7 else "var(--lime)"};display:flex;align-items:flex-end;justify-content:center;padding-bottom:14px;font:800 30px {BC};color:{"rgba(255,255,255,%.2f)"%(1-k*0.11) if k<7 else "var(--ink)"}">{k+1}</div>' for k in range(8))
waves=''.join(f'<div style="position:absolute;left:{132-r}px;top:{560-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;border:4px solid rgba(163,207,68,{max(0.06,0.7-j*0.11):.2f})"></div>' for j,r in enumerate([40,100,170,250,340,440,560]))
spk='<div style="position:absolute;left:100px;top:528px;width:64px;height:64px;border-radius:18px;background:var(--lime);display:flex;align-items:center;justify-content:center"><svg width=36 height=36 viewBox="0 0 24 24"><path d="M3 9v6h4l5 4V5L7 9H3z" fill="#0B0907"/><path d="M16 8a5 5 0 010 8M19 5a9 9 0 010 14" stroke="#0B0907" stroke-width="2" fill="none" stroke-linecap="round"/></svg></div>'
plan=('<div style="position:absolute;left:0;right:0;top:250px;height:420px;overflow:hidden">'
 +'<div style="position:absolute;left:80px;right:80px;top:470px;height:4px;background:#24201C"></div>'
 +waves.replace('top:','top:').replace('560-','310-')+'</div>')
P['post-3-last-classroom-test']=[page('dark',top(chip('Try this tomorrow'))
 +'<div class=eyebrow style="top:200px">Office speaker &#8594; far corridor</div>'
 +rooms
 +'<div style="position:absolute;left:0;right:0;top:470px;height:260px;overflow:hidden">'+''.join(f'<div style="position:absolute;left:{132-r}px;top:{90-r}px;width:{2*r}px;height:{2*r}px;border-radius:50%;border:4px solid rgba(163,207,68,{max(0.05,0.75-j*0.12):.2f})"></div>' for j,r in enumerate([40,110,200,300,420,560,720]))+'</div>'
 +spk.replace('top:528px','top:528px')
 +'<div style="position:absolute;left:190px;top:545px;font:700 19px Barlow;letter-spacing:3px;color:var(--lime)">OFFICE</div>'
 +'<div style="position:absolute;right:80px;top:470px;font:700 19px Barlow;letter-spacing:3px;color:var(--lime)">ROOM 8 · CAN THEY HEAR IT?</div>'
 +'<div class=copy style="top:680px"><div class=h style="font-size:116px">Can the last<br>classroom <span>hear<br>your bell?</span></div></div>'
 +'<div style="position:absolute;left:var(--m);right:var(--m);top:1045px;font:500 30px/1.4 Barlow;color:#BDB7AF">When the next bell rings, stand here and listen:</div>'
 +f'<div style="position:absolute;left:var(--m);right:var(--m);top:1105px;display:grid;grid-template-columns:repeat(3,1fr);gap:12px">'+''.join(f'<div style="display:flex;align-items:center;gap:14px;padding:20px 20px;border-radius:20px;background:#171411;border:2px solid #2a2622"><span style="flex:none;width:36px;height:36px;border-radius:10px;border:3px solid var(--lime)"></span><span style="font:800 32px/1 {BC}">{t}</span></div>' for t in ['Last classroom','Far corridor','Playground'])+'</div>'
 +bottom(1,1,'#fff',URL))]

# ---------- 4. Recess sound poll (single, lime) ----------
po=[('1','🔔','The classic bell','Short, sharp, everyone knows it.'),('2','🎵','A short tune','A few seconds of music.'),('3','🗣️','A voice','“Recess time. Please wash your hands.”')]
pr=''.join(f'<div style="display:flex;align-items:center;gap:30px;padding:30px 36px;border-radius:28px;background:{"var(--ink);color:#fff" if k==1 else "rgba(255,255,255,.55)"}"><span style="font:800 110px/.8 {BC};width:70px;color:{"var(--lime)" if k==1 else "var(--ink)"}">{a}</span><span style="font-size:60px">{e}</span><div><div style="font:800 52px/1 {BC}">{t}</div><div style="margin-top:8px;font:500 25px/1.3 Barlow;opacity:.72">{d}</div></div></div>' for k,(a,e,t,d) in enumerate(po))
P['post-4-recess-sound']=[page('lime',top(chip('Reply with a number').replace('chip o','chip" style="background:var(--ink);color:var(--lime)'))
 +'<div class=eyebrow>Quick poll</div><div class="title h" style="font-size:132px">Recess time.<br>What should play?</div>'
 +f'<div style="position:absolute;left:var(--m);right:var(--m);top:540px;display:grid;gap:18px">{pr}</div>'
 +'<div style="position:absolute;left:var(--m);right:var(--m);top:1150px;font:500 27px/1.4 Barlow">Any of these can be set for any bell, with your own audio.</div>'
 +'<div class=bottom><span style="font:700 22px Barlow;letter-spacing:2px">REPLY <b>1, 2 OR 3</b> IN THE COMMENTS</span><span style="font:700 20px Barlow;letter-spacing:3px;opacity:.7">SMARTSCHOOL360.CO.IN</span></div>',grain=False)]

# ---------- 5. Two shifts, one system (carousel 3) ----------
n=3
am=[('07:00','First bell'),('07:05','Prayer'),('07:15','Period 1'),('09:35','Recess'),('12:15','Dismissal')]
pm=[('12:30','First bell'),('12:35','Prayer'),('12:45','Period 1'),('15:05','Recess'),('17:45','Dismissal')]
def col(title,items,dark):
    rs=''.join(f'<div style="display:flex;gap:20px;padding:16px 0;border-top:2px solid {"#2a2622" if dark else "#EEEBE6"}"><span style="width:110px;font:700 32px Barlow;color:{"var(--lime)" if dark else "var(--olive)"}">{t}</span><span style="font:800 36px {BC}">{a}</span></div>' for t,a in items)
    return f'<div style="background:{"var(--ink);color:#fff" if dark else "#fff"};border-radius:28px;padding:34px 34px 20px;box-shadow:0 18px 40px rgba(11,9,7,.07)"><div style="font:700 19px Barlow;letter-spacing:4px;color:{"var(--lime)" if dark else "var(--olive)"};margin-bottom:18px">{title}</div>{rs}</div>'
P['post-5-two-shifts']=[
 cover_graphic(1,n,'For two-shift schools','Two shifts.<br><span>One bell system.</span>','Primary in the morning, secondary after lunch? <b>Every bell for both shifts runs from one timetable.</b>','''<div style="position:absolute;left:0;top:0;width:540px;height:760px;background:linear-gradient(180deg,#1b1810,#0B0907)"></div><div style="position:absolute;left:540px;top:0;width:540px;height:760px;background:linear-gradient(180deg,#14170d,#0B0907)"></div>
<div style="position:absolute;left:150px;top:300px;width:240px;height:240px;border-radius:50%;background:var(--lime);box-shadow:0 0 120px rgba(163,207,68,.45)"></div>
<div style="position:absolute;left:150px;top:420px;width:240px;height:200px;background:linear-gradient(180deg,rgba(11,9,7,0),#0B0907 60%)"></div>
<div style="position:absolute;left:690px;top:300px;width:240px;height:240px;border-radius:50%;border:10px solid var(--lime)"></div>
<div style="position:absolute;left:540px;top:180px;width:3px;height:500px;background:#2a2622"></div>
<div style="position:absolute;left:80px;top:620px;font:800 92px/1 'Barlow Condensed';color:#fff">07:00</div><div style="position:absolute;left:80px;top:715px;font:700 19px Barlow;letter-spacing:4px;color:var(--lime)">MORNING SHIFT</div>
<div style="position:absolute;left:620px;top:620px;font:800 92px/1 'Barlow Condensed';color:#fff">12:30</div><div style="position:absolute;left:620px;top:715px;font:700 19px Barlow;letter-spacing:4px;color:var(--lime)">AFTERNOON SHIFT</div>''',top_px=840,size=140),
 page('light',top(cnt(2,n))+'<div class=eyebrow>An example two-shift day</div><div class="title h" style="font-size:118px">Set once.<br><span>Both shifts covered.</span></div>'
  +f'<div style="position:absolute;left:var(--m);right:var(--m);top:520px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{col("MORNING SHIFT",am,0)}{col("AFTERNOON SHIFT",pm,1)}</div>'
  +'<div style="position:absolute;left:var(--m);right:var(--m);top:1110px;font:500 27px/1.4 Barlow;color:#6B655E">Example timings. <b style="color:var(--ink)">We program your real ones</b> at installation, then you can edit any bell on the touchscreen.</div>'
  +bottom(2,n,'var(--ink)',nxt()),grain=False),
 cta2(3,n,'No one on bell duty, all day','12 hours.<br>Zero reminders.',['Both shifts in one timetable','Programmed by us at install','Edit any bell on the touchscreen','Runs every school day on its own'])]

# ---------- 6. Shivaji Maharaj Jayanti ----------
flag='''<svg style="position:absolute;right:70px;top:150px" width="420" height="560" viewBox="0 0 420 560">
<rect x="40" y="0" width="12" height="560" rx="6" fill="#8C867F"/>
<path d="M52 20 L400 120 L210 160 L400 250 L52 300 Z" fill="#FF8A1E"/>
<path d="M52 20 L400 120 L210 160 L400 250 L52 300 Z" fill="url(#g)" opacity=".35"/>
<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".0"/><stop offset="1" stop-color="#7a2e00"/></linearGradient></defs></svg>'''
P['post-6-shivaji-jayanti']=[page('dark',flag+top('<span></span>')
 +'<div class=eyebrow style="top:690px">19 February 2027 · शिवजयंती</div>'
 +'<div style="position:absolute;left:var(--m);right:var(--m);top:745px;font:800 92px/1.18 Mukta;color:#fff">छत्रपती शिवाजी महाराज<br>जयंतीच्या <span style="color:#FF8A1E">हार्दिक शुभेच्छा!</span></div>'
 +'<div style="position:absolute;left:var(--m);right:var(--m);top:1010px;font:500 32px/1.4 Barlow;color:#BDB7AF;max-width:840px">Saluting the courage, discipline and vision of Chhatrapati Shivaji Maharaj. Wishing every school a proud Shivjayanti.</div>'
 +'<div class=bottom><span style="font:700 20px Barlow;letter-spacing:3px;color:#8C867F">FROM ALL OF US AT CORTEK ELECTRO</span><span style="font:700 20px Barlow;letter-spacing:3px;color:var(--lime)">19 · 02 · 2027</span></div>')]

manifest={}
for post,slides in P.items():
    os.makedirs(f'out/{post}',exist_ok=True); manifest[post]=[]
    for k,html in enumerate(slides,1):
        name='post' if len(slides)==1 else f'slide-{k:02d}'
        open(f'{name}__{post}.html','w').write(html); manifest[post].append(name)
json.dump(manifest,open('manifest.json','w'))
