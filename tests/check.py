from pathlib import Path
from html.parser import HTMLParser
class Check(HTMLParser):
 def __init__(self): super().__init__(); self.ids=set(); self.links=[]
 def handle_starttag(self,tag,attrs):
  d=dict(attrs)
  if 'id' in d: self.ids.add(d['id'])
  if tag=='a' and d.get('href','').startswith('#'): self.links.append(d['href'][1:])
p=Check(); p.feed(Path('dist/index.html').read_text()); missing=set(p.links)-p.ids
assert not missing, f'Broken anchors: {missing}'
assert all(Path('dist',x).exists() for x in ['style.css','app.js'])
print('HTML anchors and assets: OK')
