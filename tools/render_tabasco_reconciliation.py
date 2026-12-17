"""Contrôle Jaillot + hexagones OCEAN + axes, sans dessin ni courant synthétique."""
from pathlib import Path
import json, math, xml.etree.ElementTree as ET
from PIL import Image, ImageDraw, ImageFont
from svgpathtools import parse_path

REPO=Path(__file__).resolve().parents[1]
BASE=REPO.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'
CODES={'tabasco':'T','tabasco-b':'T-B','tabasco-c':'T-C','usumacinta':'U','usumacinta-b':'U-B','usumacinta-c':'U-C','san-pedro-y-san-pablo':'SP'}

def render():
    proof=json.loads((BASE/'Audit-OCEAN/Reconciliation-Tabasco/repartition-20-courants.json').read_text(encoding='utf-8'))
    grid=json.loads((BASE/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
    root=ET.parse(BASE/'pavillon-noir-reference-fluviale.svg').getroot()
    source=Image.open(REPO/'medias/cartes/jaillot-1708.jpg').convert('RGB')
    curves={e.get('data-course-id'):parse_path(e.get('d')) for e in root.iter() if e.get('data-course-id') in CODES}
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
    small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
    title=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',23)
    def view(box,scale,detail=False):
        x0,y0,x1,y1=box
        im=source.crop(box).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS).convert('RGBA')
        overlay=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(overlay)
        xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
        for row in proof['lignes']:
            cell=grid['cells'][row['cellule']];x,y=cell['x'],cell['y']
            points=[xy(x+grid['radius']*math.cos(math.radians(30+i*60)),y+grid['radius']*math.sin(math.radians(30+i*60))) for i in range(6)]
            auto=bool(row['destinationAutomatique'])
            color=(22,128,70,230) if auto else (168,111,20,255)
            d.polygon(points,fill=(110,210,120,45) if auto else (245,190,55,95))
            d.line(points+[points[0]],fill=color,width=3)
        im=Image.alpha_composite(im,overlay).convert('RGB');d=ImageDraw.Draw(im)
        # Le masque porte les rives/îles ; il ne fournit pas de courant.
        for record in grid['bounds'].values():
            z=record['zone']
            for ring in [z['exterior']]+z.get('holes',[]):
                for a,b in zip(ring,ring[1:]+ring[:1]):
                    if x0<=a[0]<=x1 and y0<=a[1]<=y1 and x0<=b[0]<=x1 and y0<=b[1]<=y1:
                        d.line([xy(*a),xy(*b)],fill='#699da3',width=1)
        for cid,curve in curves.items():
            for seg in curve:
                n=max(2,math.ceil(seg.length()/.5))
                for i in range(n):
                    a,b=seg.point(i/n),seg.point((i+1)/n)
                    if x0<=a.real<=x1 and y0<=a.imag<=y1 and x0<=b.real<=x1 and y0<=b.imag<=y1:
                        d.line([xy(a.real,a.imag),xy(b.real,b.imag)],fill='#168046',width=4)
            for endpoint in [curve.start,curve.end]:
                if x0<=endpoint.real<=x1 and y0<=endpoint.imag<=y1:
                    x,y=xy(endpoint.real,endpoint.imag);d.ellipse((x-5,y-5,x+5,y+5),fill='#168046',outline='white',width=2)
        for row in proof['lignes']:
            cell=grid['cells'][row['cellule']];x,y=xy(cell['x'],cell['y'])
            if not (0<x<im.width and 0<y<im.height):continue
            auto=row['destinationAutomatique'];label=row['cellule']+'  '+(CODES[auto] if auto else '?')
            d.text((x-40,y-30),label,font=small,fill='#155b33' if auto else '#805114',stroke_width=2,stroke_fill='white')
            current=row['avant'];vx,vy=current.get('xKnot',0),current.get('yKnot',0);norm=math.hypot(vx,vy)
            if norm:
                ux,uy=vx/norm,vy/norm;a=(x-12*ux,y-12*uy);b=(x+17*ux,y+17*uy)
                d.line([a,b],fill='#215fa0',width=3)
                d.polygon([b,(b[0]-8*ux+4*uy,b[1]-8*uy-4*ux),(b[0]-8*ux-4*uy,b[1]-8*uy+4*ux)],fill='#215fa0')
        if not detail:
            labels={'tabasco':(1705,3090),'tabasco-b':(1772,3002),'tabasco-c':(1807,3080),'usumacinta':(1980,3005),'usumacinta-b':(1885,2918),'usumacinta-c':(2000,2870),'san-pedro-y-san-pablo':(1923,3062)}
            for cid,pos in labels.items():
                x,y=xy(*pos);label=CODES[cid]+' — '+('San Pedro y San Pablo' if cid=='san-pedro-y-san-pablo' else cid)
                width=d.textbbox((0,0),label,font=font)[2];x=max(5,min(im.width-width-5,x))
                d.text((x,y),label,font=font,fill='#126734',stroke_width=2,stroke_fill='white')
        return im
    # L'ensemble des vingt anciennes cellules et les sept cours du secteur.
    panel=view((1605,2805,2090,3150),3)
    width=panel.width+690;height=max(panel.height+165,1240)
    sheet=Image.new('RGB',(width,height),'#faf8f2');d=ImageDraw.Draw(sheet)
    d.text((15,12),'Tabasco–Usumacinta : 13 courants répartis automatiquement, 7 cas à arbitrer',font=title,fill='#222222')
    d.text((15,48),'Fond vert : intersection unique | Ocre : plusieurs axes ou absence de tracé | Bleu : vecteur hérité, conservé',font=font,fill='#333333')
    d.text((15,75),'Axes verts identifiés ; ronds blancs/verts : extrémités. Cyan fin : masque navigable. Aucune géométrie modifiée.',font=font,fill='#333333')
    sheet.paste(panel,(10,110));x=panel.width+30;y=115
    d.text((x,y),'Répartition des 20 courants (identité seule)',font=font,fill='#222222');y+=35
    for row in proof['lignes']:
        auto=row['destinationAutomatique'];color='#168046' if auto else '#9c6819'
        targets=CODES[auto] if auto else ' / '.join(CODES[c] for c in row['candidats']) or 'aucun axe dans la cellule'
        d.text((x,y),row['cellule']+'  →  '+targets,font=font,fill=color)
        if not auto:d.text((x,y+21),'SP déjà présent ; ancien courant en double ?' if row['decision']=='arbitrage-doublon-existant' else 'À arbitrer ; ancien courant non réattribué',font=small,fill='#79531a')
        y+=47
    d.text((x,y+5),'T = Tabasco ; U = Usumacinta ; SP = San Pedro y San Pablo',font=small,fill='#333333')
    d.text((15,height-48),'Les cellules avec plusieurs cours peuvent nécessiter plusieurs courants distincts ; aucun n’a été copié ou inventé.',font=font,fill='#333333')
    folder=BASE/'Controles';folder.mkdir(exist_ok=True)
    sheet.save(folder/'controle-lot-30.png')
    detail=view((1825,2840,2020,3100),5,True)
    sheet=Image.new('RGB',(detail.width+25,detail.height+105),'#faf8f2');d=ImageDraw.Draw(sheet)
    d.text((12,10),'Détail : cellules denses et cas en ocre',font=title,fill='#222222')
    d.text((12,45),'Flèches bleues = anciens courants, pas des sens calculés depuis le SVG.',font=small,fill='#333333');sheet.paste(detail,(10,80))
    sheet.save(folder/'controle-lot-30-detail.png')
    print('Contrôles lot 30 et détail enregistrés.')

if __name__=='__main__':render()
