"""Generate the static portfolio from the shared layout and editable content."""
from pathlib import Path
import json,html
P=Path(__file__).resolve().parents[1]
D=json.loads((P/'content/site.json').read_text())
profile=D['profile']
E=html.escape
nav=[('about.html','About Me'),('journey.html','Academic Journey'),('research.html','Research & Publications'),('experience.html','Professional Experience'),('skills.html','Technical Skills'),('notebook.html','Notebook')]
def layout(file,title,body,dark=False,maps=False,scripts=()):
 links=''.join(f'<a href="{f}"'+(' aria-current="page"' if f==file else '')+'>'+E(n)+'</a>' for f,n in nav)
 if file=='cv.html': cv=' aria-current="page"'
 else: cv=''
 map_css='<link rel="stylesheet" href="https://unpkg.com/maplibre-gl@6.23.1/dist/maplibre-gl.css">' if maps else ''
 extra=''.join(f'<script {"type=module" if module else "defer"} src="assets/{name}"></script>' for name,module in scripts)
 return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="description" content="Newsha Modjrian — doctoral researcher in urban climate, mobility and accessibility."><meta name="robots" content="noindex"><title>{E(title)} | Newsha Modjrian</title><link rel="icon" href="assets/icon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/site.css">{map_css}<script defer src="assets/site.js"></script>{extra}</head><body{' class="dark"' if dark else ''}><a class="skip" href="#main">Skip to content</a><header class="site-header"><div class="container top"><a class="brand" href="index.html" aria-label="Newsha Modjrian — home"><span class="monogram">nm.</span><span class="brandname">Newsha Modjrian</span></a><button class="menu" aria-expanded="false" aria-controls="navigation">Menu +</button><nav id="navigation" aria-label="Main navigation">{links}<a class="cv-link" href="cv.html"{cv}>CV ↗</a></nav></div></header><main id="main">{body}</main><footer class="site-footer"><div class="container footer-grid"><div><div class="label">Contact</div><h2>Let's talk<br><i>research.</i></h2></div><div class="contact"><a href="mailto:{E(profile['email'])}">Email ↗</a><a href="{E(profile['profile'])}">Aalto research profile ↗</a><a href="{E(profile['linkedin'])}">LinkedIn ↗</a><a href="{E(profile['orcid'])}">ORCID ↗</a></div><div class="footnote">Newsha Modjrian · Personal research portfolio · Working draft</div></div></footer></body></html>'''
def write(file,title,body,dark=False,maps=False,scripts=()):
 (P/file).write_text(layout(file,title,body,dark,maps,scripts))
def intro(label,title,body):return f'<section class="container intro-page"><div><div class="label">{E(label)}</div><h1>{title}</h1></div><p>{body}</p></section>'
def head(label,title,p=''):return f'<div class="section-heading"><div><div class="label">{label}</div><h2>{title}</h2></div><p>{p}</p></div>'
def chips(items):return '<div class="chips">'+''.join(f'<span class="chip">{E(s)}</span>' for s in items)+'</div>'
def news():return ''.join(f'<article class="news-row"><div class="label">{E(n["date"])}<br>{E(n["type"])}</div><div><h3>{E(n["title"])}</h3><p>{E(n["summary"])}</p></div><a href="{E(n["url"])}">Source ↗</a></article>' for n in D['news'])
def pubs():return ''.join(f'<article class="output" data-type="{E(p["type"])}"><div class="label">{p["year"]}<br>{E(p["type"])}</div><div><h3>{E(p["title"])}</h3><p>{E(p["citation"])}</p></div><a href="{E(p["url"])}">{E(p["link"])} ↗</a></article>' for p in D['publications'])
themes = D['research']['themes']
def theme(n,p):return f'<article class="theme"><h3>{E(n)}</h3><p>{E(p)}</p></article>'

# Landing: the original interactive exploded drawing, expanded with conceptual climatic contours.
viz=(P/'content/city-layers.html').read_text()
home=f'''<section class="container homepage-hero"><div class="hero-copy"><div class="label">Doctoral researcher · Aalto University</div><h1>Newsha<br>Modjrian.</h1><p class="hero-sub">Cities in motion.</p><p>Exploring the relationships between urban climate, sustainable mobility, accessibility and environmental exposure through spatial analysis and modelling.</p><div class="hero-actions"><a class="btn" href="research.html">Research &amp; Publications ↘</a><a class="btn outline" href="cv.html">Academic CV ↗</a></div></div><div class="city-visual"><div id="city-layer-view">{viz}</div></div></section>
<div class="paper-zone">
<section class="container section">{head('Selected research themes','Reading the <i>city.</i>')}
<div class="themes">{''.join(theme(*item) for item in themes[:4])}</div></section>
<section class="container section">{head('Research outputs','Selected <i>publications.</i>')}{pubs()}
<a class="plain" href="research.html#publications">Browse publications ↗</a></section>
<section class="container section">{head('Academic updates','Latest <i>news.</i>','Selected announcements and milestones.')} {news()}<a class="plain" href="research.html#news">More academic updates ↗</a></section></div>'''
write('index.html','Research portfolio',home,True,False,[('city-layers.js',False)])
about=intro('About me','The person<br><i>behind the science.</i>','My research is grounded in spatial thinking and curiosity about how people inhabit, experience and move through cities.')
about+='''<section class="container section split"><div class="prose"><h2>Newsha Modjrian</h2><p>I am a doctoral researcher in Geoinformatics at Aalto University in the Department of Built Environment. My research interests include urban climate, sustainable mobility, accessibility, active travel, environmental exposure and spatial modelling.</p><p>My path began with urban planning and design in Iran, continued through the Erasmus Mundus MUrCS programme and brought me to doctoral research in Finland.</p><p>Travel, sketching, plants, baking and cooking are part of my life beyond research.</p><p class="status">Draft biography · first-person wording and details to review.</p><a class="plain" href="journey.html">Explore my academic journey ↗</a></div><div class="portrait-placeholder"><div><span class="label">Portrait</span><p>Reserved for your selected photograph.</p></div></div></section>'''
about+=f'''<section class="container section">{head('Creative archive','From spaces<br>to <i>places.</i>','My earlier design work offers a different scale of spatial thinking.')}<div class="split"><a href="design.html"><img src="assets/cafe-entry.webp" alt="Original Arch Café interior visualisation from Newsha's 2020 project"></a><div class="prose"><h3 style="font-size:35px">Arch Café · 2020</h3><p>Interior architecture exploring a space for architects and planners to meet, work and exchange ideas.</p><a class="plain" href="design.html">View design archive ↗</a></div></div></section>'''
write('about.html','About Me',about)
world=(P/'content/world-paths.html').read_text()
def story(config,academic=False):
 data=json.dumps(config,ensure_ascii=False).replace('</','<\/')
 chapters=''
 for i,c in enumerate(config['chapters']):
  source=f'<a class="source" href="{E(c["source"])}">{E(c.get("sourceName","Source"))} ↗</a>' if c.get('source') else ''
  date=f'<div class="label">{E(c["date"])}</div>' if c.get('date') else ''
  degrees=''
  if c.get('degrees'):
   rows=''.join(f'<dt>{E(d.get("institution") or d["period"])}</dt><dd>{E(d["degree"])}</dd>' for d in c['degrees'])
   degrees=f'<dl class="journey-degrees">{rows}</dl>'
  chapters+=f'''<article class="story-step" id="stop-{i}"><div class="label">{E(c['kind'])} · {E(c['location'])}</div><h2>{E(c['heading'])}<i>.</i></h2><h3>{E(c['title'])}</h3>{date}<p>{E(c['body'])}</p>{degrees}{chips(c.get('tags',[]))}{source}</article>'''
 return f'''<section class="container story"><aside class="story-panel" aria-label="Interactive map"><div class="map-shell"><div class="map-fallback"><svg viewBox="164 20 85 43" role="img" aria-label="Simplified regional overview used offline"><g fill="#e1e0da" stroke="#969690" stroke-width=".08">{world}</g><g id="fallback-pins"></g></svg></div><div class="map-container" id="story-map" aria-hidden="true" aria-label="Urban morphology and geographic locations"></div><div class="map-title" id="map-title"></div><div class="map-actions"><button id="map-overview" aria-pressed="false">Overview</button><button id="map-follow" aria-pressed="true">Follow scroll</button></div></div><div class="map-caption"><span id="map-source">Loading live map…</span><span>Approximate locations</span></div><div class="story-popup" aria-live="polite"><div class="label" id="pop-kind"></div><h3 id="pop-title"></h3><p id="pop-place"></p></div><div class="story-select" id="story-select" aria-label="Select chapter"></div>{'<p class="triangle-key">MUrCS triangle · Programme partners only. No travel route is drawn.</p>' if academic else ''}</aside><div>{chapters}</div></section><script type="application/json" id="story-data">{data}</script>'''
journey=intro('Academic Journey','Places that<br><i>shaped me.</i>','From Gorgan and Tehran to Glasgow and doctoral research in Espoo. The map follows my story and also shows the three universities behind the Erasmus Mundus MUrCS programme.')+story(D['academic'],True)
journey+='''<div class="paper-zone"><section class="container story-end"><h2>Education at a glance.</h2>'''
for chapter in D['academic']['chapters']:
 for degree in chapter.get('degrees',[]):
  period=degree.get('period',chapter['date'])
  institution=degree.get('institution',chapter['title'])
  journey+=f'<p><strong>{E(period)} · {E(institution)}</strong><br>{E(degree["degree"])}</p>'
journey+='''<a class="plain" href="cv.html">Academic CV ↗</a></section></div>'''
write('journey.html','Academic Journey',journey,True,True,[('story.js',True)])
# Professional timeline. Source order follows the most recent end date.
places=D['experience']['places']
roles=D['experience']['chapters']
groups=[r['points'][0] if r['points'] else -1 for r in roles]
options=''
for index,place in enumerate(places+[{'name':'Location unlisted'}]):
 key=index if index<len(places) else -1
 options+=f'<option value="{key}">{E(place["name"])} ({groups.count(key)})</option>'
cards=''
for i,(role,key) in enumerate(zip(roles,groups)):
 location=role['location'] if key>=0 else 'Location unlisted'
 cards+=f"""<li data-place="{key}">
 <details{' open' if i==0 else ''}>
 <summary><span class="label">{E(role['date'])}</span>
 <span class="career-role">{E(role['title'])}</span>
 <span class="career-org">{E(role['organisation'])}</span>
 <span class="career-place">{E(location)}</span></summary>
 <p>{E(role['body'])}</p></details></li>"""
experience=intro('Professional Experience','Working across<br><i>places.</i>','From urban planning and design to mobility and climate research. Explore overlapping appointments by date or filter by location. The map shows reported role locations, with example cities for provinces. Open a role to read about the work and its project sites.')
experience+=f"""<section class="container story career" aria-label="Career timeline">
<aside class="story-panel" aria-label="Location explorer">
<div class="career-tools" hidden><label for="career-filter">Location</label>
<select id="career-filter"><option value="all">All roles ({len(roles)})</option>{options}</select>
<button id="career-overview" aria-pressed="false">Overview</button></div>
<div class="map-shell"><div class="map-fallback"><svg viewBox="164 20 85 43" role="img" aria-label="Regional overview of listed locations">
<g fill="#e1e0da" stroke="#969690" stroke-width=".08">{world}</g>
<g id="career-pins">{''.join(f'<circle cx="{180+place["lon"]}" cy="{90-place["lat"]}" r=".55" fill="#777"/>' for place in places)}</g></svg></div>
<div id="story-map" class="map-container" inert aria-hidden="true" aria-label="Urban figure-ground map"></div>
<div class="career-unmapped" hidden>Freelance design<br><small>No location listed</small></div></div>
<div id="career-context" role="status">Approximate locations</div>
<div class="map-caption"><span id="map-source">Regional overview</span><span>Approximate locations</span></div>
</aside>
<ol class="career-list">{cards}</ol></section>
<script type="application/json" id="career-data">{json.dumps(places,ensure_ascii=False)}</script>
<div class="paper-zone"><section class="container story-end"><a class="plain" href="cv.html">Academic CV ↗</a></section></div>"""
write('experience.html','Professional Experience',experience,True,True,[('career.js',True)])
def research_figure(fig):
 if fig.get('approved') is not True:
  return ''
 return f"""<figure><img src="{E(fig['src'])}" alt="{E(fig['alt'])}" loading="lazy">
 <figcaption>{E(fig['caption'])} · {E(fig['credit'])}</figcaption></figure>"""

def publication(item):
 url=item['url']
 link='DOI '+url.split('doi.org/')[1] if url.startswith('https://doi.org/') else 'Aalto record'
 event=f"<p>Conference · {E(item['event'])}</p>" if 'event' in item else ''
 record=f"""<a href="{E(item['record'])}">Conference record ↗</a>""" if 'record' in item else ''
 date='Online' if item['type']=='article' else 'Published'
 return f"""<article class="output" data-type="{E(item['type'])}">
 <div class="label">{date}<br>{E(item['published'])}</div>
 <div><h4>{E(item['title'])}</h4>
 <p>{E(', '.join(item['authors']))}</p><p><i>{E(item['venue'])}</i></p>{event}
 <div class="research-links"><a href="{E(url)}">{E(link)} ↗</a>{record}</div></div></article>"""

research=intro('Research & Publications','Cities in<br><i>motion.</i>','How do the streets we travel and the places we can reach shape our exposure to heat? I study these questions through spatial analysis and modelling.')
research+=f"""<div class="container research-page">
<nav class="research-links research-index" aria-label="On this page">
<a href="#interests">Interests</a><a href="#projects">Current projects</a>
<a href="#featured">Featured research</a><a href="#publications">Publications</a>
<a href="#abstracts">Conference abstracts</a><a href="#news">News &amp; awards</a></nav>
<section class="section" id="interests">{head('Research interests','Themes and <i>methods.</i>')}
<div class="themes">{''.join(theme(*item) for item in themes)}</div></section>
<section class="section" id="projects">{head('Current projects','Work in <i>progress.</i>')}"""
for project in D['research']['projects']:
 research+=f"""<article class="projects project"><div><div class="label">{E(project['name'])} · {E(project['role'])}</div>
 <h3>{E(project['title'])}</h3></div><div><p>{E(project['summary'])}</p>
 <p>Project period · {E(project['period'])}</p><a class="plain" href="{E(project['url'])}">Project at Aalto ↗</a></div></article>"""
research+=f"""</section><section class="section" id="featured">{head('Featured research','Heat and <i>access.</i>')}<div class="projects">"""
for item in D['publications']:
 feature=item.get('feature')
 if not feature: continue
 label='Journal article' if item['type']=='article' else 'Conference abstract'
 research+=f"""<article class="project"><div class="label">{label} · {item['year']}</div>
 <h3>{E(feature['title'])}</h3><p>{E(feature['body'])}</p>
{''.join(research_figure(fig) for fig in feature['figures'])}
 <a class="plain" href="{E(item['url'])}">View {label.lower()} ↗</a></article>"""
research+=f"""</div></section><section class="section" id="publications">
{head('Academic archive','Selected <i>publications.</i>')}
<div class="research-links"><a href="{E(profile['orcid'])}">ORCID {E(profile['orcid'].split('/')[-1])} ↗</a>
<a href="{E(profile['profile'])}">Aalto research profile ↗</a></div>
<div class="filterbar"><label class="visually-hidden" for="publication-search">Search publications</label>
<input type="search" id="publication-search" placeholder="Search title, author, year or DOI">
<label class="visually-hidden" for="publication-type">Output type</label>
<select id="publication-type"><option value="all">All outputs</option><option value="article">Journal articles</option>
<option value="conference">Conference abstracts</option></select></div>
<p id="pub-status" class="small muted" role="status">{len(D['publications'])} selected outputs</p>"""
for kind,anchor,title in [('article','articles','Peer-reviewed journal articles'),('conference','abstracts','Conference abstracts')]:
 research+=f'<section class="publication-group" id="{anchor}"><h3>{title}</h3>'
 research+=''.join(publication(item) for item in D['publications'] if item['type']==kind)+'</section>'
research+=f"""</section><section class="section" id="news">{head('Academic updates','News and <i>awards.</i>')}"""
for n in D['news']:
 research+=f"""<article class="news-row"><div class="label">{E(n.get('detailDate',n['date']))}<br>{E(n['type'])}</div>
 <div><h3>{E(n['title'])}</h3><p>{E(n.get('detail',n['summary']))}</p></div>
 <a href="{E(n['url'])}">{E(n['type'])} record ↗</a></article>"""
research+='</section></div>'
write('research.html','Research & Publications',research)
# Render the complete reading view first. The interactive view reuses these articles.
catalog=D['skills']
categories=catalog['categories']
nodes=[]
buttons=''
articles=''
for i,area in enumerate(categories):
 items=area['tools']+area.get('reported',[])
 for item in items:
  if item not in nodes: nodes.append(item)
 targets=' '.join(str(nodes.index(item)) for item in items)
 buttons+=f"""<button type="button" aria-controls="area-{i}" data-targets="{targets}">
 <span aria-hidden="true">{i+1:02}</span>{E(area['name'])}</button>"""
 applications=''.join(f'<li><a href="{E(url)}">{E(name)} ↗</a><p>{E(text)}</p></li>' for name,text,url in area['applications'])
 reported=''.join(f'<h4>{label}</h4>{chips(area[key])}' for key,label in [('tools','Self-reported software'),('reported','Self-reported skills')] if area.get(key))
 articles+=f"""<article class="skill-detail" id="area-{i}">
 <h3>{E(area['name'])}</h3><p>{E(area['description'])}</p>
 <h4>Methods</h4>{chips(area['methods'])}{reported}
 <h4>Documented applications</h4><ul>{applications}</ul></article>"""
skills=intro('Technical Skills','Tools for<br><i>understanding cities.</i>',E(catalog['intro']))
skills+=f"""<section class="container section skill-explorer">
<div class="skill-bar"><h2>Methods and <i>tools.</i></h2>
<button id="skill-toggle" hidden aria-controls="skill-body">Show all as a list</button></div>
<div id="skill-body"><div id="skill-graph" hidden>
<div class="skill-axis label"><span>Choose a method</span><span>Reported skills &amp; tools</span></div>
<div class="skill-diagram"><svg aria-hidden="true" focusable="false"></svg>
<div id="skill-controls" role="group" aria-label="Method categories">{buttons}</div>
<ul aria-hidden="true">{''.join(f'<li>{E(item)}</li>' for item in nodes)}</ul></div>
<a class="skill-jump plain" href="#skill-reading">Read selected applications ↓</a></div>
<div id="skill-reading" tabindex="-1">{articles}</div></div>
<span role="status" class="visually-hidden" id="skill-status"></span></section>"""
languages=''.join(f'<div><dt>{E(name)}</dt><dd>{E(level)}</dd></div>' for name,level in catalog['languages'])
skills+=f"""<section class="container section skill-extras"><div><h2>Languages</h2>
<p class="label">Self-reported</p><dl>{languages}</dl></div>"""
certs=[c for c in catalog['certifications'] if c.get('authorConfirmed') is True]
if certs:
 skills+='<div class="credentials"><h2>Credentials</h2><p class="label">Membership, courses and workshops</p><dl>'
 for cert in certs:
  skills+=f"""<div><dt>{E(cert['title'])}</dt><dd>{E(cert['issuer'])}<br>{E(cert['date'])}</dd></div>"""
 skills+='</dl></div>'
skills+='</section>'
write('skills.html','Technical Skills',skills,scripts=[('skills.js',False)])
notebook=intro('Notebook','Notes along<br><i>the way.</i>','A space for research reflections, learning in public and creative life beyond academia.')
notebook+='''<section class="container section notebook"><article><div class="label">PhD diaries</div><h3>Life as a researcher</h3><p>Reflections on the doctoral journey, challenges and progress.</p><p class="small">No posts yet.</p></article><article><div class="label">Learning lab</div><h3>Methods &amp; learning</h3><p>New methods, code, modelling and scientific discoveries.</p><p class="small">No posts yet.</p></article><article><div class="label">Travel &amp; field notes</div><h3>Walking, looking, noticing</h3><p>Places, sketches and observations of everyday urban life.</p><p class="small">No posts yet.</p></article><article><div class="label">Beyond academia</div><h3>Creative life</h3><p>Design, plants, baking and cooking.</p><p class="small">No posts yet.</p><a class="plain" href="design.html">Arch Café design archive ↗</a></article></section>'''
write('notebook.html','Notebook',notebook)
design=intro('Creative archive · 2020','Arch <i>Café.</i>','A café imagined as a meeting, working and gathering place for architects and planners.')
design+='''<section class="container section"><figure class="archive-hero"><img src="assets/cafe-entry.webp" alt="Original Arch Café design render"><figcaption>Interior design visualisation by Newsha Modjrian · 2020.</figcaption></figure></section><section class="container section split"><div><h2 style="font-size:45px">Designing <i>spaces.</i></h2></div><div class="prose"><p>Commercial café design, 72 m² with a 36 m² balcony. The project creates indoor, semi-outdoor and studio spaces with nature-inspired elements and flexible furniture.</p><p>Design: Newsha Modjrian<br>Supervisors: Prof. Reza Najafian and Prof. Ehsan Masoud</p></div></section><section class="container section gallery">'''
for img,cap in [('cafe-window.webp','Window seating'),('cafe-table.webp','Shared table and upper level'),('cafe-facade.webp','Facade study'),('cafe-glass.webp','Indoor–outdoor threshold'),('cafe-diagram.webp','Spatial organisation diagram')]:
 design+=f'<figure><img loading="lazy" src="assets/{img}" alt="{E(cap)} — original Arch Café design"><figcaption>{E(cap)}</figcaption></figure>'
design+='</section><section class="container section"><p class="status">Draft archive: confirm publication rights for any third-party materials depicted in the original renders before publishing.</p><a class="plain" href="about.html">← About Me</a></section>'
write('design.html','Design archive',design)
cv=intro('Selected academic profile','Newsha<br><i>Modjrian.</i>','Doctoral researcher · Aalto University · Department of Built Environment')
cv+=f'''<section class="container cv section"><p><a href="mailto:{E(profile['email'])}">{E(profile['email'])}</a> · <a href="{E(profile['profile'])}">Aalto profile ↗</a></p><button class="btn print">Print / Save as PDF</button><p class="status">Selected CV draft. Full dates, employment, qualifications and achievements still need to be added from your CV.</p><article><h2>Research interests</h2><p>Urban climate, sustainable mobility, active travel, accessibility, environmental exposure and spatial modelling.</p></article><article><h2>Academic background</h2><p>Aalto University · Doctoral researcher, Geoinformatics</p><p>Erasmus Mundus · Urban Climate and Sustainability (MUrCS)</p><p>University of Tehran · Undergraduate studies in Urban Planning</p></article><article><h2>Recognition</h2><p>2026 · <a href="{E(D['news'][0]['url'])}">Best Poster Award, Mobile Tartu.</a></p></article><article><h2>Selected outputs</h2>{pubs()}</article><article><h2>Professional experience</h2><p>Current and prior experiences are presented in the <a href="experience.html">professional experience map</a>. Complete dates and roles to confirm.</p></article></section>'''
write('cv.html','Academic CV',cv)
(P/'.nojekyll').touch()
print('Generated',len(list(P.glob('*.html'))),'pages.')
