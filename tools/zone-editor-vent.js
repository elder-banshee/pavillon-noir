    'use strict';

    // ANÉMOLOGIE — vent par cellule de la grille OCEAN (même grille, mêmes outils de
    // sélection et même export que l'OCÉANOGRAPHIE, sans les courants).
    // Donnée : cell.vent = { dirFromDeg, speedKnot, xKnot, yKnot }
    //   dirFromDeg : provenance au compas (0 = Nord, 90 = Est), comme on nomme un vent ;
    //   speedKnot  : force en nœuds (0 = calme renseigné) ;
    //   xKnot/yKnot : vecteur vers lequel souffle le vent, axes de la carte (x vers l'Est,
    //                 y vers le Sud), calculé depuis les deux champs précédents.
    // Une cellule sans champ vent n'est pas renseignée.
    // Saisons : mêmes données dans ventHiver (novembre à avril) et ventEte (mai à octobre) ; le
    // menu « Saison » choisit le champ affiché et édité.

    const VENT_SAISONS = { vent: 'année', ventHiver: 'hiver', ventEte: 'été' };
    let ventChampEdite = 'vent';
    document.getElementById('vent-saison')?.addEventListener('change', (e) => {
      ventChampEdite = VENT_SAISONS[e.target.value] ? e.target.value : 'vent';
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.SEA_PANEL);
    });

    const VENT_ECHELLE_NOEUDS = 30; // haut du dégradé de couleur
    const VENT_ROSE = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSO', 'SO', 'OSO', 'O', 'ONO', 'NO', 'NNO'];

    function ventCellule(cell) {
      const v = cell?.[ventChampEdite];
      return v && Number.isFinite(Number(v.speedKnot)) && Number.isFinite(Number(v.dirFromDeg)) ? v : null;
    }

    function ventRenseigne(cell) {
      return !!ventCellule(cell);
    }

    function ventRhumb(deg) {
      return VENT_ROSE[Math.round(normalizeAngle(Number(deg)) / 22.5) % 16];
    }

    function ventDepuisProvenance(dirFromDeg, speedKnot) {
      const dir = normalizeAngle(Number(dirFromDeg) || 0);
      const speed = Math.max(0, Number(speedKnot) || 0);
      const vers = (dir + 180) * Math.PI / 180;
      return {
        dirFromDeg: Math.round(dir * 10) / 10,
        speedKnot: Math.round(speed * 100) / 100,
        xKnot: Math.round(Math.sin(vers) * speed * 1000) / 1000,
        yKnot: Math.round(-Math.cos(vers) * speed * 1000) / 1000,
      };
    }

    function ventFiltreAccepte(cell) {
      const selected = oceanGridFilters.vent;
      return selected.has(ventRenseigne(cell) ? 'renseigne' : 'non-renseigne');
    }

    function ventCouleur(speed) {
      return oceanSpeedColor(speed, VENT_ECHELLE_NOEUDS);
    }

    // Couleur de la force du vent ; cellule non renseignée en gris léger. Pas de bordure :
    // celles d'OCÉANOGRAPHIE signalent la nature de navigation, sans objet pour le vent.
    function ventStyleCellule(cell) {
      return { ...ventRemplissage(cell), color: 'transparent', weight: 0 };
    }

    function ventRemplissage(cell) {
      const v = ventCellule(cell);
      if (!v) return { fillColor: 'rgba(118, 126, 140, 0.22)', fill: true, fillOpacity: 1 };
      const speed = Number(v.speedKnot);
      const [r, g, b] = ventCouleur(speed);
      const intensity = Math.max(0.3, Math.min(1, speed / VENT_ECHELLE_NOEUDS));
      return { fillColor: `rgba(${r}, ${g}, ${b}, ${0.42 + intensity * 0.38})`, fill: true, fillOpacity: 1 };
    }

    // Flèche vers où souffle le vent (la flèche de base pointe vers le haut = Nord).
    function ventFleches(entries) {
      if (!oceanGridArrowsVisible) return [];
      const grid = getOceanGrid();
      const radius = Number(grid.radiusPx) || SEA_CELL_SIZE / 2;
      const size = Math.max(16, Math.min(30, radius * 0.42));
      return entries.flatMap(([key, cell]) => {
        const v = ventCellule(cell);
        if (!v || !(Number(v.speedKnot) > 0)) return [];
        const center = oceanCellCenterFromKey(key, cell);
        return [oceanArrowSvgPath(center, normalizeAngle(Number(v.dirFromDeg) + 180), size, 'vent')];
      });
    }

    function ventResume(entries) {
      const renseignes = entries.filter(([, cell]) => ventRenseigne(cell));
      const forces = renseignes.map(([, cell]) => Number(cell.vent.speedKnot));
      const max = forces.length ? Math.max(...forces) : 0;
      const calmes = forces.filter(speed => speed === 0).length;
      const session = entries.filter(([key]) => sessionEditedOceanCellKeys.has(key)).length;
      return `${VENT_SAISONS[ventChampEdite]} - ${entries.length} cellules - vent renseigné ${renseignes.length} (dont calme ${calmes}) - non renseigné ${entries.length - renseignes.length} - max ${max.toFixed(1)} nd - session ${session}`;
    }

    function ventTexte(cell) {
      const v = ventCellule(cell);
      if (!v) return 'non renseigné';
      const speed = Number(v.speedKnot);
      if (speed === 0) return 'calme (0 nd)';
      return `de ${ventRhumb(v.dirFromDeg)} (${Number(v.dirFromDeg).toFixed(1)}°), ${speed.toFixed(1)} nd`;
    }

    function formatVentCellForPanel(key) {
      const cell = key ? getOceanGrid()?.cells?.[key] : null;
      if (!cell) return formatMissingOceanCellForPanel(key);
      const domain = OCEAN_DOMAIN_LABELS[cell.domain] || cell.domain || 'domaine n/a';
      const nature = oceanNavigationValue(cell)
        ? oceanNavigationTypes(cell).map(type => OCEAN_NAVIGATION_LABELS[type] || type).join(' + ')
        : OCEAN_NAVIGATION_LABELS['non-renseigne'];
      const badge = ventRenseigne(cell) ? '<span class="ocean-cell-badge manual">vent</span>' : '<span class="ocean-cell-badge">sans vent</span>';
      return [
        '<div class="ocean-cell-detail">',
        `<div class="ocean-cell-title">${escapeHtmlText(key)}${badge}</div>`,
        `<div class="sea-prop"><span>Domaine :</span> ${escapeHtmlText(domain)}</div>`,
        `<div class="sea-prop"><span>Nature :</span> ${escapeHtmlText(nature)}</div>`,
        `<div class="sea-prop"><span>Vent (${VENT_SAISONS[ventChampEdite]}) :</span> ${escapeHtmlText(ventTexte(cell))}</div>`,
        oceanCellEditing ? formatVentEditForm(cell) : oceanCellActionsHtml({ editLabel: 'Éditer' }),
        '</div>',
      ].join('');
    }

    function formatVentBatchPanel() {
      const entries = selectedOceanEntries();
      const renseignes = entries.filter(([, cell]) => ventRenseigne(cell)).length;
      const actionHtml = oceanCellEditing
        ? formatVentEditForm(entries.find(([, cell]) => ventRenseigne(cell))?.[1] || entries[0]?.[1])
        : oceanCellActionsHtml({ editLabel: 'Éditer tous' }).replace('</div>', '<button type="button" class="tool-btn" data-ocean-action="clear-selection">Tout désélectionner</button></div>');
      return [
        '<div class="ocean-cell-detail">',
        `<div class="ocean-cell-title">Sélection multiple (${entries.length} cellules)<span class="ocean-cell-badge">édition commune</span></div>`,
        `<div class="sea-prop"><span>Vent :</span> ${renseignes} renseigné(s), ${entries.length - renseignes} non renseigné(s)</div>`,
        '<div class="sea-prop"><span>Application :</span> les valeurs saisies seront appliquées à toutes les cellules sélectionnées.</div>',
        actionHtml,
        '</div>',
      ].join('');
    }

    function formatVentEditForm(cell) {
      if (!cell) return '';
      const v = ventCellule(cell) || { dirFromDeg: 67.5, speedKnot: 15 };
      const dir = normalizeAngle(Number(v.dirFromDeg));
      const speed = Number(v.speedKnot);
      return [
        '<div class="ocean-cell-form">',
        '<label>Provenance (°)',
        `<input id="vent-dir" type="number" min="0" max="359.9" step="0.1" value="${escapeAttr(dir.toFixed(1))}">`,
        '</label>',
        '<div class="sea-prop"><span>Compas :</span> d’où vient le vent ; 0 = N, 45 = NE, 67,5 = ENE, 90 = E, 180 = S, 270 = O.</div>',
        '<label>Vitesse (nd)',
        `<input id="vent-speed" type="number" min="0" step="0.1" value="${escapeAttr(speed.toFixed(1))}">`,
        '</label>',
        '<div class="sea-prop"><span>Calme :</span> vitesse 0.</div>',
        '</div>',
        '<div class="ocean-cell-actions">',
        '<button type="button" class="tool-btn" data-ocean-action="apply">Appliquer</button>',
        '<button type="button" class="tool-btn" data-ocean-action="cancel">Annuler</button>',
        '<button type="button" class="tool-btn" data-ocean-action="vent-effacer" title="Retirer le vent des cellules : elles redeviennent non renseignées">Effacer le vent</button>',
        '</div>',
      ].join('');
    }

    function applyVentCellEdit() {
      const targets = oceanEditTargets();
      if (!targets.length) return;
      const dirInput = document.getElementById('vent-dir');
      const speedInput = document.getElementById('vent-speed');
      const dir = Number(dirInput?.value);
      const speed = Number(speedInput?.value);
      if (!Number.isFinite(dir)) {
        alert('La provenance doit être un nombre en degrés.');
        dirInput?.focus();
        return;
      }
      if (!Number.isFinite(speed) || speed < 0) {
        alert('La vitesse doit être un nombre positif ou nul.');
        speedInput?.focus();
        return;
      }
      pushUndo('Modifier le vent');
      const vent = ventDepuisProvenance(dir, speed);
      targets.forEach(cell => { cell[ventChampEdite] = { ...vent }; });
      oceanTargetKeys().forEach(key => sessionEditedOceanCellKeys.add(key));
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    function effacerVentCellules() {
      const targets = oceanEditTargets().filter(cell => cell[ventChampEdite]);
      if (!targets.length) {
        oceanCellEditing = false;
        refresh(R.SEA_PANEL);
        return;
      }
      pushUndo('Effacer le vent');
      targets.forEach(cell => { delete cell[ventChampEdite]; });
      oceanTargetKeys().forEach(key => sessionEditedOceanCellKeys.add(key));
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }
