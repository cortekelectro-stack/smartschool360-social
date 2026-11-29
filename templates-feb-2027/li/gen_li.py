import os,json
exec(open('gen3.py').read().split('P={}')[0])
H=H.replace('</head>','<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Mukta:wght@600;700;800&display=block"></head>')
def pg(body,cls='',bg=''): return H+f'<body class="{cls}" style="{bg}">{body}</body></html>'
P={}
W='smartschool360.co.in'
T=lambda top,txt,size=100,col='': f'<div class=abs style="left:80px;right:80px;top:{top}px;font:900 {size}px/0.95 Inter Tight;letter-spacing:-{size//25}px;{col}">{txt}</div>'
S=lambda top,txt,col='var(--mute)',right=80,size=30: f'<div class=abs style="left:80px;right:{right}px;top:{top}px;font:500 {size}px/1.4 Inter Tight;color:{col}">{txt}</div>'

# L1 which clock: departure board on paper
rows=[('Office wall clock','10:02','+2 min',0),('Staff room clock','09:58','−2 min',0),('Internet time','10:00:00','Bell rings',1)]
rr=''.join(f'<div style="display:flex;align-items:center;padding:30px 36px;border-top:2px solid #23251F"><span class=m style="flex:1;color:{"var(--lime)" if on else "#8D8F87"};font-size:20px">{l}</span><span style="font:700 {"64" if on else "58"}px Roboto Mono;color:{"var(--lime)" if on else "#F4F3EE"};{"" if on else "opacity:.55"}">{t}</span><span class=m style="width:190px;text-align:right;color:{"var(--lime)" if on else "#FF6B4A"};font-size:16px">{d}</span></div>' for l,t,d,on in rows)
P['l1-which-clock']=[pg(hd()+'<div class="abs m" style="left:80px;top:200px;color:var(--mute)">10:00 AM · Same school, three clocks</div>'+T(240,'Which clock<br>rings your bell?',104)
 +f'<div class=abs style="left:80px;right:80px;top:540px;background:var(--ink);border-radius:28px;overflow:hidden"><div class=m style="padding:24px 36px;color:#8D8F87;font-size:16px;display:flex"><span style="flex:1">Source</span><span>Time</span><span style="width:190px;text-align:right">Status</span></div>{rr}</div>'
 +S(1090,'Smart School 360 sets its time from the internet over Wi-Fi, so every bell follows the correct time, not the nearest wall clock.','var(--ink)',120)
 +ft('Free online demo',W,'color:var(--mute)'),bg='background:var(--paper)')]

# L2 myths: PDF document carousel (6 pages)
myths=[('Only big schools<br>need one.','Our Z2 model is built for small schools, with 2 speaker zones. Larger campuses pick Z4 or Z5.'),
       ('A power cut<br>stops the bells.','Inbuilt battery backup keeps every bell, prayer and announcement on schedule.'),
       ('Changing a timing<br>needs a technician.','Any bell can be edited on the 7-inch touchscreen in the office. A password keeps it safe.'),
       ('It needs internet<br>to work.','It runs standalone. Wi-Fi only sets the correct time and brings updates.')]
pages=[pg(hd('Smart School 360','color:#F4F3EE')+'<div class="abs m" style="left:80px;top:200px;color:var(--lime)">Myth vs fact · 6 pages</div>'
  +'<div class=abs style="left:60px;top:240px;font:900 520px/0.9 Inter Tight;letter-spacing:-30px;color:var(--lime)">4</div>'
  +T(760,'myths about<br>automatic<br>school bells.',104,'color:#F4F3EE')
  +ft('Swipe →','Cortek Electro','color:#8D8F87'),'dark',bg='background:#0B0C0A')]
for k,(m,f) in enumerate(myths):
    pages.append(pg(hd()+f'<div class="abs m" style="left:80px;top:200px;color:var(--mute)">Myth {k+1} of 4</div>'
     +f'<div class=abs style="left:80px;right:80px;top:250px;font:900 92px/1 Inter Tight;letter-spacing:-3px;color:#A5A79F;text-decoration:line-through;text-decoration-color:var(--red);text-decoration-thickness:7px">{m}</div>'
     +f'<div class=abs style="left:80px;right:80px;top:640px;background:var(--lime);border-radius:28px;padding:50px 50px 56px"><div class=m style="font-size:18px">Fact</div><div style="margin-top:22px;font:700 50px/1.22 Inter Tight;letter-spacing:-1px">{f}</div></div>'
     +ft(f'{k+2:02d} / 06',W,'color:var(--mute)'),bg='background:var(--paper)'))
pages.append(pg(hd()+'<div class="abs m" style="left:80px;top:200px;color:var(--ink)">Heard another one?</div>'+T(240,'Which myth did<br>your school<br>hear first?',100)
  +'<div class=abs style="left:80px;right:80px;top:640px;height:430px;border-radius:32px;background:var(--ink);padding:50px"><div class=m style="color:#8D8F87;font-size:18px">Myth 5 of 4</div><div style="margin-top:40px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,#55574F 0 26px,transparent 26px 40px)"></div><div style="margin-top:80px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,#55574F 0 26px,transparent 26px 40px);width:70%"></div><div class=m style="margin-top:80px;color:var(--lime);font-size:20px">Your turn →</div></div>'
  +S(1110,'Tell us in the comments. We will answer it honestly.','var(--ink)')
  +ft('06 / 06',W,'color:var(--ink)'),bg='background:var(--lime)'))
P['l2-four-myths']=pages

# L3 last-classroom test: quote, dark
P['l3-last-classroom-test']=[pg(hd('Smart School 360','color:#F4F3EE')+'<div class="abs m" style="left:80px;top:200px;color:var(--lime)">A 2-minute test for principals</div>'
 +T(240,'The last-<br>classroom test.',112,'color:#F4F3EE')
 +'<div class=abs style="left:80px;right:80px;top:530px;display:grid;grid-template-columns:repeat(3,1fr);gap:18px">'
 +''.join(f'<div style="border:2px solid #2A2C26;border-radius:24px;padding:30px 28px;height:200px"><div class=m style="color:var(--lime);font-size:16px">0{i+1}</div><div style="margin-top:18px;font:800 38px/1.05 Inter Tight;color:#F4F3EE;letter-spacing:-1px">{t}</div></div>' for i,t in enumerate(['Last classroom','Far corridor','Playground']))+'</div>'
 +'<div class=abs style="left:80px;right:80px;top:820px;background:#F4F3EE;border-radius:28px;padding:54px 54px"><div style="font:500 54px/1.25 Fraunces;color:var(--ink)">“The earlier problem of not being able to hear announcements has been completely solved.”</div>'
 +'<div class=m style="margin-top:26px;color:var(--mute);font-size:16px">Nrusinha High School, Sangvi, Pune · Feedback letter</div></div>'
 +ft('Free online demo',W,'color:#8D8F87'),'dark',bg='background:#0B0C0A')]

# L4 two shifts: lime with two boards
am=[('07:00','FIRST BELL'),('07:15','PERIOD 1'),('09:35','RECESS'),('12:15','DISMISSAL')]
pm=[('12:30','FIRST BELL'),('12:45','PERIOD 1'),('15:05','RECESS'),('17:45','DISMISSAL')]
def board(t,items): return f'<div style="background:var(--ink);border-radius:24px;overflow:hidden"><div class=m style="padding:22px 28px;color:var(--lime);font-size:16px">{t}</div>'+''.join(f'<div style="display:flex;gap:22px;padding:16px 28px;border-top:2px solid #23251F"><span style="font:700 32px Roboto Mono;color:var(--lime)">{a}</span><span style="font:700 26px Roboto Mono;color:#F4F3EE;letter-spacing:1px;padding-top:4px">{b}</span></div>' for a,b in items)+'</div>'
P['l4-two-shifts']=[pg(hd()+'<div class="abs m" style="left:80px;top:200px;color:var(--ink)">For two-shift schools</div>'+T(240,'Two shifts.<br>One timetable.',108)
 +f'<div class=abs style="left:80px;right:80px;top:530px;display:grid;grid-template-columns:1fr 1fr;gap:22px">{board("Morning shift",am)}{board("Afternoon shift",pm)}</div>'
 +S(1000,'Example timings. Every bell for both shifts is programmed once, then runs on its own from first bell to last.','var(--ink)',120)
 +ft('Smart School 360',W,'color:var(--ink)'),bg='background:var(--lime)')]

# L5 Shivaji Jayanti
P['l5-shivaji-jayanti']=[pg(hd()+'<div class="abs m" style="left:80px;top:250px;color:var(--mute)">19 February 2027 · शिवजयंती</div>'
 +'<div class=abs style="left:80px;right:80px;top:300px;font:800 96px/1.18 Mukta;color:var(--ink)">छत्रपती शिवाजी महाराज<br>जयंतीच्या हार्दिक शुभेच्छा!</div>'
 +T(620,'Happy Shivaji<br>Maharaj Jayanti.',88)
 +S(850,'Remembering the courage, discipline and vision of Chhatrapati Shivaji Maharaj.','var(--mute)',220)
 +'<svg class=abs style="right:90px;top:960px" width="230" height="260" viewBox="0 0 420 560"><rect x="40" y="0" width="14" height="560" rx="7" fill="#0B0C0A"/><path d="M54 20 L400 120 L210 160 L400 250 L54 300 Z" fill="#FF8A1E"/></svg>'
 +ft('Cortek Electro',W,'color:var(--mute)'),bg='background:#fff')]

manifest={}
for post,slides in P.items():
    os.makedirs(f'out/{post}',exist_ok=True); manifest[post]=[]
    for k,html in enumerate(slides,1):
        name='post' if len(slides)==1 else f'page-{k:02d}'
        open(f'{name}__{post}.html','w').write(html); manifest[post].append(name)
json.dump(manifest,open('manifest.json','w'))
