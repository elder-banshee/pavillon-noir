"""Validation Balsas/Zacatula et rangement A–Z, en conservant les fragments XML des objets."""
from pathlib import Path
import json,hashlib,xml.etree.ElementTree as ET
from xml.parsers import expat
from xml.sax.saxutils import quoteattr

repo=Path(__file__).resolve().parents[1];b=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
f=b/'pavillon-noir-reference-fluviale.svg';before=f.read_bytes();root=ET.fromstring(before)
sources={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
# Expat fournit les positions d’octets UTF-8 : aucun réencodage du masque/fond.
parser=expat.ParserCreate();stack=[];nodes=[]
def tag_end(pos):
 quote=None
 for i in range(pos,len(before)):
  ch=before[i]
  if quote:
   if ch==quote:quote=None
  elif ch in [34,39]:quote=ch
  elif ch==62:return i+1
 raise ValueError('Balise incomplète')
def start(name,attrs):
 pos=parser.CurrentByteIndex;end=tag_end(pos)
 node={'tag':name,'attrs':attrs,'start':pos,'openEnd':end,'selfClosing':before[pos:end].rstrip().endswith(b'/>'),'parent':stack[-1] if stack else None}
 nodes.append(node);stack.append(node)
def end(name):
 node=stack.pop();node['end']=node['openEnd'] if node['selfClosing'] else tag_end(parser.CurrentByteIndex)
parser.StartElementHandler=start;parser.EndElementHandler=end;parser.Parse(before,True)
top=nodes[0];byid={n['attrs']['id']:n for n in nodes if n['attrs'].get('id')}
protected=['fond-jaillot','masque-navigable','connexions-a-declarer']
def raw(n):return before[n['start']:n['end']]
def protected_ancestor(n):
 while n:
  if n['attrs'].get('id') in protected:return True
  n=n['parent']
 return False
graphics=[n for n in nodes if n['tag'] in ['path','polygon'] and not protected_ancestor(n)]
assert len(graphics)==234 and all(n['attrs'].get('data-course-id') for n in graphics)
removed_groups=[]
for n in nodes:
 if n['tag']=='g' and not protected_ancestor(n):
  assert set(n['attrs'])<=set(['id','inkscape:groupmode','inkscape:label','data-name']),n['attrs']
  removed_groups.append(n['attrs'])
changes={'r-balsas-a':('r-balsas-a','Rio Balsas','a','balsas'),'r-balsas-b':('r-balsas-main','Rio Balsas','main','balsas'),'r-balsas-c':('zacatula-r-main','Rio Zacatula','main','zacatula')}
fragments=[]
for n in graphics:
 k=n['attrs']['id'];fragment=raw(n);a=dict(n['attrs'])
 if k in changes:
  new,name,branch,water=changes[k]
  a.update({'id':new,'data-course-id':new,'data-river-name':name,'inkscape:label':name+(' [A]' if branch=='a' else ''),'data-watercourse-id':water,'data-branch':branch,'data-status':'identifie','data-identification-status':'valide-utilisateur','data-user-identification-confirmed':'2026-12-17','stroke':'#168046'})
  for obsolete in ['data-candidate-group','data-review-required']:a.pop(obsolete,None)
  fragment=('<'+n['tag']+' '+' '.join(key+'='+quoteattr(value) for key,value in a.items())+'/>').encode('utf-8')
 fragments.append((a['id'],fragment))
fragments.sort(key=lambda pair:pair[0])
parts=[before[:top['openEnd']],b'\n']
for n in nodes:
 if n['parent'] is top and n['tag']!='g' and n['tag'] not in ['path','polygon']:parts.extend([raw(n),b'\n'])
for k in protected[:2]:parts.extend([raw(byid[k]),b'\n'])
parts.append('<g id="reseau-fluvial" inkscape:groupmode="layer" inkscape:label="03 Réseau fluvial — axes et surfaces (A–Z)">\n'.encode('utf-8'))
parts.extend(fragment+b'\n' for _,fragment in fragments)
parts.extend([b'</g>\n',raw(byid['connexions-a-declarer']),b'\n</svg>\n'])
after=b''.join(parts);newroot=ET.fromstring(after);oldmp={e.get('id'):e for e in root.iter() if e.get('data-course-id')};mp={e.get('id'):e for e in newroot.iter() if e.get('id')}
for k,e in oldmp.items():
 nk=changes[k][0] if k in changes else k
 assert mp[nk].get('d')==e.get('d') and mp[nk].get('points')==e.get('points')
 if k not in changes:assert mp[nk].attrib==e.attrib
for k in protected:assert raw(byid[k]) in after
assert newroot.attrib==root.attrib
ids=[e.get('id') for e in newroot.iter() if e.get('id')];assert len(ids)==len(set(ids))
network=mp['reseau-fluvial'];assert [e.get('id') for e in network]==sorted(e.get('id') for e in network)
assert len(network)==234 and len([e for e in newroot if e.tag.endswith('}g')])==4
assert not any(e.tag.endswith('}g') and not len(e) for e in newroot.iter())
assert sources=={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in b.glob('*.svg') if p!=f}
f.write_bytes(after)
report={'date':'2026-12-17','validated':changes,'newLayers':['fond-jaillot','masque-navigable','reseau-fluvial','connexions-a-declarer'],'networkObjectCount':234,'sort':'id SVG, ordre alphabétique','removedGroupMetadata':removed_groups,'geometryUnchanged':True,'protectedLayersExactBytesPreserved':protected,'sourceHashes':sources,'beforeSha256':hashlib.sha256(before).hexdigest(),'afterSha256':hashlib.sha256(after).hexdigest()}
(b/'Audit-OCEAN/rangement-svg-balsas-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n')
print('Balsas A validé ; B devient principal ; C devient Zacatula. 234 objets triés dans un calque réseau, 4 calques au total.')
