"""Lot de cinq cours : géométries conservées, raccords locaux contrôlés dans le masque."""
from pathlib import Path
import json, math, re, hashlib, xml.etree.ElementTree as ET
from collections import deque
import numpy as np
from scipy.optimize import minimize_scalar
from svgpathtools import parse_path, Path as SvgPath, Line
from shapely import make_valid, contains_xy
from shapely.geometry import Polygon, Point, LineString
from shapely.ops import unary_union

REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
FILE=BASE/'pavillon-noir-reference-fluviale.svg'
text=FILE.read_text(encoding='utf-8');before=text
root=ET.fromstring(text)
els={e.get('id'):e for e in root.iter() if e.tag.endswith('}path')}
data=json.loads((BASE/'diagnostic-reseau.json').read_text(encoding='utf-8'))
water=unary_union([make_valid(Polygon(e['zone']['exterior'],e['zone'].get('holes',[]))) for e in data['bounds'].values()])
def p(n):return parse_path(els['axe-a-identifier-'+str(n)].get('d'))
def project(curve,z):
 candidates=[]
 for i,s in enumerate(curve):
  result=minimize_scalar(lambda t:abs(s.point(t)-z)**2,bounds=(0,1),method='bounded',options={'xatol':1e-13})
  candidates.append((float(result.fun**.5),i,float(result.x)))
 distance,i,t=min(candidates)
 if distance>2:raise ValueError(('Repère de coupe trop éloigné',distance))
 return SvgPath(curve[i].cropped(t,1),*list(curve[i+1:])),{'referenceDistancePx':distance,'cutPoint':[curve[i].point(t).real,curve[i].point(t).imag]}

def connect_mouth(curve):
 """Chercher un raccord de quelques pixels dans l'eau, jamais à travers la terre.
 L'orientation est est propre à ce lot du littoral ouest du Golfe.
 Les axes eux-mêmes restent des courbes source ; seul le petit raccord est une polyligne.
 """
 z=curve.end
 # Sortie directe : segment continu, pas quelques points isolés.
 ray=lambda q:LineString([(q.real,q.imag),(q.real+80,q.imag)])
 if water.covers(Point(z.real,z.imag)) and water.covers(ray(z)):
  return curve,{'directSeaAccess':True,'connectorLengthPx':0,'endpoint':[z.real,z.imag]}
 step=.5;x0=z.real-3;y0=z.imag-30;nx=167;ny=121
 xx,yy=np.meshgrid(x0+np.arange(nx)*step,y0+np.arange(ny)*step)
 inside=contains_xy(water,xx,yy)
 def point(k):return complex(xx[k],yy[k])
 # Un endpoint du dessin peut dépasser la berge du masque de moins d'un pixel.
 # Autoriser ce seul petit raccord initial, et consigner sa longueur hors eau.
 candidates=[]
 for iy,ix in zip(*np.where(inside)):
  q=point((iy,ix));dist=abs(q-z)
  if dist<=1.5:candidates.append((dist,(iy,ix)))
 if not candidates:return None,{'reason':'Aucun point du masque à moins de 1,5 px'}
 dist,start=min(candidates)
 queue=deque([start]);prev={start:None};end=None
 while queue:
  k=queue.popleft();q=point(k)
  if q.real>=z.real and water.covers(ray(q)):
   end=k;break
  for dy,dx in [(0,1),(-1,0),(1,0),(0,-1),(-1,1),(1,1),(-1,-1),(1,-1)]:
   nk=(k[0]+dy,k[1]+dx)
   if not(0<=nk[0]<ny and 0<=nk[1]<nx) or nk in prev or not inside[nk]:continue
   v=point(nk)
   if water.covers(LineString([(q.real,q.imag),(v.real,v.imag)])):
    prev[nk]=k;queue.append(nk)
 if end is None:return None,{'reason':'Pas de passage continu du masque vers la mer dans la fenêtre locale'}
 route=[];k=end
 while k is not None:route.append(point(k));k=prev[k]
 route.reverse()
 # Retirer seulement les sommets exactement colinéaires ; pas de lissage hors eau.
 reduced=[]
 for q in route:
  while len(reduced)>=2 and abs(((reduced[-1]-reduced[-2]).conjugate()*(q-reduced[-1])).imag)<1e-10:reduced.pop()
  reduced.append(q)
 length=sum(abs(b-a) for a,b in zip([z]+reduced,reduced))
 if length>20:return None,{'reason':'Raccord requis supérieur à 20 px : arbitrage graphique nécessaire','candidateLengthPx':length}
 result=SvgPath(*list(curve));last=z
 for q in reduced:
  if abs(q-last)>1e-8:result.append(Line(last,q));last=q
 assert water.covers(Point(last.real,last.imag)) and water.covers(ray(last))
 return result,{'directSeaAccess':False,'connectorLengthPx':length,'initialGapPx':dist,'endpoint':[last.real,last.imag],'connectorPoints':[[q.real,q.imag] for q in reduced],'seaRayLengthPx':80}

jobs=[]
jobs.append(('almaria-main',['203_3_'],p('203_3_'),{'cut':'Aucune : axe isolé par Ronan'}))
samp,cut=project(p('203_2_'),p(205).start)
upstream=p(204).reversed();downstream=samp.reversed();gap=abs(upstream.end-downstream.start)
if gap>1:raise ValueError('Sampoval : fragments distants')
joined=SvgPath(*list(upstream))
if gap>1e-8:joined.append(Line(upstream.end,downstream.start))
for seg in downstream:joined.append(seg)
jobs.append(('sampoval-r-main',['204','203_2_'],joined,{**cut,'joinedGapPx':gap,'coastRemoved':True}))
cempel,cut=project(p(205),p(233).start)
jobs.append(('cempel-r-main',['205'],cempel.reversed(),{**cut,'coastRemoved':True}))
vera,cut=project(p(208),p(233).end)
jobs.append(('r-de-vera-cruz-main',['208'],vera.reversed(),{**cut,'coastRemoved':True}))
jobs.append(('r-de-medelin-main',['217'],p(217).reversed(),{'cut':'Aucune : extrémité source contrôlée'}))
results=[]
for course,source_ids,curve,details in jobs:
 meta=data['courses'][course];mouth=next(m for m in data['mouths'] if m['courseId']==course)
 completed,check=connect_mouth(curve)
 record={'courseId':course,'name':meta['riverId'],'sourceIds':source_ids,'mouthCell':mouth['cellKey'],'details':details,'mouthCheck':check,'status':'ready' if completed is not None else 'pending'}
 if completed is not None:
  c=data['cells'][mouth['cellKey']];z=completed.end;r=data['radius'];dx,dy=abs(z.real-c['x']),abs(z.imag-c['y'])
  record['endpointInDeclaredMouthCell']=bool(dx<=math.sqrt(3)*r/2 and dy<=r-dx/math.sqrt(3))
  record['geometricMouthCells']=[k for k,c in data['cells'].items() if abs(z.real-c['x'])<=math.sqrt(3)*r/2 and abs(z.imag-c['y'])<=r-abs(z.real-c['x'])/math.sqrt(3)]
  record['finalLengthPx']=completed.length();record['_curve']=completed
 results.append(record)
public=[{k:v for k,v in result.items() if k!='_curve'} for result in results]
print(json.dumps(public,ensure_ascii=False,indent=2))
# Écriture seulement pour les cours dont le raccord marin a été vérifié.
def esc(s):return str(s).replace('&','&amp;').replace('"','&quot;')
def substitute(id,new):
 global text
 text,n=re.subn(r'<path\b(?=[^>]*\bid="'+re.escape(id)+r'")[^>]*/>',lambda _:new,text)
 if n!=1:raise ValueError((id,n))
for result in results:
 if result['status']!='ready':continue
 id=result['courseId'];meta=data['courses'][id];curve=result['_curve']
 attrs={'id':id,'inkscape:label':meta['riverId'],'data-course-id':id,'data-watercourse-id':meta['watercourseId'],'data-river-name':meta['riverId'],'data-branch':meta['branch'],'data-source-id':' '.join('axe-a-identifier-'+s for s in result['sourceIds']),'data-status':'identifie','data-direction':'amont-aval','data-mouth-cell':result['mouthCell'],'data-mouth-mask-check':'dans-masque-et-acces-marin-continu','data-batch':'01','d':curve.d(),'fill':'none','stroke':'#168046','stroke-width':'2.5'}
 attrs['data-geometric-mouth-cells']=' '.join(result['geometricMouthCells'])
 attrs['data-mouth-cell-alignment']='conforme' if result['endpointInDeclaredMouthCell'] else 'a-reconcilier'
 tag='<path '+' '.join(f'{k}="{esc(v)}"' for k,v in attrs.items())+'/>'
 for i,s in enumerate(result['sourceIds']):substitute('axe-a-identifier-'+s,tag if i==0 else '')
# Le 233 est purement côtier : inutile après qualification de ses deux bouches.
if all(next(r for r in results if r['courseId']==id)['status']=='ready' for id in ['cempel-r-main','r-de-vera-cruz-main']):substitute('axe-a-identifier-233','')
after=ET.fromstring(text);newels={e.get('id'):e for e in after.iter() if e.tag.endswith('}path')}
affected={'axe-a-identifier-'+s for r in results if r['status']=='ready' for s in r['sourceIds']}
if 'axe-a-identifier-233' not in newels:affected.add('axe-a-identifier-233')
for id,el in els.items():
 if id not in affected:assert el.attrib==newels[id].attrib,id
assert [e.attrib for e in root.iter() if e.tag.endswith('}image')]==[e.attrib for e in after.iter() if e.tag.endswith('}image')]
ids=[e.get('id') for e in after.iter() if e.get('id')];assert len(ids)==len(set(ids))
FILE.write_text(text,encoding='utf-8',newline='\n')
report={'date':'2026-12-14','batch':'01','beforeSha256':hashlib.sha256(before.encode()).hexdigest(),'afterSha256':hashlib.sha256(FILE.read_bytes()).hexdigest(),'courses':public,'unrelatedPathsUnchanged':True,'baySanPedroUnchanged':True,'sourceDataUnchanged':True}
(BASE/'lot-01-suivi.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
