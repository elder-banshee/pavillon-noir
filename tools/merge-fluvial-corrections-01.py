"""Fusionne les courbes corrigées, conserve masque exact et métadonnées du maître."""
from pathlib import Path
import json,re,hashlib,xml.etree.ElementTree as ET
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
USER=BASE/'pavillon-noir-reference-fluviale-corrections-01.svg'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
source=USER.read_text(encoding='utf-8');text=FILE.read_text(encoding='utf-8');before=text
ur,mr=ET.fromstring(source),ET.fromstring(text)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('}path')}
up,mp=paths(ur),paths(mr)
if ur.get('viewBox')!='0 0 8500 5320' or any(e.get('transform') for e in ur.iter()):raise ValueError('Repère à contrôler')
if 'axe-a-identifier-230_1_' in mp:raise ValueError('Corrections déjà intégrées')
named={id for id,e in mp.items() if e.get('data-course-id')}
if not named.issubset(up):raise ValueError('Axes nommés absents de la correction')
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
added=set(up)-set(mp);removed=set(mp)-set(up)
handled=set()
for id,el in mp.items():
 if id.startswith('ocean-bounds-'):continue
 if id in up:
  attrs={k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in el.attrib.items()}
  attrs['d']=up[id].get('d');substitute(id,tag(attrs))
 elif id.startswith('axe-a-identifier-'):
  suffix=id.replace('axe-a-identifier-','');replacements=[k for k in sorted(added) if k.startswith(id+'_')]
  new=[]
  for k in replacements:
   if 'St_Ann_Bay' in k:continue
   new.append(tag({'id':k,'inkscape:label':k,'data-status':'a-identifier','data-source-id':id,'d':up[k].get('d'),'fill':'none','stroke':'#e55816','stroke-width':'2.5'}));handled.add(k)
  substitute(id,'\n'.join(new))
 else:raise ValueError('Suppression inattendue : '+id)
bay=next(k for k in added if 'St_Ann_Bay' in k)
baytag=tag({'id':bay,'inkscape:label':'Baie de St Ann — rive (hors axe)','data-feature-type':'rive-baie','data-status':'classe-non-axial','data-source-id':'axe-a-identifier-236','d':up[bay].get('d'),'fill':'none','stroke':'#7a39a4','stroke-width':'2.5'})
text,n=re.subn(r'(<g id="contours-non-axiaux"[^>]*>)',lambda m:m.group()+'\n'+baytag,text);assert n==1
handled.add(bay);assert handled==added,(handled,added)
after=ET.fromstring(text);ap=paths(after)
for id in ['ocean-bounds-atlantique','ocean-bounds-pacifique']:assert mp[id].attrib==ap[id].attrib
for id in named:
 assert {k:v for k,v in mp[id].attrib.items() if k!='d'}=={k:v for k,v in ap[id].attrib.items() if k!='d'}
assert [e.attrib for e in mr.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
FILE.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-14','source':str(USER),'userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'added':sorted(added),'removed':sorted(removed),'preservedCourseIds':sorted(named),'bayStAnnClassifiedAsShoreline':True,'maskAndBackgroundUnchanged':True}
(BASE/'corrections-01-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Corrections intégrées ; 14 identités conservées ; masque et fond inchangés.')
