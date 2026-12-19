"""Proposition lot 36 : lecture des preuves existantes, aucune intégration."""
from pathlib import Path
import json, math, hashlib, xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont
from svgpathtools import parse_path

REPO = Path(__file__).resolve().parents[1]
BASE = REPO.parent / 'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
CODES = {'balsas': 'B', 'balsas-b': 'B-B', 'zacatula': 'Z', 'atoyac': 'AT', 'zacatula-harbor':'BA'}

def render(export_grid=None, review_conflicts=None, integrated=False):
    audit = json.loads((BASE/'Audit-OCEAN/audit-complet.json').read_text(encoding='utf-8'))
    # Refuser une preuve devenue périmée plutôt que relancer un audit global.
    for name, expected in audit['sourcesSha256'].items():
        path = REPO.parent / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError(f'Audit périmé : {name}')
    grid = json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
    review=export_grid is not None
    if review: grid={**grid,'cells':export_grid['cells'],'courses':export_grid['fluvialCourses']}
    curves = {e.get('data-course-id'): parse_path(e.get('d'))
              for e in ET.parse(BASE/'pavillon-noir-reference-fluviale.svg').getroot().iter()
              if e.get('data-course-id') in CODES and e.get('d')}
    rows = [r for r in audit['cours'] if r['courseIdSVGouNormalise'] in CODES]
    harbor = curves.pop('zacatula-harbor')
    conflicts = {c['cellule'] for c in audit['conflits'] if c.get('courseId') in CODES and c.get('cellule')}
    if review: conflicts=set(review_conflicts or [])
    if integrated: conflicts=set()
    source = Image.open(REPO/'medias/cartes/jaillot-1708.jpg').convert('RGB')
    font = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 18)
    small = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 15)
    def view(box, scale, name):
        x0,y0,x1,y1 = box
        panel = source.crop(box).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS)
        d = ImageDraw.Draw(panel)
        xy = lambda x,y: ((x-x0)*scale,(y-y0)*scale)
        # Surface utilisable = polygone intersecté avec le masque, îles comprises.
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        from shapely import make_valid
        pts=[]
        for seg in harbor:
            n=max(2,math.ceil(seg.length()/.05))
            pts.extend((seg.point(i/n).real,seg.point(i/n).imag) for i in range(n))
        raw=Polygon(pts)
        mask=unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone'].get('holes',[]))) for v in grid['bounds'].values()])
        effective=raw.intersection(mask)
        overlay=Image.new('RGBA',panel.size,(0,0,0,0)); od=ImageDraw.Draw(overlay)
        polygons=[effective] if effective.geom_type=='Polygon' else list(effective.geoms)
        for poly in polygons:
            if poly.geom_type!='Polygon': continue
            od.polygon([xy(*p) for p in poly.exterior.coords],fill=(135,50,175,85))
            for ring in poly.interiors: od.polygon([xy(*p) for p in ring.coords],fill=(0,0,0,0))
        panel=Image.alpha_composite(panel.convert('RGBA'),overlay).convert('RGB');d=ImageDraw.Draw(panel)
        d.line([xy(*p) for p in list(raw.exterior.coords)],fill='#7a39a4',width=3)
        for record in grid['bounds'].values():
            zone = record['zone']
            for ring in [zone['exterior']]+zone.get('holes',[]):
                for a,b in zip(ring,ring[1:]+ring[:1]):
                    if all(x0<=p[0]<=x1 and y0<=p[1]<=y1 for p in (a,b)):
                        d.line([xy(*a),xy(*b)],fill='#699da3',width=1)
        for key,c in grid['cells'].items():
            if not (x0-30<c['x']<x1+30 and y0-30<c['y']<y1+30): continue
            points=[xy(c['x']+grid['radius']*math.cos(math.radians(30+i*60)),c['y']+grid['radius']*math.sin(math.radians(30+i*60))) for i in range(6)]
            color='#168046' if integrated and key=='57_7' else '#aa731e' if key in conflicts else '#999999'
            d.line(points+[points[0]],fill=color,width=3 if integrated and key=='57_7' else 2 if key in conflicts else 1)
            x,y=xy(c['x'],c['y'])
            d.text((x-20,y-25),key,font=small,fill='#77521c',stroke_width=2,stroke_fill='white')
            currents=[v for v in c.get('fluvialCurrents',[]) if v.get('courseId') in CODES]
            for i,v in enumerate(currents):
                cx=x+25*(i-(len(currents)-1)/2)
                vx,vy=v.get('xKnot',0),v.get('yKnot',0); norm=math.hypot(vx,vy)
                if norm:
                    ux,uy=vx/norm,vy/norm; b=(cx+17*ux,y+17*uy)
                    d.line([(cx-12*ux,y-12*uy),b],fill='#215fa0',width=3)
                    d.polygon([b,(b[0]-8*ux+4*uy,b[1]-8*uy-4*ux),(b[0]-8*ux-4*uy,b[1]-8*uy+4*ux)],fill='#215fa0')
                d.text((x-28,y+20+i*18),f"{CODES[v['courseId']]} {v.get('speedKnot')} nd / {v.get('dirToDeg')}°",font=small,fill='#215fa0',stroke_width=2,stroke_fill='white')
        for cid,curve in curves.items():
            for seg in curve:
                n=max(2,math.ceil(seg.length()/.4))
                pts=[xy(seg.point(i/n).real,seg.point(i/n).imag) for i in range(n+1)]
                d.line(pts,fill='#168046',width=4)
            for mark,p in [('début',curve.start),('fin',curve.end)]:
                x,y=xy(p.real,p.imag)
                d.ellipse((x-5,y-5,x+5,y+5),fill='#168046',outline='white',width=2)
                offsets={'balsas':(8,-38),'balsas-b':(-80,10),'atoyac':(25,-65),'zacatula':(45,12)}
                dx,dy=offsets[cid] if mark=='fin' else (-45,-42) if cid=='balsas-b' else (8,-18)
                if mark=='fin': d.line([(x,y),(x+dx,y+dy+8)],fill='#168046',width=1)
                d.text((x+dx,y+dy),CODES[cid]+' '+mark,font=small,fill='#126734',stroke_width=2,stroke_fill='white')
        bx,by=xy(548,2720)
        d.text((bx+35,by+10),'BA — Baie de Zacatula',font=font,fill='#7a39a4',stroke_width=2,stroke_fill='white')
        sheet=Image.new('RGB',(panel.width,panel.height+150),'#faf8f2');sd=ImageDraw.Draw(sheet)
        lines=['Lot 36 — géométries utilisateur intégrées ; cellules et courants à réconcilier',
               'B = Balsas ; B-B = Balsas B ; Z = Zacatula ; AT = Atoyac. Axes verts, terminaux ronds.',
               'Violet : baie (surface utilisable) ; cyan : masque ; ocre : cellule en conflit.',
               'Bleu : courants hérités (identité, nd, degrés). Aucun courant nouveau calculé.']
        if review:
            lines[0]='Lot 37 — revue de l’export Balsas, sans intégration'
            lines[2]='Violet : baie utilisable ; cyan : masque ; ocre : nature, affectation ou raccord à vérifier.'
            lines[3]='Bleu : courants de l’export utilisateur (identité, nd, degrés). Données sources inchangées.'
        if integrated:
            lines[0]='Lot 38 — export Balsas intégré ; 1611 courants, 14743 cellules'
            lines[2]='Violet : baie utilisable ; cyan : masque ; vert renforcé : 57_7 confirmé par l’utilisateur.'
            lines[3]='61_9 supprimée ; bleu : courants utilisateur intégrés. Aucun tracé ni masque modifié.'
        for i,line in enumerate(lines): sd.text((12,8+i*29),line,font=font,fill='#333333')
        sheet.paste(panel,(0,140));sheet.save(BASE/'Controles'/name)
    lot=38 if integrated else 37 if review else 36
    view((320,2260,810,2780),3,f'controle-lot-{lot}.png')
    view((430,2500,720,2780),5,f'controle-lot-{lot}-detail.png')
    print(f'Contrôles lot {lot} et détail enregistrés.')

if __name__ == '__main__':
    render()
