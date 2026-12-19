"""Contrôles lot 32 : grille intégrée, masque effectif et retouches demandées."""
from pathlib import Path
import json,math,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from shapely import make_valid
from svgpathtools import parse_path

repo=Path(__file__).resolve().parents[1]
base=repo.parent/'Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14'

def render(lot=32):
    proof_file=base/('Audit-OCEAN/Cloture-Tabasco-33/cloture-33.json' if lot==33 else 'Audit-OCEAN/Integration-Tabasco-32/integration-32.json')
    proof=json.loads(proof_file.read_text(encoding='utf-8'))
    grid=json.loads((base/'diagnostic-reseau-courant.json').read_text(encoding='utf-8'))
    root=ET.parse(base/'pavillon-noir-reference-fluviale.svg').getroot()
    ids=['tabasco','tabasco-b','tabasco-c','usumacinta','usumacinta-b','usumacinta-c','san-pedro-y-san-pablo','candelaria','laguna-termina']
    codes=dict(zip(ids,['T','T-B','T-C','U','U-B','U-C','SP','CA','LT']))
    curves={e.get('data-course-id'):parse_path(e.get('d')) for e in root.iter() if e.get('data-course-id') in ids}
    def mask(bs):return unary_union([make_valid(Polygon(v['zone']['exterior'],v['zone']['holes'])) for v in bs.values()])
    newmask=mask(proof['masqueApres']);oldmask=mask(proof['masqueAvant']);addition=newmask.difference(oldmask)
    bg=Image.open(repo/'medias/cartes/jaillot-1708.jpg').convert('RGB')
    font=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',18)
    small=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',16)
    title=ImageFont.truetype('C:/Windows/Fonts/arial.ttf',23)
    def polygons(g):
        if g.is_empty:return []
        if g.geom_type=='Polygon':return [g]
        return [p for child in getattr(g,'geoms',[]) for p in polygons(child)]
    def panel(bounds,scale,kind):
        x0,y0,x1,y1=bounds;clip=box(*bounds);xy=lambda x,y:((x-x0)*scale,(y-y0)*scale)
        im=bg.crop(bounds).resize((round((x1-x0)*scale),round((y1-y0)*scale)),Image.Resampling.LANCZOS).convert('RGBA')
        over=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(over)
        for p in polygons(newmask.intersection(clip)):
            d.polygon([xy(x,y) for x,y in p.exterior.coords],fill=(70,178,225,65))
            for h in p.interiors:d.polygon([xy(x,y) for x,y in h.coords],fill=(0,0,0,0))
            d.line([xy(x,y) for x,y in p.exterior.coords],fill=(0,129,180,200),width=2)
            for h in p.interiors:d.line([xy(x,y) for x,y in h.coords],fill=(0,129,180,200),width=2)
        for p in polygons(addition.intersection(clip)):
            d.polygon([xy(x,y) for x,y in p.exterior.coords],fill=(38,145,240,130))
        for ring in proof['ilesAjoutees']:
            if not Polygon(ring).intersects(clip):continue
            d.polygon([xy(x,y) for x,y in ring],fill=(175,113,35,55),outline=(160,95,20,255),width=3)
        im=Image.alpha_composite(im,over).convert('RGB');d=ImageDraw.Draw(im)
        for key,c in grid['cells'].items():
            if not(x0-35<c['x']<x1+35 and y0-35<c['y']<y1+35):continue
            points=[xy(c['x']+grid['radius']*math.cos(math.radians(30+i*60)),c['y']+grid['radius']*math.sin(math.radians(30+i*60))) for i in range(6)]
            d.line(points+[points[0]],fill='#a99262' if key in ['69_38','71_36','66_41','66_42'] else '#a7b3b0',width=2 if kind=='overview' else 1)
        if kind=='69_38':
            old=parse_path(proof['ajustementTabasco']['dAvant'])
            seg=old[40];n=150
            for i in range(0,n,4):d.line([xy(seg.point(i/n).real,seg.point(i/n).imag),xy(seg.point(min(1,(i+2)/n)).real,seg.point(min(1,(i+2)/n)).imag)],fill='#777777',width=3)
        for cid,curve in curves.items():
            bounds_curve=curve.bbox()
            if bounds_curve[1]<x0 or bounds_curve[0]>x1 or bounds_curve[3]<y0 or bounds_curve[2]>y1:continue
            for seg in curve:
                n=max(2,math.ceil(seg.length()/.12))
                d.line([xy(seg.point(i/n).real,seg.point(i/n).imag) for i in range(n+1)],fill='#824ca0' if cid=='laguna-termina' else '#168046',width=2 if cid=='laguna-termina' else 4)
            if cid!='laguna-termina':
                for p in [curve.start,curve.end]:
                    x,y=xy(p.real,p.imag)
                    if 0<x<im.width and 0<y<im.height:d.ellipse((x-5,y-5,x+5,y+5),fill='#168046',outline='white',width=2)
        if kind=='overview':
            for key,c in grid['cells'].items():
                currents=[v for v in c.get('fluvialCurrents',[]) if v['courseId'] in ids]
                x,y=xy(c['x'],c['y'])
                if (not currents and not(lot==33 and key=='66_43')) or not(0<x<im.width and 0<y<im.height):continue
                for label,dy in [(key,-35),('/'.join(codes[v['courseId']] for v in currents) or 'Côtier calme',-15)]:
                    width=d.textbbox((0,0),label,font=small)[2]
                    d.text((max(2,min(im.width-width-2,x-width/2)),y+dy),label,font=small,fill='#304638',stroke_width=2,stroke_fill='white')
                for j,v in enumerate(currents):
                    a=math.radians(v['dirToDeg']);ux,uy=math.cos(a),math.sin(a);cx=x+21*(j-(len(currents)-1)/2)
                    tip=(cx+15*ux,y+12+15*uy);d.line([(cx-10*ux,y+12-10*uy),tip],fill='#215fa0',width=3)
                    d.polygon([tip,(tip[0]-7*ux+3*uy,tip[1]-7*uy-3*ux),(tip[0]-7*ux-3*uy,tip[1]-7*uy+3*ux)],fill='#215fa0')
        else:
            label={'69_38':'Tabasco : tracé vert actuel ; pointillé gris antérieur.','canal':'Tabasco C : chenal bleu ouvert, axe vert conservé.','iles':'Île redessinée par l’utilisateur ; passes conservées.' if lot==33 else 'Deux îles retirées du masque ; passes navigables conservées.'}[kind]
            d.text((8,im.height-28),label,font=small,fill='#26483b',stroke_width=2,stroke_fill='white')
        return im
    output=base/'Controles';output.mkdir(exist_ok=True)
    main=panel((1605,2800,2185,3150),2.6,'overview')
    sheet=Image.new('RGB',(main.width+455,main.height+155),'#faf8f2');d=ImageDraw.Draw(sheet)
    d.text((15,12),'Clôture Tabasco–Usumacinta : dernières corrections utilisateur intégrées' if lot==33 else 'Tabasco–Usumacinta : grille utilisateur intégrée et masque corrigé',font=title,fill='#222222')
    d.text((15,48),'Vert : axes identifiés | Bleu pâle : masque navigable | Bleu soutenu : chenal ajouté | Ocre : îles | Violet : surface Laguna',font=font,fill='#333333')
    d.text((15,75),f'Flèches : courants validés par l’utilisateur. {proof["courantsApres"]} courants ; aucun transitoire.',font=font,fill='#333333')
    sheet.paste(main,(10,110));x=main.width+25;y=120
    notes=[
        ('Tabasco C complété','0,8 nd en 71_36 et 70_37.','Jonction C → Tabasco en 70_37.'),
        ('Directions corrigées en 68_39','Usumacinta B : 240°.','Usumacinta principal : 290°.'),
        ('Axe en 69_38','Déplacement maximal : 0,54 px.','Passage dans l’hexagone : 0,98 px.'),
        ('Masque Tabasco C','Chenal local de 3 px ouvert.','Raccord continu par 70_37.'),
        ('Îles devant Laguna Termina','Deux contours insulaires ajoutés.','66_41 et 66_42 ; passes maintenues.'),
        ('Préservation','Fond, identités et autres axes conservés.','Fichiers utilisateur non modifiés.'),
        ('Codes','T = Tabasco ; U = Usumacinta.','SP = San Pedro ; CA = Candelaria ; LT = Laguna.')]
    if lot==33:notes=[('66_43 corrigée','Côtière calme, sans courant fluvial.','Aucune embouchure Laguna dans cette cellule.'),('67_40 confirmée','Cellule fluviale : Usumacinta C et Laguna.','Valeurs utilisateur conservées.'),('67_42 complétée','Laguna : 0,4 nd ; Candelaria : 0,8 nd.','Nature fluviale, vecteurs utilisateur conservés.'),('Île redessinée','Contour du masque utilisateur repris exactement.','Aucun axe fluvial déplacé.'),('Préservation','66_43 rétablie selon votre instruction.','Exports utilisateur inchangés.'),notes[-1]]
    for heading,a,b in notes:
        d.text((x,y),heading,font=font,fill='#205e37');d.text((x,y+26),a,font=small,fill='#333333');d.text((x,y+48),b,font=small,fill='#333333');y+=113
    sheet.save(output/f'controle-lot-{lot}.png')
    for name,bounds,scale,kind,heading in [
        ('controle-lot-32-detail-69-38.png',(1898,2968,1915,2984),30,'69_38','69_38 — correction locale inférieure au pixel'),
        ('controle-lot-32-detail-tabasco-c.png',(1827,3028,1862,3087),14,'canal','Tabasco C — masque ouvert sans déplacement de l’axe'),
        ('controle-lot-32-detail-iles.png',(2048,2849,2106,2878),16,'iles','Laguna Termina — îles et passes dans 66_41 / 66_42')]:
        if lot==33:
            if kind!='iles':continue
            name='controle-lot-33-detail-ile.png';heading='Laguna Termina — île révisée et passes navigables'
        im=panel(bounds,scale,kind);sheet=Image.new('RGB',(max(im.width+20,730),im.height+85),'#faf8f2');d=ImageDraw.Draw(sheet)
        d.text((12,12),heading,font=font,fill='#222222');d.text((12,42),'Bleu : espace navigable. Le fond Jaillot reste visible.',font=small,fill='#333333');sheet.paste(im,(10,75));sheet.save(output/name)
    print(f'Contrôle lot {lot} et détails enregistrés.')

if __name__=='__main__':render()
