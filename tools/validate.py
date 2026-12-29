"""Check static HTML references and structure without installing packages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from collections import Counter
import json
import journal
P=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
 def __init__(self): super().__init__();self.ids=[];self.refs=[];self.h1=0;self.missing_alt=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='h1':self.h1+=1
  if tag=='img' and not a.get('alt'):self.missing_alt.append(a.get('src',''))
  for k in ('href','src'):
   if a.get(k):self.refs.append(a[k])
pages=list(P.glob('*.html'));parsed={}
for f in pages:
 p=Parser();p.feed(f.read_text());parsed[f.name]=p
errors=[]
expected=set()
for path, post in journal.sources(P):
 if post is None:
  errors.append(f'{path.name}: move draft, future or invalid source outside the repository')
 else:
  expected.add(post['url'])
actual={f.name for f in pages if f.name.startswith('note-') and f.read_text().endswith(journal.MARK)}
if actual!=expected:errors.append('Notebook pages differ from published sources. Rebuild the site.')
for name,p in parsed.items():
 if p.h1!=1:errors.append(f'{name}: expected 1 h1, got {p.h1}')
 dup=[x for x,n in Counter(p.ids).items() if n>1]
 if dup:errors.append(f'{name}: duplicate ids {dup}')
 if p.missing_alt:errors.append(f'{name}: missing alt text {p.missing_alt}')
 for ref in p.refs:
  u=urlsplit(ref)
  if u.scheme or u.netloc:continue
  target=P/unquote(u.path or name)
  if not target.exists():errors.append(f'{name}: missing {ref}');continue
  if u.fragment and target.name in parsed and unquote(u.fragment) not in parsed[target.name].ids:errors.append(f'{name}: missing anchor {ref}')
data=json.loads((P/'content/site.json').read_text())
for key in ('academic','experience'):
 for ch in data[key]['chapters']:
  if key=='experience' and ch['location']=='Not listed':
   if ch['points']:errors.append('Unlocated role has a map point')
   continue
  if not ch['points'] or any(p<0 or p>=len(data[key]['places']) for p in ch['points']):errors.append(f'{key}: invalid points')
if errors:raise SystemExit('\n'.join(errors))
print(f'Validated {len(pages)} HTML pages, internal links, anchors, headings, image alt text, and map chapter references.')
