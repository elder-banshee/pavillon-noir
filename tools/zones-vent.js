'use strict';
(() => {
  const key = 'pn-zones-vent-v2', svg = document.querySelector('#carte'), layer = document.querySelector('#zones'), handles = document.querySelector('#handles'), list = document.querySelector('#legende'), status = document.querySelector('#status');
  const clone = value => JSON.parse(JSON.stringify(value));
  const valide = data => data && (data.version === 1 || data.version === 2) && data.points && Array.isArray(data.zones) && data.zones.length > 0 && data.zones.every(z => typeof z.nom === 'string' && typeof z.couleur === 'string' && Array.isArray(z.contour) && z.contour.length >= 3 && z.contour.every(id => Array.isArray(data.points[id]) && data.points[id].length === 2 && data.points[id].every(Number.isFinite)));
  let data = clone(ZONES_VENT_PROPOSITION), selected = 1, drag = null, view = [0, 0, 8500, 5320];
  try { const saved = JSON.parse(localStorage.getItem(key)); if (valide(saved)) data = saved; } catch (_) { status.textContent = 'Impossible de lire la sauvegarde locale.'; }
  const el = (name, attrs) => { const n = document.createElementNS('http://www.w3.org/2000/svg', name); Object.entries(attrs).forEach(([k,v]) => n.setAttribute(k,v)); return n; };
  function save() { try { localStorage.setItem(key, JSON.stringify(data)); status.textContent = 'Modifications enregistrées dans ce navigateur.'; } catch (_) { status.textContent = 'Sauvegarde locale impossible : exportez votre travail.'; } }
  function render() {
    layer.replaceChildren(); handles.replaceChildren(); list.replaceChildren();
    data.zones.forEach(z => {
      const p = el('polygon', { points: z.contour.map(id => data.points[id].join(',')).join(' '), fill: z.couleur, class: 'region' + (z.id === selected ? ' active' : '') });
      p.addEventListener('pointerdown', e => { e.stopPropagation(); selected = z.id; render(); }); layer.append(p);
      const button = document.createElement('button'); button.className = 'zone' + (z.id === selected ? ' active' : '');
      const swatch = document.createElement('span'); swatch.className = 'swatch'; swatch.style.background = z.couleur;
      const text = document.createElement('span'); text.textContent = `${z.id}. ${z.nom}`; const detail = document.createElement('small'); detail.textContent = z.axe || (z.direction && z.noeuds != null ? z.direction + " · " + z.noeuds + " nœuds" : "Direction et force à déterminer"); text.append(detail); button.append(swatch, text); button.onclick = () => { selected = z.id; render(); }; list.append(button);
    });
    const zone = data.zones.find(z => z.id === selected); if (!zone) return;
    zone.contour.forEach(id => { const [x,y] = data.points[id]; const c = el('circle', {cx:x,cy:y,r:Math.max(14,view[2]/250),class:'handle'}); c.addEventListener('pointerdown', e => { e.stopPropagation(); drag={id}; svg.setPointerCapture(e.pointerId); }); handles.append(c); });
  }
  function coords(e) { const pt = svg.createSVGPoint(); pt.x=e.clientX; pt.y=e.clientY; return pt.matrixTransform(svg.getScreenCTM().inverse()); }
  function updateView() { svg.setAttribute('viewBox',view.join(' ')); }
  svg.addEventListener('pointerdown', e => { if(e.button!==0)return; const p=coords(e); drag={pan:true,x:p.x,y:p.y,view:[...view]}; svg.setPointerCapture(e.pointerId); svg.classList.add('dragging'); });
  svg.addEventListener('pointermove', e => { if(!drag)return; const p=coords(e); if(drag.id){ data.points[drag.id]=[Math.round(Math.max(0,Math.min(8500,p.x))),Math.round(Math.max(0,Math.min(5320,p.y)))]; render(); } else { view[0]+=drag.x-p.x; view[1]+=drag.y-p.y; updateView(); } });
  svg.addEventListener('pointerup', () => { if(drag?.id) save(); drag=null; svg.classList.remove('dragging'); });
  svg.addEventListener('pointercancel', () => { if(drag?.id) save(); drag=null; svg.classList.remove('dragging'); });
  svg.addEventListener('wheel', e => { e.preventDefault(); const p=coords(e), factor=e.deltaY<0?.8:1.25, width=Math.max(500,Math.min(17000,view[2]*factor)), f=width/view[2]; view=[p.x-(p.x-view[0])*f,p.y-(p.y-view[1])*f,width,view[3]*f]; updateView(); render(); },{passive:false});
  document.querySelector('#exporter').onclick = () => { const url=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)+'\n'],{type:'application/json'})); const a=document.createElement('a'); a.href=url; a.download='zones-vent.json'; a.click(); setTimeout(()=>URL.revokeObjectURL(url),1000); };
  document.querySelector('#importer').onchange = async e => { try { const imported=JSON.parse(await e.target.files[0].text()); if(!valide(imported)) throw Error('format invalide'); data=imported; save(); render(); } catch (_) { status.textContent='Fichier invalide : import annulé.'; } e.target.value=''; };
  document.querySelector('#reset').onclick = () => { if(!confirm('Rétablir les contours initiaux ? Exportez vos modifications avant de continuer.'))return; data=clone(ZONES_VENT_PROPOSITION); save(); render(); };
  render();
})();
