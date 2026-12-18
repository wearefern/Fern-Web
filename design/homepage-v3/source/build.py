from pathlib import Path
HERE=Path(__file__).resolve().parent
import base64,json,html,re,sys
B=lambda p:base64.b64encode(open(p,'rb').read()).decode()
s=open(HERE/'src.html').read()
F=str(HERE/'assets/fonts')+'/'; M=str(HERE/'assets/media')+'/'
logo='data:image/png;base64,'+B(M+'fern-logo.png')
fav={n:'data:image/png;base64,'+B(M+f'fern-favicon-{n}.png') for n in (16,32,48,180)}
vids={k:f'/assets/media/nature-{k}.webm' for k in ['morning','afternoon','evening','night']}
import shutil
OUTD=HERE.parent/'assets'
shutil.copytree(HERE/'assets'/'fonts',OUTD/'fonts',dirs_exist_ok=True)
(OUTD/'media').mkdir(parents=True,exist_ok=True)
for k in vids: shutil.copy(M+f'nature-{k}.webm',OUTD/'media'/f'nature-{k}.webm')
NW=lambda t:re.sub(r'(\w+-\w+)',r'<span class="nw">\1</span>',t)
SV=[('Strategy','Discovery, requirements shaping, delivery planning, and architecture direction that narrow the path from business need to buildable scope.',['Discovery workshops','Requirements shaping','Architecture direction','Roadmap definition','Delivery planning','Technical due diligence']),
('Design','Product UX, systems thinking, and interface refinement that remove ambiguity before implementation effort scales.',['Product UX','Design systems','Interface direction','User journeys','Interaction patterns','Experience audits']),
('Engineering','Custom platforms, internal systems, APIs, and frontend applications built with maintainability, performance, and release discipline in mind.',['Web applications','Internal tools','API design','Platform architecture','Automation workflows','Frontend systems']),
('Operations','Integrations, cloud-aligned workflows, QA hardening, and post-launch support that keep products reliable as teams and demands grow.',['Cloud integration','Release hardening','Performance tuning','Accessibility QA','Analytics feedback loops','Embedded support'])]
svc=''.join(f'<article class="svc rv" id="svc-{n.lower()}" aria-labelledby="sv{i}"><span class="rule" aria-hidden="true"></span><i class="svc-a" aria-hidden="true"></i><span class="svc-i" aria-hidden="true">1.{i+1}</span><div class="svc-c"><h3 class="svc-n" id="sv{i}">{n}</h3><p class="svc-d">{NW(d)}</p><ul class="caps" aria-label="{n} capabilities">'+''.join(f'<li>{t}</li>' for t in tags)+'</ul></div></article>' for i,(n,d,tags) in enumerate(SV))
ST=[('Discover','We align on the product goal, business constraints, users, and the shortest path to a useful release.',[('Scope','We define the problem, success metric, and release boundary.'),('Risk','We surface technical and product unknowns before build work expands.')]),
('Design','We shape the experience, define system behavior, and remove ambiguity before engineering effort scales.',[('Flow','We map user journeys, screens, and edge cases that affect delivery.'),('System','We align interface rules and component behavior before implementation.')]),
('Build','We implement the product with clear architecture, tight feedback loops, and production-focused engineering.',[('Delivery','We ship in small validated slices instead of hiding progress in long phases.'),('Quality','We keep performance, maintainability, and release safety in view from day one.')]),
('Refine','We optimize, stabilize, and iterate after launch so the product keeps improving as the business grows.',[('Learning','We use usage signals and stakeholder feedback to guide the next decisions.'),('Hardening','We improve reliability, polish rough edges, and remove friction after launch.')])]
steps=''.join(f'<li class="st rv" style="--d:{i*110}"><span class="rule" aria-hidden="true"></span><canvas class="st-f" aria-hidden="true"></canvas><p class="st-k">Stage {i+1}</p><h3 class="st-n">{t}</h3><p class="st-d">{NW(d)}</p><div class="st-dl">'+''.join(f'<details><summary><span>{a}</span><i aria-hidden="true"></i></summary><p>{NW(b)}</p></details>' for a,b in pts)+'</div></li>' for i,(t,d,pts) in enumerate(ST))
INS=[('Article','Keep product interfaces responsive as usage grows','/insights/optimizing-your-react-application-for-the-inp'),
('Talk','Designing motion without slowing down product workflows','/insights/animating-the-ui-with-performance-in-mind'),
('Talk','Frontend architecture choices that stay maintainable','/insights/rethinking-ui-building-strategies-sfi-2024')]
ins=''.join(f'<a class="ins rv" style="--d:{i*90}" href="{h}"><i class="ins-bg" aria-hidden="true"></i><span class="ins-k">{k}</span><span class="ins-t">{t}</span><span class="ins-r" aria-hidden="true">Read</span></a>' for i,(k,t,h) in enumerate(INS))
labels=''.join(f'<a class="lbl" href="#svc-{n.lower()}" tabindex="-1" aria-hidden="true"><b>{c}</b><span>{n}</span></a>' for c,n in zip('abcd',['Strategy','Design','Engineering','Operations']))
import random
rnd=random.Random(7);bars=''.join(f'<i style="width:{rnd.choice([1,1,2,2,3,4])}px;--d:{i*18}"></i>' for i in range(34))
rep={'{{SPRINGS}}':open(HERE/'springs.css').read(),'{{LOGO}}':logo,'{{FAVSVG}}':'data:image/svg+xml;base64,'+B(M+'fern-favicon.svg'),'{{FAV16}}':fav[16],'{{FAV32}}':fav[32],'{{FAV48}}':fav[48],'{{FAV180}}':fav[180],'{{VIDEOS}}':json.dumps(vids),'{{LENIS}}':open(HERE/'lenis.js').read().replace('</script','<\\/script'),
'{{FERNJS}}':open(HERE/'fern.js').read(),'{{SERVICES}}':svc,'{{STEPS}}':steps,'{{INSIGHTS}}':ins,'{{LABELS}}':labels,'{{INTROJS}}':open(HERE/'intro.js',encoding='utf-8').read()}
for k,v in rep.items():
    assert k in s,k; s=s.replace(k,v)
assert '{{' not in s
out=sys.argv[1] if len(sys.argv)>1 else str(HERE.parent/'index.html')
open(out,'w').write(s); print(len(s)//1024,'KB')
import runpy; runpy.run_path(str(HERE/'pages.py'))
