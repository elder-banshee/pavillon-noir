"""Import des lacs et retouches ; qualification du 239 comme segment du Tabasco principal."""
from pathlib import Path
import json,re,hashlib,math,xml.etree.ElementTree as ET
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path,Line
from shapely import make_valid
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
USER=BASE/'pavillon-noir-reference-fluviale-corrections.svg'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text
ur,mr=ET.parse(USER).getroot(),ET.fromstring(text)
paths=lambda r:{e.get('id'):e for e in r.iter() if e.tag.endswith('}path')}
up,mp=paths(ur),paths(mr)
if ur.get('viewBox')!='0 0 8500 5320' or any(e.get('transform') for e in ur.iter()):raise ValueError('Repère à vérifier')
if 'tabasco-r-main--segment-239' in mp:raise ValueError('Révision déjà intégrée')
named={id for id,e in mp.items() if e.get('data-course-id')}
if not named.issubset(up):raise ValueError('Un axe nommé manque dans l’export')
added=set(up)-set(mp);removed=set(mp)-set(up)
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def tag(a):return '<path '+' '.join(f'{k}="{esc(v)}"' for k,v in a.items())+'/>'
def attrs(e):return {k.replace('{http://www.inkscape.org/namespaces/inkscape}','inkscape:'):v for k,v in e.attrib.items()}
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\sid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
lakes={
 'axe-a-identifier-123-a__x2192__lac__x22_El_Golfete_x22_':'El Golfete',
 'axe-a-identifier-126__x2192__lac__x22_Lago_de_Izabal_x22_':'Lago de Izabal',
 'axe-a-identifier-136__x2192__lac__x22_Lac_Amuitan_x22_':'Lac Amuitan',
}
if not set(lakes).issubset(up):raise ValueError('Lacs manquants')
handled=set()
for id,el in mp.items():
 if id.startswith('ocean-bounds-'):continue
 if id in up:
  a=attrs(el);a['d']=up[id].get('d');substitute(id,tag(a))
 elif id.startswith('axe-a-identifier-'):
  base=re.match(r'axe-a-identifier-(\d+)',id).group(1)
  replacements=[k for k in sorted(added) if re.match(r'axe-a-identifier-(\d+)',k).group(1)==base]
  tags=[]
  for k in replacements:
   if k in lakes:continue
   tags.append(tag({'id':k,'inkscape:label':k,'data-status':'a-identifier','data-source-id':id,'d':up[k].get('d'),'fill':'none','stroke':'#e55816','stroke-width':'2.5'}));handled.add(k)
  substitute(id,'\n'.join(tags))
 else:raise ValueError('Suppression inattendue : '+id)
lake_tags=[]
for id,name in lakes.items():
 curve=parse_path(up[id].get('d'))
 if not curve.isclosed():raise ValueError('Contour de lac ouvert : '+id)
 lake_tags.append(tag({'id':id,'inkscape:label':name+' — contour non axial','data-feature-type':'lac','data-feature-name':name,'data-status':'classe-non-axial','data-source-id':id,'d':up[id].get('d'),'fill':'none','stroke':'#7a39a4','stroke-width':'2.5'}));handled.add(id)
text,n=re.subn(r'(<g id="contours-non-axiaux"[^>]*>)',lambda m:m.group()+'\n'+'\n'.join(lake_tags),text);assert n==1
text=text.replace('05 — Lagunes et îles (hors axes)','05 — Plans d’eau, îles et rives (hors axes)')
assert added==handled,(added,handled)

# Le 239 traverse une cellule partagée puis 71_36, exclusivement Tabasco main.
main=parse_path(up['tabasco-r-main'].get('d'));local=parse_path(up['axe-a-identifier-239_2_'].get('d'))
candidates=[]
for i,s in enumerate(main):
 t=minimize_scalar(lambda t:abs(s.point(t)-local.start)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
 candidates.append((float(t.fun**.5),i,float(t.x)))
distance,i,t=min(candidates)
if distance>1:raise ValueError('Raccord 239 au principal incertain')
q=main[i].point(t);curve=local.reversed();curve.append(Line(curve.end,q))
id='tabasco-r-main--segment-239'
a={'id':id,'inkscape:label':'Rio Tabasco — segment 239','data-course-id':'tabasco-r-main','data-watercourse-id':'tabasco','data-river-name':'Rio Tabasco','data-branch':'main','data-source-id':'axe-a-identifier-239_2_','data-status':'identifie','data-direction':'amont-aval','data-end-connection-svg':'tabasco-r-main','data-end-connection-course':'tabasco-r-main','data-end-connection-cell':'70_37','data-evidence-cell':'71_36','data-batch':'corrections-02','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
substitute('axe-a-identifier-239_2_',tag(a))
after=ET.fromstring(text);ap=paths(after)
for id in ['ocean-bounds-atlantique','ocean-bounds-pacifique']:assert mp[id].attrib==ap[id].attrib
for id in named:
 assert {k:v for k,v in mp[id].attrib.items() if k!='d'}=={k:v for k,v in ap[id].attrib.items() if k!='d'},id
assert [e.attrib for e in mr.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
mouths=[]
for id,e in ap.items():
 if not e.get('data-course-id') or not e.get('data-mouth-cell'):continue
 z=parse_path(e.get('d')).end;inside=water.covers(Point(z.real,z.imag))
 mouths.append({'svgId':id,'insideMask':inside,'gapPx':water.distance(Point(z.real,z.imag))})
 if not inside:raise ValueError('Bouche à recontrôler après retouche : '+id)
report={'date':'2026-12-14','source':str(USER),'userSha256':hashlib.sha256(USER.read_bytes()).hexdigest(),'beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(text.encode()).hexdigest(),'added':sorted(added),'removed':sorted(removed),'lakes':lakes,'segment239':{'svgId':'tabasco-r-main--segment-239','courseId':'tabasco-r-main','evidenceCells':['70_37','71_36'],'snapPx':distance,'downstreamJunction':[q.real,q.imag],'noNewCourseId':True,'upstreamEndNotAutomaticallyConnected':True},'mouthChecks':mouths,'maskAndBackgroundUnchanged':True,'identifiedCourseIds':len({e.get('data-course-id') for e in ap.values() if e.get('data-course-id')}),'namedSegments':sum(bool(e.get('data-course-id')) for e in ap.values()),'unqualified':sum(e.get('data-status')=='a-identifier' for e in ap.values()),'nonAxial':sum(e.get('data-status')=='classe-non-axial' for e in ap.values())}
report_text=json.dumps(report,ensure_ascii=False,indent=2)+'\n'
FILE.write_text(text,encoding='utf-8',newline='\n');(BASE/'corrections-02-suivi.json').write_text(report_text,encoding='utf-8')
print(json.dumps({k:report[k] for k in ['segment239','identifiedCourseIds','namedSegments','unqualified','nonAxial']},ensure_ascii=False,indent=2))
