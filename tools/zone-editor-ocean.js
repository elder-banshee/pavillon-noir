    'use strict';

    // OCÉANOGRAPHIE — grille OCEAN, cellules, vecteurs et édition par lots.

    function oceanNavigationTypes(cell) {
      const valid = new Set(['fluviale', 'cotiere', 'hauturiere']);
      const types = Array.isArray(cell?.naturesNav)
        ? cell.naturesNav.filter(type => valid.has(type))
        : (valid.has(cell?.natureNav) ? [cell.natureNav] : ['hauturiere']);
      return [...new Set(types)];
    }

    function oceanNavigationValue(cell) {
      if (!cell?.natureNav && !Array.isArray(cell?.naturesNav)) return '';
      return oceanNavigationTypes(cell).sort().join('+');
    }

    function oceanNavigationCombinationAllowed(types) {
      const selected = new Set(types || []);
      return !(selected.has('fluviale') && selected.has('hauturiere'));
    }

    function oceanNavigationCategory(cell) {
      if (!cell?.natureNav && !Array.isArray(cell?.naturesNav)) return 'non-renseigne';
      const types = oceanNavigationTypes(cell);
      return types.length > 1 ? 'multiple' : (types[0] || 'non-renseigne');
    }

    const OCEAN_NAVIGATION_LABELS = {
      hauturiere: 'Haute-mer',
      cotiere: 'Côtière',
      fluviale: 'Fluviale',
      multiple: 'Multiple',
      'non-renseigne': 'Non renseignée',
    };

    function oceanNatureFilterMatches(cell) {
      const selected = oceanGridFilters.nature;
      if (!selected.size) return true;
      const category = oceanNavigationCategory(cell);
      if (category === 'non-renseigne') return selected.has(category);
      const types = oceanNavigationTypes(cell);
      return (types.length > 1 && selected.has('multiple'))
        || types.some(type => selected.has(type));
    }

    function oceanDisplayedNatureCategory(cell) {
      const category = oceanNavigationCategory(cell);
      if (category !== 'multiple') return category;
      const selected = oceanGridFilters.nature;
      if (!selected.size || selected.has('multiple')) return 'multiple';
      const displayedTypes = oceanNavigationTypes(cell).filter(type => selected.has(type));
      return displayedTypes.length > 1 ? 'multiple' : (displayedTypes[0] || 'multiple');
    }

    function hasOceanMainCurrentData(cell) {
      if (!cell) return false;
      if (cell.source === 'calm' && oceanCellSpeed(cell) === 0
        && !(Number(cell.sources) > 0) && !(Number(cell.sourceCells) > 0)) return false;
      return cell.source === 'manual'
        || cell.source === 'voisines'
        || cell.calmeRenseigne === true
        || Number(cell.sources) > 0
        || Number(cell.sourceCells) > 0
        || oceanCellSpeed(cell) > 0
        || (cell.source && cell.source !== 'calm');
    }

    function oceanCurrentCategory(cell) {
      if (hasOceanCoastalCurrent(cell)) return 'double';
      return hasOceanMainCurrentData(cell) ? 'renseigne' : 'non-renseigne';
    }

    function oceanFluvialCurrents(cell) {
      return Array.isArray(cell?.fluvialCurrents)
        ? cell.fluvialCurrents.filter(current => current && typeof current === 'object')
        : [];
    }

    function hasOceanFluvialCurrent(cell) {
      return oceanFluvialCurrents(cell).length > 0;
    }

    function oceanFluvialCourseId(current) {
      return String(current?.courseId || current?.riverId || '').trim();
    }

    function oceanFluvialCourseName(current, grid = getOceanGrid()) {
      const courseId = oceanFluvialCourseId(current);
      // riverId n'est conservé dans le courant que pour la lecture d'anciens exports.
      return String(oceanFluvialCourses(grid)[courseId]?.riverId || current?.riverId || courseId);
    }

    function oceanFluvialCurrentRecord(current, courseId = oceanFluvialCourseId(current)) {
      const record = { ...current, courseId };
      delete record.riverId;
      return record;
    }

    function oceanFluvialCurrentByCourseId(cell, courseId) {
      return oceanFluvialCurrents(cell)
        .find(current => oceanFluvialCourseId(current) === String(courseId || ''));
    }

    function oceanFluvialBranchLabel(branch) {
      const value = String(branch || '').trim();
      return /^[a-z]$/i.test(value) ? value.toUpperCase() : value;
    }

    function oceanFluvialCourseIdentity(cell, courseId, grid = getOceanGrid()) {
      const stableId = String(courseId || '').trim();
      const current = oceanFluvialCurrentByCourseId(cell, stableId);
      const courses = oceanFluvialCourses(grid);
      const registered = courses[stableId] || null;
      const name = String(registered?.riverId || oceanFluvialCourseName(current, grid) || stableId);
      const watercourseId = String(registered?.watercourseId || stableId);
      const branch = oceanFluvialBranchLabel(registered?.branch);
      const siblingCount = Object.entries(courses)
        .filter(([, course]) => String(course?.watercourseId || '') === watercourseId)
        .length;
      const sameNameCount = oceanFluvialCurrents(cell)
        .filter(item => oceanFluvialCourseName(item, grid) === name).length;
      const qualifier = branch || stableId;
      const explicitBranch = branch && branch.toLowerCase() !== 'main';
      const label = qualifier && (explicitBranch || siblingCount > 1 || sameNameCount > 1)
        ? `${name} [${qualifier}]`
        : name;
      return { courseId: stableId, name, watercourseId, branch, label };
    }

    function oceanFluvialCourseLabel(cell, courseId, grid = getOceanGrid()) {
      return oceanFluvialCourseIdentity(cell, courseId, grid).label;
    }

    // Accès par tirant d'eau : calcul partagé avec le pilote (js/fleuves-acces.js).
    // Couleur par palier : [tirant maximal du palier, couleur, légende].
    const OCEAN_FLUVIAL_ACCESS_COLORS = [
      [1.5, '#c81e1e', '1,5 m ou moins'],
      [2.5, '#ffe14d', 'jusqu’à 2,5 m'],
      [3.5, '#d633ff', 'jusqu’à 3,5 m'],
      [FleuvesAcces.LIBRE - 1, '#2f7bff', 'plus de 3,5 m'],
      [FleuvesAcces.LIBRE, '#1fd35f', 'Libre'],
    ];

    function oceanFluvialAccessColor(max) {
      return OCEAN_FLUVIAL_ACCESS_COLORS.find(([palier]) => max <= palier)[1];
    }

    function oceanFluvialAccess(cellKey, courseId, grid = getOceanGrid()) {
      return FleuvesAcces.calculer(grid).get(courseId)?.cellules.get(cellKey) || null;
    }

    function oceanFluvialAccessLegendHtml() {
      return OCEAN_FLUVIAL_ACCESS_COLORS
        .map(([, color, label]) => `<span><i style="background:${color}"></i>${label}</span>`)
        .join('') + '<span><i class="regle"></i>Réglé dans la cellule</span>';
    }

    function nextOceanFluvialCourseId(riverId, grid = getOceanGrid()) {
      const slug = String(riverId || '')
        .normalize('NFD')
        .replace(/[\u0300-\u036f]/g, '')
        .toLowerCase()
        .replace(/[^a-z0-9]+/g, '-')
        .replace(/^-+|-+$/g, '') || 'cours';
      const used = new Set(Object.keys(oceanFluvialCourses(grid)));
      Object.values(grid?.cells || {}).forEach(cell => {
        oceanFluvialCurrents(cell).forEach(current => used.add(oceanFluvialCourseId(current)));
      });
      const base = slug;
      let candidate = base;
      let suffix = 2;
      while (used.has(candidate)) {
        candidate = `${base}-${suffix}`;
        suffix++;
      }
      return candidate;
    }

    function oceanFluvialCourses(grid = getOceanGrid()) {
      return grid?.fluvialCourses && typeof grid.fluvialCourses === 'object'
        ? grid.fluvialCourses
        : {};
    }

    function oceanFluvialMouths(grid = getOceanGrid()) {
      return Array.isArray(grid?.fluvialMouths) ? grid.fluvialMouths : [];
    }

    function oceanFluvialConnections(grid = getOceanGrid()) {
      return Array.isArray(grid?.fluvialConnections) ? grid.fluvialConnections : [];
    }

    function oceanFluvialConnectionEventId(connection) {
      return String(connection?.eventId || '').trim();
    }

    function oceanFluvialConnectionAnchorSignature(connection) {
      return [
        connection?.type,
        connection?.fromCourseId,
        connection?.fromCellKey,
        connection?.toCourseId,
        connection?.toCellKey,
      ].join('\u0000');
    }

    function oceanFluvialConnectionEventKey(connection) {
      const eventId = oceanFluvialConnectionEventId(connection);
      return eventId ? `event:${eventId}` : `anchor:${oceanFluvialConnectionAnchorSignature(connection)}`;
    }

    function nextOceanFluvialConnectionEventId(connections = oceanFluvialConnections()) {
      const used = new Set(connections.map(oceanFluvialConnectionEventId).filter(Boolean));
      let index = 1;
      while (used.has(`connection-event-${index}`)) index++;
      return `connection-event-${index}`;
    }

    function oceanFluvialConnectionAnchorsTouch(first, second, cells = getOceanGrid()?.cells || {}) {
      const firstKeys = [...new Set([first?.fromCellKey, first?.toCellKey].filter(Boolean))];
      const secondKeys = [...new Set([second?.fromCellKey, second?.toCellKey].filter(Boolean))];
      return firstKeys.some(firstKey => secondKeys.some(secondKey => (
        firstKey === secondKey
        || oceanHexNeighbourKeys(firstKey, cells[firstKey]).includes(secondKey)
      )));
    }

    function oceanFluvialOutlets(cell) {
      return Array.isArray(cell?.fluvialOutlets)
        ? cell.fluvialOutlets.filter(outlet => outlet && typeof outlet === 'object')
        : [];
    }

    function oceanFluvialRelations(cell) {
      return Array.isArray(cell?.fluvialRelations)
        ? cell.fluvialRelations.filter(relation => relation && typeof relation === 'object')
        : [];
    }

    function ensureOceanFluvialSchemaV2(grid) {
      if (!grid?.cells || Number(grid.fluvialSchemaVersion) >= 2) return grid;
      const courses = {};
      const mouths = [];
      const connections = [];
      const terminalEvents = new Map();
      const addTerminal = (courseId, type) => {
        if (!terminalEvents.has(courseId)) terminalEvents.set(courseId, []);
        terminalEvents.get(courseId).push(type);
      };
      Object.entries(grid.cells).forEach(([cellKey, cell]) => {
        oceanFluvialCurrents(cell).forEach(current => {
          const courseId = oceanFluvialCourseId(current);
          current.courseId = courseId;
          courses[courseId] ||= {
            watercourseId: courseId,
            riverId: current.riverId || courseId,
            branch: null,
          };
        });
        oceanFluvialOutlets(cell).forEach(outlet => {
          if (outlet.type === 'sea') {
            mouths.push({ courseId: outlet.riverId, cellKey });
            addTerminal(outlet.riverId, 'sea');
          } else if (outlet.type === 'junction') {
            connections.push({
              type: 'junction',
              fromCourseId: outlet.riverId,
              fromCellKey: cellKey,
              toCourseId: outlet.targetRiverId,
              toCellKey: cellKey,
            });
            addTerminal(outlet.riverId, 'junction');
          } else if (outlet.type === 'map-edge') {
            addTerminal(outlet.riverId, 'unresolved');
          }
        });
        oceanFluvialRelations(cell).forEach(relation => {
          if (relation.type !== 'fork') return;
          connections.push({
            type: 'fork',
            fromCourseId: relation.fromRiverId,
            fromCellKey: cellKey,
            toCourseId: relation.toRiverId,
            toCellKey: cellKey,
          });
        });
        delete cell.fluvialOutlets;
        delete cell.fluvialRelations;
      });
      Object.entries(courses).forEach(([courseId, course]) => {
        const events = terminalEvents.get(courseId) || [];
        const type = events[0] || 'unresolved';
        course.terminalPolicy = type === 'sea'
          ? { type: 'sea', mouthMode: events.length > 1 ? 'multiple' : 'single' }
          : type === 'junction'
            ? { type: 'junction' }
            : { type: 'unresolved', reason: 'Terminaison non localisée dans cette ancienne grille.' };
      });
      grid.fluvialSchemaVersion = 2;
      grid.fluvialCourses = courses;
      grid.fluvialMouths = mouths;
      grid.fluvialConnections = connections;
      return grid;
    }

    function pruneOceanFluvialTopology(grid = getOceanGrid()) {
      const present = (courseId, cellKey) => oceanFluvialCurrents(grid?.cells?.[cellKey])
        .some(current => oceanFluvialCourseId(current) === courseId);
      const activeCourseIds = new Set();
      Object.values(grid?.cells || {}).forEach(cell => {
        oceanFluvialCurrents(cell).forEach(current => activeCourseIds.add(oceanFluvialCourseId(current)));
      });
      grid.fluvialMouths = oceanFluvialMouths(grid)
        .filter(mouth => present(mouth.courseId, mouth.cellKey));
      grid.fluvialConnections = oceanFluvialConnections(grid)
        .filter(connection => present(connection.fromCourseId, connection.fromCellKey)
          && present(connection.toCourseId, connection.toCellKey));
      Object.keys(oceanFluvialCourses(grid)).forEach(courseId => {
        // Une identité SVG peut être valide sans cellule/courant déjà affecté.
        if (!activeCourseIds.has(courseId) && !grid.fluvialCourses[courseId].svgObjects?.length) delete grid.fluvialCourses[courseId];
      });
    }

    function oceanHexNeighbourKeys(key, cell) {
      const q = Number(cell?.q);
      const r = Number(cell?.r);
      if (!Number.isFinite(q) || !Number.isFinite(r)) return [];
      const diagonals = r & 1 ? [q, q + 1] : [q - 1, q];
      return [
        `${r}_${q - 1}`, `${r}_${q + 1}`,
        `${r - 1}_${diagonals[0]}`, `${r - 1}_${diagonals[1]}`,
        `${r + 1}_${diagonals[0]}`, `${r + 1}_${diagonals[1]}`,
      ];
    }

    function buildOceanFluvialDiagnostics() {
      const grid = getOceanGrid();
      const cells = grid?.cells || {};
      const courses = oceanFluvialCourses(grid);
      const mouths = oceanFluvialMouths(grid);
      const connections = oceanFluvialConnections(grid);
      const occurrences = new Map();
      const invalidCellReasons = new Map();
      const warningCellReasons = new Map();
      const addReason = (key, reason) => {
        if (!invalidCellReasons.has(key)) invalidCellReasons.set(key, []);
        if (!invalidCellReasons.get(key).includes(reason)) invalidCellReasons.get(key).push(reason);
      };
      const addWarning = (key, reason) => {
        if (!warningCellReasons.has(key)) warningCellReasons.set(key, []);
        if (!warningCellReasons.get(key).includes(reason)) warningCellReasons.get(key).push(reason);
      };
      const addCourseReason = (courseId, reason) => {
        (occurrences.get(courseId) || []).forEach(key => addReason(key, reason));
      };
      Object.entries(cells).forEach(([key, cell]) => {
        const cellCourseIds = new Set();
        oceanFluvialCurrents(cell).forEach(current => {
          const courseId = oceanFluvialCourseId(current);
          if (!courseId) {
            addReason(key, 'courant sans identifiant de tracé');
            return;
          }
          if (cellCourseIds.has(courseId)) {
            addReason(key, `identifiant de tracé dupliqué : « ${courseId} »`);
            return;
          }
          cellCourseIds.add(courseId);
          if (!occurrences.has(courseId)) occurrences.set(courseId, []);
          occurrences.get(courseId).push(key);
          const registered = courses[courseId];
          if (!registered) addReason(key, `tracé non enregistré : « ${courseId} »`);
          else if (current.riverId && String(registered.riverId || '') !== String(current.riverId)) {
            addWarning(key, `nom différent du registre : « ${current.riverId} » / « ${registered.riverId} »`);
          }
          if (registered?.identityMigrationPending) addWarning(key, 'Identité héritée à répartir lors de la réconciliation sectorielle.');
        });
      });

      // Une famille rassemble des cours/bras dont les noms SVG peuvent différer.
      // Le seul partage de watercourseId n'impose pas un nom lisible commun.

      const disconnectedRiverIds = new Set();
      occurrences.forEach((keys, courseId) => {
        const remaining = new Set(keys);
        let components = 0;
        while (remaining.size) {
          components++;
          const seed = remaining.values().next().value;
          const queue = [seed];
          remaining.delete(seed);
          while (queue.length) {
            const key = queue.shift();
            oceanHexNeighbourKeys(key, cells[key]).forEach(nextKey => {
              if (!remaining.has(nextKey)) return;
              const present = oceanFluvialCurrents(cells[nextKey])
                .some(current => oceanFluvialCourseId(current) === courseId);
              if (!present) return;
              remaining.delete(nextKey);
              queue.push(nextKey);
            });
          }
        }
        if (components > 1) {
          disconnectedRiverIds.add(courseId);
          keys.forEach(key => addReason(key, `« ${oceanFluvialCourseLabel(cells[key], courseId)} » discontinu`));
        }
      });

      const mouthsByCourse = new Map();
      mouths.forEach(mouth => {
        const cell = cells[mouth.cellKey];
        const present = oceanFluvialCurrents(cell)
          .some(current => oceanFluvialCourseId(current) === mouth.courseId);
        if (!present) {
          if (cell) addReason(mouth.cellKey, `embouchure d’un tracé absent : « ${mouth.courseId} »`);
          else addCourseReason(mouth.courseId, `embouchure dans une cellule absente : ${mouth.cellKey}`);
          return;
        }
        if (!oceanNavigationTypes(cell).includes('cotiere')) {
          addWarning(mouth.cellKey, `embouchure de « ${oceanFluvialCourseLabel(cell, mouth.courseId)} » hors cellule côtière`);
        }
        if (!mouthsByCourse.has(mouth.courseId)) mouthsByCourse.set(mouth.courseId, []);
        mouthsByCourse.get(mouth.courseId).push(mouth.cellKey);
      });

      const junctionsByCourse = new Map();
      const junctionEventKeysByCourse = new Map();
      const connectionEvents = new Map();
      const connectionSignatures = new Set();
      connections.forEach(connection => {
        const signature = [
          connection.type,
          connection.fromCourseId,
          connection.fromCellKey,
          connection.toCourseId,
          connection.toCellKey,
        ].join('\u0000');
        if (connectionSignatures.has(signature)) {
          addReason(connection.fromCellKey, 'connexion fluviale dupliquée');
          return;
        }
        connectionSignatures.add(signature);
        const eventId = oceanFluvialConnectionEventId(connection);
        if (eventId) {
          if (!connectionEvents.has(eventId)) connectionEvents.set(eventId, []);
          connectionEvents.get(eventId).push(connection);
        }
        const fromCell = cells[connection.fromCellKey];
        const toCell = cells[connection.toCellKey];
        const fromPresent = oceanFluvialCurrents(fromCell)
          .some(current => oceanFluvialCourseId(current) === connection.fromCourseId);
        const toPresent = oceanFluvialCurrents(toCell)
          .some(current => oceanFluvialCourseId(current) === connection.toCourseId);
        if (!['fork', 'junction'].includes(connection.type)
          || !fromPresent || !toPresent || connection.fromCourseId === connection.toCourseId) {
          if (fromCell) addReason(connection.fromCellKey, 'connexion fluviale invalide');
          if (toCell) addReason(connection.toCellKey, 'connexion fluviale invalide');
          return;
        }
        const adjacent = connection.fromCellKey === connection.toCellKey
          || oceanHexNeighbourKeys(connection.fromCellKey, fromCell).includes(connection.toCellKey);
        if (!adjacent) {
          addReason(connection.fromCellKey, `connexion non adjacente vers ${connection.toCellKey}`);
          addReason(connection.toCellKey, `connexion non adjacente depuis ${connection.fromCellKey}`);
        }
        if (connection.type === 'junction') {
          if (!junctionsByCourse.has(connection.fromCourseId)) junctionsByCourse.set(connection.fromCourseId, []);
          if (!junctionEventKeysByCourse.has(connection.fromCourseId)) {
            junctionEventKeysByCourse.set(connection.fromCourseId, new Set());
          }
          const eventKey = oceanFluvialConnectionEventKey(connection);
          if (!junctionEventKeysByCourse.get(connection.fromCourseId).has(eventKey)) {
            junctionEventKeysByCourse.get(connection.fromCourseId).add(eventKey);
            junctionsByCourse.get(connection.fromCourseId).push(connection);
          }
        }
      });

      connectionEvents.forEach((anchors, eventId) => {
        const definitionSignatures = new Set(anchors.map(connection => [
          connection.type,
          connection.fromCourseId,
          connection.toCourseId,
        ].join('\u0000')));
        if (anchors.length < 2) {
          anchors.forEach(connection => {
            addReason(connection.fromCellKey, `connexion multicellulaire « ${eventId} » avec un seul ancrage`);
            addReason(connection.toCellKey, `connexion multicellulaire « ${eventId} » avec un seul ancrage`);
          });
        }
        if (definitionSignatures.size > 1) {
          anchors.forEach(connection => {
            addReason(connection.fromCellKey, `événement de connexion incohérent : « ${eventId} »`);
            addReason(connection.toCellKey, `événement de connexion incohérent : « ${eventId} »`);
          });
        }
        const remaining = new Set(anchors.slice(1));
        const connected = [anchors[0]];
        while (remaining.size) {
          const next = [...remaining].find(candidate => (
            connected.some(anchor => oceanFluvialConnectionAnchorsTouch(anchor, candidate, cells))
          ));
          if (!next) break;
          remaining.delete(next);
          connected.push(next);
        }
        if (remaining.size) {
          anchors.forEach(connection => {
            addReason(connection.fromCellKey, `ancrages discontinus pour la connexion multicellulaire « ${eventId} »`);
            addReason(connection.toCellKey, `ancrages discontinus pour la connexion multicellulaire « ${eventId} »`);
          });
        }
      });

      occurrences.forEach((keys, courseId) => {
        const course = courses[courseId];
        if (!course) return;
        const label = oceanFluvialCourseLabel(cells[keys[0]], courseId);
        const policy = course.terminalPolicy || {};
        const mouthCount = (mouthsByCourse.get(courseId) || []).length;
        const junctionCount = (junctionsByCourse.get(courseId) || []).length;
        if (policy.type === 'sea') {
          if (junctionCount) addCourseReason(courseId, `« ${label} » combine embouchure et jonction terminale`);
          if (!['single', 'multiple'].includes(policy.mouthMode)) {
            addCourseReason(courseId, `mode d’embouchure absent ou inconnu pour « ${label} »`);
          } else if (policy.mouthMode === 'multiple') {
            if (mouthCount === 0) addCourseReason(courseId, `« ${label} » sans embouchure malgré le mode multiple`);
            else if (mouthCount === 1) addCourseReason(courseId, `Une seule embouchure définie mais embouchure multiple déclarée pour « ${label} »`);
          } else if (mouthCount === 0) {
            addCourseReason(courseId, `« ${label} » sans embouchure`);
          } else if (mouthCount > 1) {
            addCourseReason(courseId, `« ${label} » possède ${mouthCount} embouchures sans mode multiple`);
          }
        } else if (policy.type === 'junction') {
          if (mouthCount) addCourseReason(courseId, `« ${label} » combine embouchure et jonction terminale`);
          if (junctionCount === 0) addCourseReason(courseId, `« ${label} » sans jonction terminale`);
          else if (junctionCount > 1) addCourseReason(courseId, `« ${label} » possède ${junctionCount} jonctions terminales`);
        } else if (policy.type === 'unresolved') {
          if (mouthCount || junctionCount) addCourseReason(courseId, `« ${label} » est déclaré sans terminaison localisée mais possède une sortie`);
          if (!String(policy.reason || '').trim()) addCourseReason(courseId, `justification absente pour la terminaison non localisée de « ${label} »`);
        } else {
          addCourseReason(courseId, `politique terminale absente pour « ${label} »`);
        }
      });

      const junctionTarget = new Map();
      connections.filter(connection => connection.type === 'junction')
        .forEach(connection => junctionTarget.set(connection.fromCourseId, connection.toCourseId));
      junctionTarget.forEach((target, source) => {
        const visited = new Set([source]);
        let cursor = target;
        while (junctionTarget.has(cursor)) {
          if (visited.has(cursor)) {
            addCourseReason(source, `cycle de jonctions terminales impliquant « ${source} »`);
            break;
          }
          visited.add(cursor);
          cursor = junctionTarget.get(cursor);
        }
      });

      const outletCounts = new Map();
      occurrences.forEach((keys, courseId) => {
        outletCounts.set(courseId,
          (mouthsByCourse.get(courseId) || []).length + (junctionsByCourse.get(courseId) || []).length);
      });
      return {
        invalidCellReasons,
        warningCellReasons,
        disconnectedRiverIds,
        outletCounts,
        mouthsByCourse,
        junctionsByCourse,
      };
    }

    function oceanFluvialStatusFilterMatches(key, cell, diagnostics) {
      const selected = oceanGridFilters.fluvialStatus;
      if (!selected?.size) return true;
      const multiple = oceanFluvialCurrents(cell).length > 1;
      const invalid = diagnostics.invalidCellReasons.has(key);
      return selected.has(multiple ? 'multiple' : 'standard')
        && selected.has(invalid ? 'invalid' : 'valid');
    }

    function oceanCurrentFilterMatches(cell) {
      const selected = oceanGridFilters.current;
      if (!selected.size) return true;
      return selected.has(oceanCurrentCategory(cell))
        || (hasOceanFluvialCurrent(cell) && selected.has('fluvial'));
    }

    function seaCellStyle(key) {
      const selected = key === selectedSeaCellKey;
      const inBatch = selectedOceanCellKeys.has(key);
      const cell = getOceanGrid()?.cells?.[key];
      const sessionEdited = oceanSessionEditsVisible && sessionEditedOceanCellKeys.has(key);
      const coastal = hasOceanCoastalCurrent(cell);
      const highlighted = selected || inBatch;
      return {
        pane: 'seaCellPane',
        color: coastal
          ? 'rgba(94, 234, 212, 0.95)'
            : sessionEdited
              ? 'rgba(245, 158, 11, 0.98)'
              : selected
                ? 'rgba(80,200,120,0.95)'
                : inBatch
                  ? 'rgba(125, 180, 255, 0.92)'
                  : 'rgba(70,170,210,0.65)',
        weight: coastal || sessionEdited ? 3 : (selected ? 2.5 : (inBatch ? 2 : 1)),
        fillColor: highlighted ? 'rgba(60,180,100,0.30)' : 'transparent',
        fillOpacity: highlighted ? 1 : 0,
        interactive: false,
      };
    }

    function renderOceanMaskLayer() {
      if (oceanMaskLayer) return;
      const bounds = L.latLngBounds(pxToLatLng(0, IMG_H), pxToLatLng(IMG_W, 0));
      // Copie de travail : une retouche du masque (onglet Ocean Bounds) se voit aussitôt ici.
      oceanMaskLayer = L.imageOverlay(urlMasqueNavigable(zonesWorkingCopy.OCEAN_BOUNDS, IMG_W, IMG_H, styleMasqueNavigable(OCEAN_MASK_OPACITY)), bounds, {
        interactive: false,
      }).addTo(map);
    }

    function clearOceanMaskLayer() {
      if (!oceanMaskLayer) return;
      map.removeLayer(oceanMaskLayer);
      oceanMaskLayer = null;
    }

    function getOceanGrid() {
      if (customOceanGrid?.cells) return ensureOceanFluvialSchemaV2(customOceanGrid);
      if (typeof OCEAN_HEX_GRID !== 'undefined' && OCEAN_HEX_GRID?.cells) return ensureOceanFluvialSchemaV2(OCEAN_HEX_GRID);
      if (window.OCEAN_HEX_GRID?.cells) return ensureOceanFluvialSchemaV2(window.OCEAN_HEX_GRID);
      throw new Error('OCEAN_HEX_GRID indisponible : ../js/ocean-hex-grid.js doit être chargé avant Zone Editor.');
    }

    // Recalcule le plafond du dégradé vitesse (vitesse max réelle des
    // cellules non-calmes) — chaque checkpoint a sa propre distribution, un
    // plafond fixe n'a pas de sens dès qu'on compare plusieurs grilles
    // générées par des méthodes différentes. Le vrai maximum est utilisé
    // plutôt qu'un percentile (p99 auparavant) : tronquer le plafond sous le
    // maximum réel fait que toutes les cellules au-delà affichent la même
    // couleur, quelle que soit leur vitesse réelle — une perte d'information
    // silencieuse, justement ce qu'on veut éviter.
    function recomputeOceanSpeedColorCap(grid) {
      const speeds = Object.values(grid.cells || {})
        .filter(cell => !isOceanCalmCell(cell))
        .map(cell => oceanCellSpeed(cell))
        .filter(speed => speed > 0)
        .sort((a, b) => a - b);
      if (!speeds.length) { oceanSpeedColorCap = 2.9; return; }
      const max = speeds[speeds.length - 1];
      oceanSpeedColorCap = Math.max(0.5, Math.round(max * 100) / 100);
    }

    function oceanHexCenter(q, r, grid) {
      const width = Number(grid.widthPx);
      const radius = Number(grid.radiusPx);
      const spacingY = Number(grid.centerSpacingPx?.y);
      if (!Number.isFinite(width) || !Number.isFinite(radius) || !Number.isFinite(spacingY)) return null;
      const offset = (r & 1) ? width / 2 : 0;
      return {
        x: width / 2 + offset + q * width,
        y: radius + r * spacingY,
      };
    }

    function oceanHexKeyFromPoint(point, grid) {
      const width = Number(grid.widthPx);
      const radius = Number(grid.radiusPx);
      const spacingY = Number(grid.centerSpacingPx?.y);
      if (!Number.isFinite(width) || !Number.isFinite(radius) || !Number.isFinite(spacingY)) return null;
      const approxR = Math.round((point.y - radius) / spacingY);
      let best = null;
      for (let dr = -2; dr <= 2; dr += 1) {
        const r = approxR + dr;
        if (r < 0) continue;
        const offset = (r & 1) ? width / 2 : 0;
        const approxQ = Math.round((point.x - width / 2 - offset) / width);
        for (let dq = -2; dq <= 2; dq += 1) {
          const q = approxQ + dq;
          if (q < 0) continue;
          const candidateKey = `${r}_${q}`;
          if (!grid.cells[candidateKey]) continue;
          const center = oceanHexCenter(q, r, grid);
          if (!center) continue;
          const distancePx = Math.hypot(point.x - center.x, point.y - center.y);
          if (!best || distancePx < best.distancePx) best = { key: candidateKey, distancePx };
        }
      }
      return best?.key || null;
    }

    // Résout directement un point pixel vers une clé de cellule OCEAN (hex ou
    // carrée), sans passer par l'ancienne grille SEA_CELL. Utilisée par le
    // clic carte en Sémaphore et en Infos — Mers.
    function oceanKeyFromPoint(point) {
      const grid = getOceanGrid();
      if (grid.topology !== 'hex') throw new Error('Grille OCEAN invalide : seule la topologie hex est supportée.');
      return oceanHexKeyFromPoint(point, grid);
    }

    function oceanCellCenterFromKey(key, cell = null) {
      const grid = getOceanGrid();
      if (grid.topology !== 'hex') throw new Error('Grille OCEAN invalide : seule la topologie hex est supportée.');
      const x = Number(cell?.x);
      const y = Number(cell?.y);
      if (Number.isFinite(x) && Number.isFinite(y)) return { x, y };
      const [r, q] = key.split('_').map(Number);
      const center = oceanHexCenter(q, r, grid);
      if (!center) throw new Error(`Cellule OCEAN hex invalide : ${key}`);
      return center;
    }

    function oceanCellLatLngsFromKey(key, cell = null, radiusScale = 1) {
      const grid = getOceanGrid();
      if (grid.topology !== 'hex') throw new Error('Grille OCEAN invalide : seule la topologie hex est supportée.');
      const center = oceanCellCenterFromKey(key, cell);
      const radius = (Number(grid.radiusPx) || SEA_CELL_SIZE / 2) * radiusScale;
      return Array.from({ length: 6 }, (_, i) => {
        const angle = (-90 + i * 60) * Math.PI / 180;
        return pxToLatLng(center.x + Math.cos(angle) * radius, center.y + Math.sin(angle) * radius);
      });
    }

    function oceanCellSpeed(cell) {
      const speed = Number(cell?.speedKnot ?? Math.hypot(Number(cell?.xKnot) || 0, Number(cell?.yKnot) || 0));
      return Number.isFinite(speed) ? speed : 0;
    }

    function isOceanManualCell(cell) {
      return cell?.source === 'manual';
    }

    function isOceanCalmCell(cell) {
      return cell?.source === 'calm' || cell?.calme === true;
    }

    function hasOceanCoastalCurrent(cell) {
      return !!cell?.coastal;
    }

    function oceanCellSourceLabel(cell) {
      if (isOceanCalmCell(cell)) return 'calme';
      if (cell?.source === 'voisines') return 'voisines';
      return isOceanManualCell(cell) ? 'manuel' : 'Copernicus';
    }

    function oceanVectorFromSpeedDir(speedKnot, dirToDeg) {
      const speed = Math.max(0, Number(speedKnot) || 0);
      const dir = normalizeAngle(Number(dirToDeg) || 0);
      const rad = dir * Math.PI / 180;
      return {
        xKnot: Math.round(Math.cos(rad) * speed * 1000) / 1000,
        yKnot: Math.round(Math.sin(rad) * speed * 1000) / 1000,
        speedKnot: Math.round(speed * 1000) / 1000,
        dirToDeg: Math.round(dir * 10) / 10,
      };
    }

    // Directions de courant saisies et affichées au compas (0 = Nord, 90 = Est), dans le
    // sens où porte le courant, comme les vents d'ANÉMOLOGIE (qui donnent la provenance).
    // Stockage inchangé : dirToDeg, angle des axes de la carte (0 = Est, 90 = Sud).
    function capDepuisDirToDeg(dirToDeg) {
      return normalizeAngle(Number(dirToDeg) + 90);
    }

    function dirToDegDepuisCap(cap) {
      return normalizeAngle(Number(cap) - 90);
    }

    function formatCapCourant(dirToDeg) {
      if (dirToDeg === null || dirToDeg === undefined || !Number.isFinite(Number(dirToDeg))) return 'n/a';
      return `${capDepuisDirToDeg(dirToDeg).toFixed(1)}°`;
    }

    function oceanCellMainVector(cell) {
      return {
        xKnot: cell?.xKnot,
        yKnot: cell?.yKnot,
        speedKnot: cell?.speedKnot,
        dirToDeg: cell?.dirToDeg,
      };
    }

    function oceanCellTransferData(cell) {
      const out = oceanCellMainVector(cell);
      if (cell?.coastal) out.coastal = oceanCellMainVector(cell.coastal);
      if (hasOceanFluvialCurrent(cell)) {
        out.fluvialCurrents = oceanFluvialCurrents(cell).map(current => ({ ...current }));
      }
      return out;
    }

    function rememberOriginalOceanCell(cell) {
      if (!cell || cell._copernicusOriginal) return;
      Object.defineProperty(cell, '_copernicusOriginal', {
        value: oceanCellMainVector(cell),
        enumerable: false,
        configurable: true,
        writable: true,
      });
    }

    function oceanNeighborKeys(key) {
      const [r, q] = String(key || '').split('_').map(Number);
      if (!Number.isFinite(q) || !Number.isFinite(r)) return [];
      const offsets = (r & 1)
        ? [[0, -1], [1, -1], [-1, 0], [1, 0], [0, 1], [1, 1]]
        : [[-1, -1], [0, -1], [-1, 0], [1, 0], [-1, 1], [0, 1]];
      return offsets.map(([dq, dr]) => `${r + dr}_${q + dq}`);
    }

    function inferOceanCellDomain(key) {
      const grid = getOceanGrid();
      const filteredDomain = oceanGridDomainFilter === OCEAN_DOMAIN_UNASSIGNED ? '' : oceanGridDomainFilter;
      if (!grid?.cells) return filteredDomain || 'manual';
      const counts = new Map();
      oceanNeighborKeys(key).forEach(neighborKey => {
        const domain = grid.cells[neighborKey]?.domain;
        if (!domain) return;
        counts.set(domain, (counts.get(domain) || 0) + 1);
      });
      if (counts.size) return [...counts.entries()].sort((a, b) => b[1] - a[1])[0][0];
      return filteredDomain || 'manual';
    }

    function oceanKeyParts(key) {
      const [r, q] = String(key || '').split('_').map(Number);
      return {
        r: Number.isFinite(r) ? r : Number.MAX_SAFE_INTEGER,
        q: Number.isFinite(q) ? q : Number.MAX_SAFE_INTEGER,
      };
    }

    function compareOceanKeys(a, b) {
      const pa = oceanKeyParts(a);
      const pb = oceanKeyParts(b);
      return (pa.r - pb.r) || (pa.q - pb.q) || String(a).localeCompare(String(b));
    }

    function orderedOceanKeys(keys) {
      return [...keys].sort(compareOceanKeys);
    }

    function oceanKeyToAxial(key) {
      const [r, q] = String(key || '').split('_').map(Number);
      if (!Number.isFinite(r) || !Number.isFinite(q)) return null;
      return {
        q: q - ((r - (r & 1)) / 2),
        r,
      };
    }

    function oceanAxialToKey(axial) {
      const r = Number(axial?.r);
      const aq = Number(axial?.q);
      if (!Number.isFinite(r) || !Number.isFinite(aq)) return null;
      const q = aq + ((r - (r & 1)) / 2);
      if (!Number.isInteger(r) || !Number.isInteger(q) || r < 0 || q < 0) return null;
      return `${r}_${q}`;
    }

    function oceanRelativeOffset(key, anchorKey) {
      const cell = oceanKeyToAxial(key);
      const anchor = oceanKeyToAxial(anchorKey);
      if (!cell || !anchor) return { q: 0, r: 0 };
      return {
        q: cell.q - anchor.q,
        r: cell.r - anchor.r,
      };
    }

    function oceanKeyAtRelativeOffset(anchorKey, offset) {
      const anchor = oceanKeyToAxial(anchorKey);
      if (!anchor) return null;
      return oceanAxialToKey({
        q: anchor.q + Number(offset?.q || 0),
        r: anchor.r + Number(offset?.r || 0),
      });
    }

    // Les 6 décalages axiaux standards autour d'une cellule hexagonale.
    const OCEAN_AXIAL_NEIGHBOR_OFFSETS = [
      { q: 1, r: 0 }, { q: 1, r: -1 }, { q: 0, r: -1 },
      { q: -1, r: 0 }, { q: -1, r: 1 }, { q: 0, r: 1 },
    ];

    function oceanHexNeighborKeys(key) {
      return OCEAN_AXIAL_NEIGHBOR_OFFSETS
        .map(offset => oceanKeyAtRelativeOffset(key, offset))
        .filter(Boolean);
    }

    function oceanCellGeometryForKey(key) {
      const grid = getOceanGrid();
      if (grid.topology !== 'hex') throw new Error('Grille OCEAN invalide : seule la topologie hex est supportée.');
      const [r, q] = String(key || '').split('_').map(Number);
      const center = oceanHexCenter(q, r, grid);
      if (!center) throw new Error(`Cellule OCEAN hex invalide : ${key}`);
      return {
        q,
        r,
        x: Math.round(center.x * 100) / 100,
        y: Math.round(center.y * 100) / 100,
      };
    }

    // Retourne l'angle d'affichage d'un vecteur, ou null si la cellule n'en
    // porte aucun. La magnitude prime sur dirToDeg : à vecteur nul, dirToDeg
    // n'a aucun sens physique — or les données réelles portent souvent
    // dirToDeg: 0 (littéral) sur les cellules calmes, pas seulement null.
    // Se fier uniquement à dirToDeg ferait donc passer la quasi-totalité des
    // cellules calmes pour un vecteur orienté plein Est.
    function oceanCellDisplayAngle(cell, vectorKey = null) {
      const vector = vectorKey ? cell?.[vectorKey] : cell;
      const x = Number(vector?.xKnot);
      const y = Number(vector?.yKnot);
      const hasVector = Number.isFinite(x) && Number.isFinite(y) && (x !== 0 || y !== 0);
      if (!hasVector) return null;
      const dirToDeg = vector?.dirToDeg;
      if (dirToDeg !== null && dirToDeg !== undefined && Number.isFinite(Number(dirToDeg))) {
        return normalizeAngle(Number(dirToDeg) + 90);
      }
      return normalizeAngle(Math.atan2(y, x) * 180 / Math.PI + 90);
    }

    function oceanFluvialArrowPoint(center, index, count) {
      const grid = getOceanGrid();
      const radius = Number(grid.radiusPx) || SEA_CELL_SIZE / 2;
      const spacing = Math.max(6, Math.min(10, radius * 0.28));
      return {
        x: center.x,
        y: center.y + radius * 0.42 + (index - (count - 1) / 2) * spacing,
      };
    }

    function oceanArrowPoint(center, key, side) {
      if (side === 'center') return { x: center.x, y: center.y };
      const sign = side === 'coastal' ? 1 : -1;
      const grid = getOceanGrid();
      const offset = Math.max(8, Math.min(18, (Number(grid.radiusPx) || SEA_CELL_SIZE / 2) * 0.22));
      const nearestCoast = window.NavigationJaillot?.coteLaPlusProchePoint?.({ x: center.x, y: center.y });
      const coastPoint = nearestCoast?.point;
      let angle;
      if (coastPoint && Number.isFinite(Number(coastPoint.x)) && Number.isFinite(Number(coastPoint.y))) {
        angle = Math.atan2(Number(coastPoint.y) - center.y, Number(coastPoint.x) - center.x);
      } else {
        const [q] = String(key || '').split('_').map(Number);
        angle = (Number.isFinite(q) && q % 2 ? 30 : -30) * Math.PI / 180;
      }
      return {
        x: center.x + Math.cos(angle) * offset * sign,
        y: center.y + Math.sin(angle) * offset * sign,
      };
    }

    function interpolateRgb(a, b, t) {
      return [
        Math.round(a[0] + (b[0] - a[0]) * t),
        Math.round(a[1] + (b[1] - a[1]) * t),
        Math.round(a[2] + (b[2] - a[2]) * t),
      ];
    }

    // Le premier palier est ancré sur OCEAN_CALM_COLOR (source unique) pour
    // qu'une cellule à vitesse nulle rende exactement la même couleur, quelle
    // que soit son origine (calme générée, Copernicus à 0.00 nd, manuelle...).
    //
    // 15 nuances (5 familles de 3 : bleu/vert/jaune/orange/rouge), réparties
    // sur des tranches de VITESSE RÉELLE croissantes (nd), pas des percentiles
    // de population — vérifié sur la grille réelle (10 634 cellules) qu'un
    // calage par percentile de population tasserait les 14 paliers entre
    // t=0.02 et t=0.29 (62 % des cellules sont sous 0.4 nd, 89 % sous 1 nd),
    // laissant tout l'écart 1.2 → 4.26 nd dans une seule teinte de rouge —
    // l'inverse de l'objectif. Les tranches s'élargissent donc vers le haut,
    // pour que les vitesses élevées (rares mais réparties sur un grand
    // intervalle) restent visuellement distinguables entre elles.
    function oceanSpeedColor(speed, cap = oceanSpeedColorCap) {
      const stops = [
        { at: 0.0000, rgb: OCEAN_CALM_COLOR },  // 0.00 nd — ancrage calme
        { at: 0.0352, rgb: [20, 60, 130] },     // 0.15 nd
        { at: 0.0704, rgb: [20, 110, 175] },    // 0.30 nd
        { at: 0.1056, rgb: [15, 140, 130] },    // 0.45 nd
        { at: 0.1408, rgb: [40, 165, 90] },     // 0.60 nd
        { at: 0.1878, rgb: [120, 190, 60] },    // 0.80 nd
        { at: 0.2347, rgb: [190, 205, 40] },    // 1.00 nd
        { at: 0.2934, rgb: [230, 210, 30] },    // 1.25 nd
        { at: 0.3521, rgb: [240, 175, 20] },    // 1.50 nd
        { at: 0.4108, rgb: [240, 145, 15] },    // 1.75 nd
        { at: 0.4930, rgb: [230, 110, 10] },    // 2.10 nd
        { at: 0.5869, rgb: [220, 80, 15] },     // 2.50 nd
        { at: 0.6808, rgb: [215, 60, 20] },     // 2.90 nd
        { at: 0.8333, rgb: [225, 35, 20] },     // 3.55 nd
        { at: 1.0000, rgb: [235, 15, 15] },     // 4.26 nd (plafond réel)
      ];
      const t = Math.max(0, Math.min(1, speed / cap));
      for (let i = 1; i < stops.length; i++) {
        if (t <= stops[i].at) {
          const prev = stops[i - 1];
          const localT = (t - prev.at) / (stops[i].at - prev.at);
          return interpolateRgb(prev.rgb, stops[i].rgb, localT);
        }
      }
      return stops[stops.length - 1].rgb;
    }

    // Couleur de l'égaliseur : isole visuellement une bande de vitesse.
    // d=0 (au centre de la cible) -> rose vif ; d=1 (au bord de la bande et
    // au-delà) -> bleu nuit (OCEAN_CALM_COLOR), par interpolation continue
    // via un palier intermédiaire mauve/violet à mi-bande. Le nombre de
    // teintes perceptibles suit naturellement la largeur de bande choisie,
    // sans logique conditionnelle supplémentaire.
    const OCEAN_EQ_PINK = [255, 20, 147];
    const OCEAN_EQ_PURPLE = [140, 40, 200];
    function oceanEqColor(speed) {
      if (!(oceanEqBandwidth > 0)) return OCEAN_CALM_COLOR;
      const d = Math.max(0, Math.min(1, Math.abs(speed - oceanEqTargetSpeed) / oceanEqBandwidth));
      return d <= 0.5
        ? interpolateRgb(OCEAN_EQ_PINK, OCEAN_EQ_PURPLE, d / 0.5)
        : interpolateRgb(OCEAN_EQ_PURPLE, OCEAN_CALM_COLOR, (d - 0.5) / 0.5);
    }

    // Rendu unifié : la couleur ne dépend que de la vitesse (oceanSpeedColor),
    // jamais de l'origine de la cellule. Une cellule calme générée et une
    // cellule Copernicus à 0.00 nd doivent rendre exactement la même teinte —
    // sinon on lit visuellement deux vitesses différentes là où il n'y en a
    // qu'une. La section de filtres « Courants » permet d'isoler séparément
    // les données renseignées, doubles et absentes.
    function oceanCellStyle(cell) {
      const showNature = oceanGridFilters.nature.size > 0;
      const showCurrent = oceanGridFilters.current.size > 0;
      const speed = oceanCellSpeed(cell);
      const [r, g, b] = oceanEqActive ? oceanEqColor(speed) : oceanSpeedColor(speed);
      const intensity = Math.max(0.3, Math.min(1, speed / oceanSpeedColorCap));
      // Bordure distincte pour les cellules taguées fluviale/côtière (REPRISE_74) :
      // la teinte de remplissage reste celle de la vitesse de courant, seule la
      // bordure signale la classification de navigation, pour ne pas se
      // substituer visuellement au dégradé de vitesse déjà en place.
      const natureCategory = oceanDisplayedNatureCategory(cell);
      const zoom = Number(map?.getZoom()) || 0;
      const natureWeight = Math.max(1.1, Math.min(5.2, 1.1 + (zoom + 2) * 0.68));
      const natureBordure = natureCategory === 'multiple' ? '#c79cf2'
        : natureCategory === 'fluviale' ? '#8fd0a6'
        : natureCategory === 'cotiere' ? '#7db8e8'
        : natureCategory === 'hauturiere' ? '#24558f'
        : 'rgba(118, 126, 140, 0.58)';
      return {
        pane: 'oceanGridPane',
        className: 'ocean-grid-cell',
        color: showNature ? natureBordure : 'transparent',
        weight: showNature
          ? (natureCategory === 'non-renseigne' ? natureWeight * 0.45
            : (natureCategory === 'multiple' ? natureWeight * 1.2 : natureWeight))
          : 0,
        fillColor: `rgba(${r}, ${g}, ${b}, ${0.42 + intensity * 0.38})`,
        fill: showCurrent,
        fillOpacity: showCurrent ? 1 : 0,
        interactive: false,
        ...(ctx.isVent ? ventStyleCellule(cell) : {}),
      };
    }

    function filteredOceanEntries() {
      const grid = getOceanGrid();
      if (!grid) return [];
      const diagnostics = ctx.isVent ? null : buildOceanFluvialDiagnostics();
      return Object.entries(grid.cells)
        .filter(([, cell]) => !oceanGridDomainFilter
          || (oceanGridDomainFilter === OCEAN_DOMAIN_UNASSIGNED ? !cell.domain : cell.domain === oceanGridDomainFilter))
        .filter(([, cell]) => oceanNatureFilterMatches(cell))
        .filter(([, cell]) => (ctx.isVent ? ventFiltreAccepte(cell) : oceanCurrentFilterMatches(cell)))
        .filter(([key, cell]) => ctx.isVent || oceanFluvialStatusFilterMatches(key, cell, diagnostics));
    }

    function oceanFluvialWatercourseCatalog() {
      const groups = new Map();
      Object.entries(oceanFluvialCourses()).forEach(([courseId, course]) => {
        const watercourseId = String(course.watercourseId || courseId);
        if (!groups.has(watercourseId)) {
          groups.set(watercourseId, {
            watercourseId,
            riverId: String(course.riverId || courseId),
            courseIds: [],
          });
        }
        groups.get(watercourseId).courseIds.push(courseId);
      });
      return [...groups.values()].sort((first, second) => (
        first.riverId.localeCompare(second.riverId, 'fr')
        || first.watercourseId.localeCompare(second.watercourseId, 'fr')
      ));
    }

    function populateOceanFluvialInspectorSelect() {
      const select = document.getElementById('ocean-fluvial-inspector-watercourse');
      if (!select) return;
      const catalog = oceanFluvialWatercourseCatalog();
      if (oceanInspectorWatercourseId
        && !catalog.some(entry => entry.watercourseId === oceanInspectorWatercourseId)) {
        oceanInspectorWatercourseId = '';
      }
      select.innerHTML = '<option value="">Tous les cours / aucun cours ciblé</option>'
        + catalog.map(entry => {
          const suffix = entry.courseIds.length > 1 ? ` — ${entry.courseIds.length} tracés` : '';
          return `<option value="${escapeAttr(entry.watercourseId)}">${escapeHtmlText(`${entry.riverId}${suffix} [${entry.watercourseId}]`)}</option>`;
        }).join('');
      select.value = oceanInspectorWatercourseId;
    }

    function oceanFluvialInspectorData() {
      const grid = getOceanGrid();
      const catalogEntry = oceanFluvialWatercourseCatalog()
        .find(entry => entry.watercourseId === oceanInspectorWatercourseId) || null;
      const riverCourseIds = new Set(catalogEntry?.courseIds || []);
      const cells = new Map();
      const keysByType = {
        river: new Set(),
        junction: new Set(),
        fork: new Set(),
      };
      const connectionCounts = { junction: 0, fork: 0 };
      const flag = (cellKey, type) => {
        if (!grid.cells[cellKey]) return;
        if (!cells.has(cellKey)) cells.set(cellKey, new Set());
        cells.get(cellKey).add(type);
        keysByType[type].add(cellKey);
      };
      if (riverCourseIds.size) {
        Object.entries(grid.cells).forEach(([cellKey, cell]) => {
          if (oceanFluvialCurrents(cell)
            .some(current => riverCourseIds.has(oceanFluvialCourseId(current)))) {
            flag(cellKey, 'river');
          }
        });
      }
      oceanFluvialConnections(grid).forEach(connection => {
        if (!oceanInspectorConnectionTypes.has(connection.type)) return;
        if (oceanInspectorOverlapOnly && connection.fromCellKey !== connection.toCellKey) return;
        if (riverCourseIds.size
          && !riverCourseIds.has(connection.fromCourseId)
          && !riverCourseIds.has(connection.toCourseId)) return;
        connectionCounts[connection.type]++;
        flag(connection.fromCellKey, connection.type);
        flag(connection.toCellKey, connection.type);
      });
      return {
        catalogEntry,
        cells,
        keysByType,
        connectionCounts,
        highlightedKeys: [...cells.keys()],
      };
    }

    function oceanInspectorWeight(type) {
      const zoom = Number(map?.getZoom()) || 0;
      const base = type === 'river' ? 2.8 : 2.2;
      return Math.max(base, Math.min(type === 'river' ? 6.5 : 5.2, base + (zoom + 2) * 0.58));
    }

    function updateOceanFluvialInspectorSummary(data = oceanFluvialInspectorData()) {
      const summary = document.getElementById('ocean-fluvial-inspector-summary');
      if (!summary) return;
      const parts = [];
      const countLabel = (count, singular, plural) => `${count} ${count === 1 ? singular : plural}`;
      if (data.catalogEntry) {
        parts.push(`${data.catalogEntry.riverId} : ${countLabel(data.keysByType.river.size, 'cellule', 'cellules')}`);
      }
      if (oceanInspectorConnectionTypes.has('junction')) {
        parts.push(`${countLabel(data.connectionCounts.junction, 'confluence', 'confluences')}, ${countLabel(data.keysByType.junction.size, 'cellule', 'cellules')}`);
      }
      if (oceanInspectorConnectionTypes.has('fork')) {
        parts.push(`${countLabel(data.connectionCounts.fork, 'bifurcation', 'bifurcations')}, ${countLabel(data.keysByType.fork.size, 'cellule', 'cellules')}`);
      }
      const scope = oceanInspectorConnectionTypes.size
        ? (oceanInspectorOverlapOnly ? 'chevauchements uniquement' : 'même cellule et cellules voisines')
        : '';
      summary.innerHTML = parts.length
        ? `<span>Inspecteur :</span> ${escapeHtmlText(parts.join(' — '))}${scope ? ` — ${escapeHtmlText(scope)}` : ''}`
        : '<span>Inspecteur :</span> aucun critère actif';
    }

    function renderOceanFluvialInspectorLayer() {
      if (oceanInspectorLayer) {
        map.removeLayer(oceanInspectorLayer);
        oceanInspectorLayer = null;
      }
      const data = oceanFluvialInspectorData();
      updateOceanFluvialInspectorSummary(data);
      if (!data.cells.size || !map || !ctx.isOcean || ctx.isVent || !oceanGridVisible) return;
      const grid = getOceanGrid();
      oceanInspectorLayer = L.layerGroup([], { pane: 'oceanInspectorPane' }).addTo(map);
      data.cells.forEach((types, cellKey) => {
        const cell = grid.cells[cellKey];
        const addShape = (type, scale, color, fillColor) => {
          const shape = L.polygon(oceanCellLatLngsFromKey(cellKey, cell, scale), {
            pane: 'oceanInspectorPane',
            className: `ocean-grid-inspector ocean-grid-inspector--${type}`,
            color,
            weight: oceanInspectorWeight(type),
            opacity: 0.98,
            fill: type === 'river',
            fillColor,
            fillOpacity: type === 'river' ? 0.22 : 0,
            dashArray: type === 'river' ? null : '5 3',
            interactive: false,
          });
          shape._oceanInspectorType = type;
          shape.addTo(oceanInspectorLayer);
        };
        if (types.has('river')) addShape('river', 0.96, '#22d3ee', '#0891b2');
        if (types.has('junction')) addShape('junction', types.has('river') ? 0.72 : 0.82, '#e879f9', '#e879f9');
        if (types.has('fork')) addShape('fork', types.has('junction') ? 0.48 : 0.64, '#fb923c', '#fb923c');
      });
    }

    function fitOceanFluvialInspectorHighlights() {
      const data = oceanFluvialInspectorData();
      if (!data.highlightedKeys.length) return;
      const grid = getOceanGrid();
      const points = data.highlightedKeys.flatMap(cellKey => (
        oceanCellLatLngsFromKey(cellKey, grid.cells[cellKey])
      ));
      if (points.length) map.fitBounds(L.latLngBounds(points), { padding: [35, 35], maxZoom: 2 });
    }

    function clearOceanFluvialInspector() {
      oceanInspectorWatercourseId = '';
      oceanInspectorConnectionTypes.clear();
      oceanInspectorOverlapOnly = true;
      const watercourse = document.getElementById('ocean-fluvial-inspector-watercourse');
      const junction = document.getElementById('ocean-fluvial-inspector-junction');
      const fork = document.getElementById('ocean-fluvial-inspector-fork');
      const overlap = document.getElementById('ocean-fluvial-inspector-overlap');
      if (watercourse) watercourse.value = '';
      if (junction) junction.checked = false;
      if (fork) fork.checked = false;
      if (overlap) overlap.checked = true;
      refresh(R.OCEAN_INSPECTOR | R.SEA_PANEL);
    }

    function clearOceanGridLayer() {
      if (oceanGridLayer) { map.removeLayer(oceanGridLayer); oceanGridLayer = null; }
      if (oceanArrowLayer) { map.removeLayer(oceanArrowLayer); oceanArrowLayer = null; }
      if (oceanInspectorLayer) { map.removeLayer(oceanInspectorLayer); oceanInspectorLayer = null; }
    }

    function oceanArrowSvgPath(point, angleDeg, size, className = '') {
      const safeX = Math.round(Number(point.x) * 100) / 100;
      const safeY = Math.round(Number(point.y) * 100) / 100;
      const safeAngle = Math.round(Number(angleDeg) * 10) / 10;
      const safeSize = Math.round(Number(size) * 100) / 100;
      return [
        `<g class="ocean-arrow ${className}" transform="translate(${safeX} ${safeY}) rotate(${safeAngle}) scale(${safeSize})">`,
        '<path d="M 0 0.52 L 0 -0.42 M -0.22 -0.18 L 0 -0.42 L 0.22 -0.18"/>',
        '</g>',
      ].join('');
    }

    function renderOceanArrowLayer(entries) {
      if (!oceanGridArrowsVisible || (!ctx.isVent && !oceanGridFilters.current.size)) return;
      const grid = getOceanGrid();
      const radius = Number(grid.radiusPx) || SEA_CELL_SIZE / 2;
      const size = Math.max(16, Math.min(30, radius * 0.42));
      const coastalSize = size * 0.86;
      const fluvialSize = size * 0.72;
      const arrows = ctx.isVent ? ventFleches(entries) : [];
      if (!ctx.isVent) entries.forEach(([key, cell]) => {
        const center = oceanCellCenterFromKey(key, cell);
        const hasCoastal = hasOceanCoastalCurrent(cell);
        const mainAngle = oceanCellDisplayAngle(cell);
        if (mainAngle !== null) {
          const mainPoint = oceanArrowPoint(center, key, hasCoastal ? 'copernicus' : 'center');
          arrows.push(oceanArrowSvgPath(mainPoint, mainAngle, size));
        }
        if (hasCoastal) {
          const coastalAngle = oceanCellDisplayAngle(cell, 'coastal');
          if (coastalAngle !== null) {
            const coastalPoint = oceanArrowPoint(center, key, 'coastal');
            arrows.push(oceanArrowSvgPath(coastalPoint, coastalAngle, coastalSize, 'coastal'));
          }
        }
        const fluvialCurrents = oceanFluvialCurrents(cell);
        fluvialCurrents.forEach((current, index) => {
          const fluvialAngle = oceanCellDisplayAngle(current);
          const fluvialPoint = oceanFluvialArrowPoint(center, index, fluvialCurrents.length);
          if (fluvialAngle === null) {
            // Marée sans courant propre : double flèche, le long du cours.
            if (current.maree > 0) [0, 180].forEach(sens => {
              arrows.push(oceanArrowSvgPath(fluvialPoint, normalizeAngle((Number(current.dirToDeg) || 0) + 90 + sens), fluvialSize, 'fluvial'));
            });
            return;
          }
          arrows.push(oceanArrowSvgPath(fluvialPoint, fluvialAngle, fluvialSize, 'fluvial'));
        });
      });
      if (!arrows.length) return;
      const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      svg.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
      svg.setAttribute('viewBox', `0 0 ${IMG_W} ${IMG_H}`);
      svg.setAttribute('class', 'ocean-arrow-svg');
      svg.innerHTML = arrows.join('');
      const bounds = L.latLngBounds(pxToLatLng(0, IMG_H), pxToLatLng(IMG_W, 0));
      oceanArrowLayer = L.svgOverlay(svg, bounds, {
        pane: 'oceanArrowPane',
        interactive: false,
      }).addTo(map);
    }

    function renderOceanGridLayer() {
      clearOceanGridLayer();
      if (!map || !(ctx.isSemaphore || ctx.isOcean) || !oceanGridVisible) {
        updateOceanFluvialInspectorSummary();
        return;
      }
      const entries = filteredOceanEntries();
      const fluvialDiagnostics = buildOceanFluvialDiagnostics();
      const fluvialAccess = !ctx.isVent && oceanFluvialAccessVisible ? FleuvesAcces.calculer(getOceanGrid()) : null;
      if (entries.length) {
        oceanGridLayer = L.layerGroup([], { pane: 'oceanGridPane' }).addTo(map);
        entries.forEach(([key, cell]) => {
          const latLngs = oceanCellLatLngsFromKey(key, cell);
          const mainShape = L.polygon(latLngs, oceanCellStyle(cell));
          mainShape._oceanCell = cell;
          mainShape.addTo(oceanGridLayer);
          if (!ctx.isVent && oceanGridFilters.current.size && hasOceanCoastalCurrent(cell)) {
            const zoom = Number(map?.getZoom()) || 0;
            const doubleWeight = Math.max(0.35, Math.min(1.8, 0.4 + (zoom + 2) * 0.22));
            const doubleShape = L.polygon(oceanCellLatLngsFromKey(key, cell, 0.7), {
              pane: 'oceanGridPane',
              className: 'ocean-grid-cell ocean-grid-cell--double-current',
              color: '#55dff2',
              weight: doubleWeight,
              fill: false,
              interactive: false,
            });
            doubleShape._oceanDoubleCurrent = true;
            doubleShape.addTo(oceanGridLayer);
          }
          if (!ctx.isVent && !fluvialAccess && oceanGridFilters.current.size && hasOceanFluvialCurrent(cell)) {
            const zoom = Number(map?.getZoom()) || 0;
            const fluvialWeight = Math.max(0.45, Math.min(2.1, 0.5 + (zoom + 2) * 0.24));
            const fluvialShape = L.polygon(oceanCellLatLngsFromKey(key, cell, 0.55), {
              pane: 'oceanGridPane',
              className: 'ocean-grid-cell ocean-grid-cell--fluvial-current',
              color: fluvialDiagnostics.invalidCellReasons.has(key) ? '#fb7185' : '#34d399',
              weight: fluvialWeight,
              fill: false,
              interactive: false,
            });
            fluvialShape._oceanFluvialCurrent = true;
            fluvialShape.addTo(oceanGridLayer);
          }
          if (fluvialAccess && hasOceanFluvialCurrent(cell)) {
            // Plusieurs cours dans la cellule : la couleur suit le plus ouvert, le panneau détaille.
            const limits = oceanFluvialCurrents(cell)
              .map(current => fluvialAccess.get(oceanFluvialCourseId(current))?.cellules.get(key))
              .filter(Boolean);
            const regle = limits.some(limit => limit.regle);
            if (limits.length) L.polygon(latLngs, {
              pane: 'oceanGridPane',
              className: 'ocean-grid-cell ocean-grid-cell--fluvial-access',
              stroke: false,
              fillColor: oceanFluvialAccessColor(Math.max(...limits.map(limit => limit.max))),
              fillOpacity: 0.95,
              interactive: false,
            }).addTo(oceanGridLayer);
            if (regle) L.polygon(oceanCellLatLngsFromKey(key, cell, 0.7), {
              pane: 'oceanGridPane',
              className: 'ocean-grid-cell ocean-grid-cell--fluvial-access',
              color: '#ffffff',
              weight: 2,
              fill: false,
              interactive: false,
            }).addTo(oceanGridLayer);
          }
        });
        // Affichage des accès : pas de flèches sur les fleuves, elles masqueraient la couleur.
        renderOceanArrowLayer(fluvialAccess
          ? entries.filter(([, cell]) => !hasOceanFluvialCurrent(cell))
          : entries);
      }
      renderOceanFluvialInspectorLayer();
    }

    function updateOceanGridZoomStyles() {
      if (!oceanGridLayer && !oceanInspectorLayer) return;
      const zoom = Number(map?.getZoom()) || 0;
      const doubleWeight = Math.max(0.35, Math.min(1.8, 0.4 + (zoom + 2) * 0.22));
      const fluvialWeight = Math.max(0.45, Math.min(2.1, 0.5 + (zoom + 2) * 0.24));
      if (oceanGridLayer) {
        oceanGridLayer.eachLayer(layer => {
          if (layer._oceanDoubleCurrent) layer.setStyle({ weight: doubleWeight });
          else if (layer._oceanFluvialCurrent) layer.setStyle({ weight: fluvialWeight });
          else if (layer._oceanCell) layer.setStyle(oceanCellStyle(layer._oceanCell));
        });
      }
      if (oceanInspectorLayer) {
        oceanInspectorLayer.eachLayer(layer => {
          if (layer._oceanInspectorType) {
            layer.setStyle({ weight: oceanInspectorWeight(layer._oceanInspectorType) });
          }
        });
      }
    }

    function populateOceanDomainSelect() {
      const select = document.getElementById('ocean-grid-domain');
      if (!select) return;
      const domains = [...new Set([
        ...Object.values(getOceanGrid()?.cells || {}).map(cell => cell.domain).filter(Boolean),
        'fluvial',
      ])].sort();
      select.innerHTML = '<option value="">Tous</option>'
        + `<option value="${OCEAN_DOMAIN_UNASSIGNED}">Non renseigné</option>`
        + domains
        .map(domain => `<option value="${escapeAttr(domain)}">${escapeHtmlText(OCEAN_DOMAIN_LABELS[domain] || domain)}</option>`)
        .join('');
      select.value = oceanGridDomainFilter;
      populateOceanFluvialInspectorSelect();
    }

    function updateOceanSummary() {
      const el = document.getElementById('ocean-grid-summary');
      if (!el) return;
      const grid = getOceanGrid();
      if (!grid) {
        el.innerHTML = '<span>OCEAN :</span> grille indisponible';
        return;
      }
      const entries = filteredOceanEntries();
      if (ctx.isVent) {
        el.innerHTML = '<span>Vents :</span> ' + escapeHtmlText(ventResume(entries));
        return;
      }
      const speeds = entries.map(([, cell]) => oceanCellSpeed(cell));
      const max = speeds.length ? Math.max(...speeds) : 0;
      const manualCount = entries.filter(([, cell]) => isOceanManualCell(cell)).length;
      const sessionEditedCount = entries.filter(([key]) => sessionEditedOceanCellKeys.has(key)).length;
      const coastalCount = entries.filter(([, cell]) => hasOceanCoastalCurrent(cell)).length;
      const fluvialCount = entries.filter(([, cell]) => hasOceanFluvialCurrent(cell)).length;
      const fluvialDiagnostics = buildOceanFluvialDiagnostics();
      const multipleFluvialCount = entries.filter(([, cell]) => oceanFluvialCurrents(cell).length > 1).length;
      const invalidFluvialCount = entries.filter(([key]) => fluvialDiagnostics.invalidCellReasons.has(key)).length;
      const missingCurrentCount = entries.filter(([, cell]) => oceanCurrentCategory(cell) === 'non-renseigne').length;
      const domainLabel = oceanGridDomainFilter
        ? (oceanGridDomainFilter === OCEAN_DOMAIN_UNASSIGNED
          ? 'Non renseigné'
          : (OCEAN_DOMAIN_LABELS[oceanGridDomainFilter] || oceanGridDomainFilter))
        : 'tous domaines';
      if (grid.topology !== 'hex') throw new Error('Grille OCEAN invalide : seule la topologie hex est supportée.');
      el.innerHTML = `<span>OCEAN :</span> ${entries.length} cellules hex - ${escapeHtmlText(domainLabel)} - max ${max.toFixed(2)} nd - manuel ${manualCount} - session ${sessionEditedCount} - doubles ${coastalCount} - fluviaux ${fluvialCount} - fluviaux multiples ${multipleFluvialCount} - topologie invalide ${invalidFluvialCount} - courant principal absent ${missingCurrentCount}`;
    }

    function formatOceanCellForPanel(seaKey) {
      if (ctx.isVent) return formatVentCellForPanel(seaKey);
      const grid = getOceanGrid();
      const oceanKey = seaKey;
      const cell = oceanKey ? grid?.cells?.[oceanKey] : null;
      if (!cell) return formatMissingOceanCellForPanel(oceanKey);
      const speed = oceanCellSpeed(cell);
      const domain = OCEAN_DOMAIN_LABELS[cell.domain] || cell.domain || 'domaine n/a';
      const nature = oceanNavigationValue(cell)
        ? oceanNavigationTypes(cell).map(type => OCEAN_NAVIGATION_LABELS[type] || type).join(' + ')
        : OCEAN_NAVIGATION_LABELS['non-renseigne'];
      const max = Number.isFinite(Number(cell.maxSpeedKnot)) ? Number(cell.maxSpeedKnot).toFixed(2) : 'n/a';
      const sources = Number.isFinite(Number(cell.sources)) ? Number(cell.sources) : 'n/a';
      const sourceCells = Number.isFinite(Number(cell.sourceCells)) ? ` - cases source ${Number(cell.sourceCells)}` : '';
      const coastal = cell.coastal || null;
      const coastalSpeed = oceanCellSpeed(coastal);
      const fluvialCurrents = oceanFluvialCurrents(cell);
      const fluvialDiagnostics = buildOceanFluvialDiagnostics();
      const fluvialIssues = fluvialDiagnostics.invalidCellReasons.get(oceanKey) || [];
      const fluvialWarnings = fluvialDiagnostics.warningCellReasons.get(oceanKey) || [];
      const fluvialDetails = fluvialCurrents.length
        ? fluvialCurrents.map(current => {
          const currentSpeed = oceanCellSpeed(current);
          const courseId = oceanFluvialCourseId(current);
          const courseLabel = courseId
            ? oceanFluvialCourseLabel(cell, courseId, grid)
            : 'tracé sans identifiant';
          const technicalId = courseId
            ? ` <small class="ocean-fluvial-course-id">tracé <code>${escapeHtmlText(courseId)}</code></small>`
            : '';
          return `<div class="sea-prop"><span>Courant fluvial — ${escapeHtmlText(courseLabel)} :</span> ${currentSpeed.toFixed(2)} nd (${(currentSpeed * SEA_KNOTS_TO_KMH_EDITOR).toFixed(1)} km/h), direction ${formatCapCourant(current.dirToDeg)}${technicalId}</div>`
            + (current.maree > 0 ? `<div class="sea-prop"><span>Marée :</span> ${Number(current.maree).toFixed(1)} nd, dans les deux sens</div>` : '')
            + formatOceanFluvialAccess(oceanKey, courseId, grid);
        }).join('')
        : '<div class="sea-prop"><span>Courant fluvial :</span> aucun</div>';
      const fluvialTopologyDetails = [
        ...oceanFluvialMouths(grid)
          .filter(mouth => mouth.cellKey === oceanKey)
          .map(mouth => `<div class="sea-prop"><span>Embouchure :</span> ${escapeHtmlText(oceanFluvialCourseLabel(cell, mouth.courseId))} → mer</div>`),
        ...oceanFluvialConnections(grid)
          .filter(connection => connection.fromCellKey === oceanKey || connection.toCellKey === oceanKey)
          .map(connection => {
            const fromCell = grid.cells[connection.fromCellKey];
            const toCell = grid.cells[connection.toCellKey];
            const from = oceanFluvialCourseLabel(fromCell, connection.fromCourseId);
            const to = oceanFluvialCourseLabel(toCell, connection.toCourseId);
            const neighbour = connection.fromCellKey === connection.toCellKey
              ? ''
              : ` (${connection.fromCellKey} → ${connection.toCellKey})`;
            return `<div class="sea-prop"><span>${connection.type === 'junction' ? 'Jonction' : 'Fourche'} :</span> ${escapeHtmlText(from)} → ${escapeHtmlText(to)}${escapeHtmlText(neighbour)}</div>`;
          }),
        ...fluvialCurrents
          .filter(current => oceanFluvialCourses(grid)[oceanFluvialCourseId(current)]?.terminalPolicy?.type === 'unresolved')
          .map(current => `<div class="sea-prop"><span>Terminaison :</span> ${escapeHtmlText(oceanFluvialCourseName(current))} — non localisée (exception déclarée)</div>`),
      ].join('');
      const badges = [
        `<span class="ocean-cell-badge${isOceanManualCell(cell) ? ' manual' : ''}">${oceanCellSourceLabel(cell)}</span>`,
        hasOceanCoastalCurrent(cell) ? '<span class="ocean-cell-badge coastal">courant côtier</span>' : '',
        hasOceanCoastalCurrent(cell) ? '<span class="ocean-cell-badge coastal">courant double</span>' : '',
        hasOceanFluvialCurrent(cell) ? `<span class="ocean-cell-badge fluvial">${fluvialCurrents.length} ${fluvialCurrents.length > 1 ? 'courants fluviaux' : 'courant fluvial'}</span>` : '',
        fluvialIssues.length ? `<span class="ocean-cell-badge fluvial-invalid">topologie invalide</span>` : '',
        fluvialWarnings.length ? '<span class="ocean-cell-badge">avertissement</span>' : '',
      ].filter(Boolean).join('');
      const actionHtml = oceanCellEditing
        ? formatOceanCellEditForm(cell)
        : oceanCellActionsHtml({ editLabel: 'Éditer' });
      return [
        '<div class="ocean-cell-detail">',
        `<div class="ocean-cell-title">${escapeHtmlText(oceanKey)}${badges}</div>`,
        `<div class="sea-prop"><span>Domaine :</span> ${escapeHtmlText(domain)}</div>`,
        `<div class="sea-prop"><span>Nature :</span> ${escapeHtmlText(nature)}</div>`,
        `<div class="sea-prop"><span>Courant principal :</span> ${speed.toFixed(2)} nd (${(speed * SEA_KNOTS_TO_KMH_EDITOR).toFixed(1)} km/h), direction ${formatCapCourant(cell.dirToDeg)}</div>`,
        coastal
          ? `<div class="sea-prop"><span>Courant côtier :</span> ${coastalSpeed.toFixed(2)} nd (${(coastalSpeed * SEA_KNOTS_TO_KMH_EDITOR).toFixed(1)} km/h), direction ${formatCapCourant(coastal.dirToDeg)}</div>`
          : '<div class="sea-prop"><span>Courant côtier :</span> aucun</div>',
        cell.maree > 0 ? `<div class="sea-prop"><span>Marée en mer :</span> ${Number(cell.maree).toFixed(1)} nd, dans les deux sens</div>` : '',
        fluvialDetails,
        fluvialTopologyDetails,
        fluvialIssues.length
          ? `<div class="sea-prop ocean-fluvial-issues"><span>Topologie :</span> ${fluvialIssues.map(escapeHtmlText).join(' ; ')}</div>`
          : (hasOceanFluvialCurrent(cell) ? '<div class="sea-prop"><span>Topologie :</span> valide</div>' : ''),
        fluvialWarnings.length
          ? `<div class="sea-prop"><span>Avertissements :</span> ${fluvialWarnings.map(escapeHtmlText).join(' ; ')}</div>`
          : '',
        `<div class="sea-prop"><span>Données source :</span> max observé ${escapeHtmlText(max)} nd - ${escapeHtmlText(sources)} mesure(s)${escapeHtmlText(sourceCells)}</div>`,
        actionHtml,
        '</div>',
      ].join('');
    }

    function oceanCellActionsHtml({ editLabel = 'Éditer' } = {}) {
      return [
        '<div class="ocean-cell-actions">',
        `<button type="button" class="tool-btn" data-ocean-action="edit">${escapeHtmlText(editLabel)}</button>`,
        '</div>',
      ].join('');
    }

    function formatMissingOceanCellForPanel(oceanKey) {
      if (!oceanKey) return '<span>Cellule OCEAN :</span> aucune';
      return [
        '<div class="ocean-cell-detail">',
        `<div class="ocean-cell-title">${escapeHtmlText(oceanKey)}<span class="ocean-cell-badge">trou</span></div>`,
        '<div class="sea-prop"><span>Cellule :</span> absente de la grille OCEAN</div>',
        `<div class="sea-prop"><span>Domaine proposé :</span> ${escapeHtmlText(inferOceanCellDomain(oceanKey))}</div>`,
        '</div>',
      ].join('');
    }

    function selectedOceanEntries() {
      const grid = getOceanGrid();
      if (!grid) return [];
      return orderedOceanKeys(selectedOceanCellKeys)
        .map(key => [key, grid.cells[key]])
        .filter(([, cell]) => !!cell);
    }

    function isOceanBatchSelection() {
      return ctx.isOcean && selectedOceanCellKeys.size > 1;
    }

    function formatOceanBatchPanel() {
      if (ctx.isVent) return formatVentBatchPanel();
      const entries = selectedOceanEntries();
      const manualCount = entries.filter(([, cell]) => isOceanManualCell(cell)).length;
      const coastalCount = entries.filter(([, cell]) => hasOceanCoastalCurrent(cell)).length;
      const fluvialCount = entries.filter(([, cell]) => hasOceanFluvialCurrent(cell)).length;
      const missingCurrentCount = entries.filter(([, cell]) => oceanCurrentCategory(cell) === 'non-renseigne').length;
      const avgSpeed = entries.length
        ? entries.reduce((sum, [, cell]) => sum + oceanCellSpeed(cell), 0) / entries.length
        : 0;
      const actionHtml = oceanCellEditing
        ? formatOceanCellEditForm(entries[0]?.[1])
        : [
          oceanCellActionsHtml({ editLabel: 'Éditer tous' }).replace('</div>', '<button type="button" class="tool-btn" data-ocean-action="clear-selection">Tout désélectionner</button></div>'),
        ].join('');
      return [
        '<div class="ocean-cell-detail">',
        `<div class="ocean-cell-title">Sélection multiple (${entries.length} cellules)<span class="ocean-cell-badge">édition commune</span></div>`,
        `<div class="sea-prop"><span>Contenu :</span> ${manualCount} manuelle(s), ${coastalCount} courant(s) double(s), ${fluvialCount} cellule(s) avec courant fluvial, ${missingCurrentCount} courant(s) principal(aux) non renseigné(s)</div>`,
        `<div class="sea-prop"><span>Vitesse moyenne :</span> ${avgSpeed.toFixed(2)} nd</div>`,
        '<div class="sea-prop"><span>Application :</span> les valeurs saisies seront appliquées à toutes les cellules sélectionnées.</div>',
        actionHtml,
        '</div>',
      ].join('');
    }

    function fluvialCurrentFormState(cell) {
      return oceanFluvialCurrents(cell).map(current => ({
        riverId: oceanFluvialCourseName(current),
        courseId: oceanFluvialCourseId(current),
        speedKnot: Math.round(oceanCellSpeed(current) * 100) / 100,
        dirToDeg: Math.round(normalizeAngle(Number(current.dirToDeg) || 0) * 10) / 10,
      }));
    }

    function fluvialCourseSelectOptions(selectedCourseId = '') {
      const entries = Object.entries(oceanFluvialCourses())
        .sort(([, first], [, second]) => (
          String(first.riverId || '').localeCompare(String(second.riverId || ''), 'fr')
          || String(first.branch || '').localeCompare(String(second.branch || ''), 'fr')
        ));
      return [
        `<option value=""${selectedCourseId ? '' : ' selected'}>Créer un nouveau tracé technique</option>`,
        ...entries.map(([courseId, course]) => {
          const branch = course.branch ? ` — bras ${course.branch}` : '';
          const label = `${course.riverId || courseId}${branch} [${courseId}]`;
          return `<option value="${escapeAttr(courseId)}"${courseId === selectedCourseId ? ' selected' : ''}>${escapeHtmlText(label)}</option>`;
        }),
      ].join('');
    }

    function formatOceanFluvialAccess(cellKey, courseId, grid = getOceanGrid()) {
      const access = oceanFluvialAccess(cellKey, courseId, grid);
      if (!access) return '';
      return `<div class="sea-prop"><span>Accès :</span> ${FleuvesAcces.libelle(access.max)} (${access.regle ? 'réglé dans cette cellule' : 'hérité de l’aval'})</div>`;
    }

    // Réglage vide = hérité de l'aval. Le changement vaut aussi pour l'amont du même cours.
    function formatFluvialAccessSelect(current, courseId, disabled) {
      const keys = oceanTargetKeys();
      const access = keys.length === 1 ? oceanFluvialAccess(keys[0], courseId) : null;
      const value = current?.tirantMax ? String(current.tirantMax) : '';
      const inherited = `Hérité de l’aval${access ? ` (${FleuvesAcces.libelle(access.herite)})` : ''}`;
      const paliers = new Set([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7]);
      if (value) paliers.add(Number(value));
      paliers.delete(FleuvesAcces.LIBRE);
      const options = [['', inherited],
        ...[...paliers].sort((a, b) => a - b).map(m => [String(m), `${FleuvesAcces.libelle(m)} maximum`]),
        [String(FleuvesAcces.LIBRE), 'Libre (tous navires)']];
      return [
        '<label class="ocean-fluvial-advanced-wide">Tirant d’eau maximal, cette cellule et l’amont',
        `<select data-fluvial-field="tirantMax" data-initial="${value}"${disabled}>`,
        ...options.map(([v, label]) => `<option value="${v}"${v === value ? ' selected' : ''}>${escapeHtmlText(label)}</option>`),
        '</select>',
        '</label>',
      ].join('');
    }

    function formatFluvialAdvancedFields(current, enabled) {
      const courseId = oceanFluvialCourseId(current);
      const course = oceanFluvialCourses()[courseId] || {};
      const policy = course.terminalPolicy || { type: 'sea', mouthMode: 'single' };
      const disabled = enabled ? '' : ' disabled';
      const technicalRenameControl = courseId
        ? [
          '<label class="ocean-cell-toggle ocean-fluvial-advanced-wide ocean-fluvial-course-rename">',
          `<input type="checkbox" data-fluvial-field="renameCourseId" data-initial="false"${disabled}>`,
          'Renommer cet identifiant technique partout (opération globale)',
          '</label>',
        ].join('')
        : '';
      const option = (value, label, selected) => (
        `<option value="${escapeAttr(value)}"${selected ? ' selected' : ''}>${escapeHtmlText(label)}</option>`
      );
      return [
        '<details class="ocean-fluvial-advanced">',
        '<summary>Options avancées</summary>',
        '<div class="ocean-fluvial-advanced-grid">',
        formatFluvialAccessSelect(current, courseId, disabled),
        '<label class="ocean-fluvial-advanced-wide">Choisir un tracé existant (raccourci facultatif)',
        `<select data-fluvial-field="attachmentCourseId" data-initial="${escapeAttr(courseId)}"${disabled}>`,
        fluvialCourseSelectOptions(courseId),
        '</select>',
        '</label>',
        '<label>Identifiant technique (courseId)',
        `<input type="text" data-fluvial-field="courseId" data-initial="${escapeAttr(courseId)}" value="${escapeAttr(courseId)}" placeholder="Automatique si vide"${disabled}>`,
        '</label>',
        technicalRenameControl,
        '<label>Groupe hydrologique (watercourseId)',
        `<input type="text" data-fluvial-field="watercourseId" data-initial="${escapeAttr(course.watercourseId || '')}" value="${escapeAttr(course.watercourseId || '')}" placeholder="Automatique si vide"${disabled}>`,
        '</label>',
        '<label>Code du bras',
        `<input type="text" data-fluvial-field="branch" data-initial="${escapeAttr(course.branch || '')}" value="${escapeAttr(course.branch || '')}" placeholder="Ex. main"${disabled}>`,
        '</label>',
        '<label>Source du vecteur',
        `<input type="text" data-fluvial-field="source" data-initial="${escapeAttr(current?.source || 'manual')}" value="${escapeAttr(current?.source || 'manual')}"${disabled}>`,
        '</label>',
        '<label>Politique terminale',
        `<select data-fluvial-field="terminalType" data-initial="${escapeAttr(policy.type || 'sea')}"${disabled}>`,
        option('sea', 'Embouchure maritime', policy.type === 'sea'),
        option('junction', 'Jonction dans un autre cours', policy.type === 'junction'),
        option('unresolved', 'Terminaison non localisée', policy.type === 'unresolved'),
        '</select>',
        '</label>',
        '<label>Mode d’embouchure',
        `<select data-fluvial-field="mouthMode" data-initial="${escapeAttr(policy.mouthMode || 'single')}"${policy.type === 'sea' && enabled ? '' : ' disabled'}>`,
        option('single', 'Simple', policy.mouthMode !== 'multiple'),
        option('multiple', 'Multiple', policy.mouthMode === 'multiple'),
        '</select>',
        '</label>',
        '<label class="ocean-fluvial-advanced-wide">Justification de la terminaison non localisée',
        `<input type="text" data-fluvial-field="terminalReason" data-initial="${escapeAttr(policy.reason || '')}" value="${escapeAttr(policy.reason || '')}" placeholder="Obligatoire pour une exception"${policy.type === 'unresolved' && enabled ? '' : ' disabled'}>`,
        '</label>',
        '<div class="sea-prop ocean-fluvial-advanced-hint"><span>Identifiant technique :</span> le modifier réaffecte uniquement ce tracé dans la sélection. Un identifiant existant rattache les cellules à ce tracé ; un identifiant inédit crée un nouveau tracé avec les métadonnées affichées. Seule la case de renommage ci-dessus agit globalement.</div>',
        '</div>',
        '</details>',
      ].join('');
    }

    function updateFluvialTerminalFields(row) {
      const enabled = row?.querySelector('[data-fluvial-field="enabled"]')?.checked === true;
      const terminalType = row?.querySelector('[data-fluvial-field="terminalType"]')?.value || 'sea';
      const mouthMode = row?.querySelector('[data-fluvial-field="mouthMode"]');
      const reason = row?.querySelector('[data-fluvial-field="terminalReason"]');
      if (mouthMode) mouthMode.disabled = !enabled || terminalType !== 'sea';
      if (reason) reason.disabled = !enabled || terminalType !== 'unresolved';
    }

    function updateFluvialAdvancedCourseSelection(row) {
      if (!row) return;
      const selectedCourseId = row.querySelector('[data-fluvial-field="attachmentCourseId"]')?.value || '';
      const course = oceanFluvialCourses()[selectedCourseId] || null;
      const courseIdField = row.querySelector('[data-fluvial-field="courseId"]');
      const riverIdField = row.querySelector('[data-fluvial-field="riverId"]');
      const watercourseField = row.querySelector('[data-fluvial-field="watercourseId"]');
      const branchField = row.querySelector('[data-fluvial-field="branch"]');
      const terminalField = row.querySelector('[data-fluvial-field="terminalType"]');
      const mouthModeField = row.querySelector('[data-fluvial-field="mouthMode"]');
      const reasonField = row.querySelector('[data-fluvial-field="terminalReason"]');
      const multipleMouthField = row.querySelector('[data-fluvial-field="multipleMouth"]');
      const renameCourseIdField = row.querySelector('[data-fluvial-field="renameCourseId"]');
      if (renameCourseIdField) renameCourseIdField.checked = false;
      if (course) {
        if (courseIdField) {
          courseIdField.value = selectedCourseId;
        }
        if (riverIdField) riverIdField.value = course.riverId || '';
        if (watercourseField) watercourseField.value = course.watercourseId || '';
        if (branchField) branchField.value = course.branch || '';
        if (terminalField) terminalField.value = course.terminalPolicy?.type || 'sea';
        if (mouthModeField) mouthModeField.value = course.terminalPolicy?.mouthMode || 'single';
        if (reasonField) reasonField.value = course.terminalPolicy?.reason || '';
        if (multipleMouthField) {
          const multiple = course.terminalPolicy?.type === 'sea'
            && course.terminalPolicy?.mouthMode === 'multiple';
          multipleMouthField.checked = multiple;
          multipleMouthField.dataset.initial = String(multiple);
        }
      } else if (courseIdField && row.dataset.originalCourseId) courseIdField.value = '';
      updateFluvialCourseIdRenameState(row);
      updateFluvialTerminalFields(row);
    }

    function updateFluvialCourseIdRenameState(row) {
      if (!row) return;
      const enabled = row.querySelector('[data-fluvial-field="enabled"]')?.checked === true;
      const renameField = row.querySelector('[data-fluvial-field="renameCourseId"]');
      const attachmentField = row.querySelector('[data-fluvial-field="attachmentCourseId"]');
      const courseIdField = row.querySelector('[data-fluvial-field="courseId"]');
      const renaming = enabled && renameField?.checked === true;
      if (attachmentField) attachmentField.disabled = !enabled || renaming;
      if (!courseIdField) return;
      courseIdField.disabled = !enabled;
      if (!renaming && row.dataset.originalCourseId) {
        courseIdField.value ||= attachmentField?.value || row.dataset.originalCourseId;
      }
    }

    function formatFluvialCurrentRows(cell) {
      const grid = getOceanGrid();
      const currents = oceanFluvialCurrents(cell);
      const cellKey = oceanTargetKeys().length === 1 ? oceanTargetKeys()[0] : null;
      const mouthCourseIds = new Set(oceanFluvialMouths(grid)
        .filter(mouth => mouth.cellKey === cellKey)
        .map(mouth => mouth.courseId));
      const rows = [...currents, null].map((current, index) => {
        const enabled = !!current;
        const courseId = oceanFluvialCourseId(current);
        const policy = oceanFluvialCourses(grid)[courseId]?.terminalPolicy || null;
        const isMouth = mouthCourseIds.has(courseId);
        const multipleMouth = policy?.type === 'sea' && policy?.mouthMode === 'multiple';
        const speed = enabled ? oceanCellSpeed(current) : 0.8;
        const direction = enabled && Number.isFinite(Number(current.dirToDeg))
          ? capDepuisDirToDeg(current.dirToDeg)
          : 0;
        return [
          `<div class="ocean-fluvial-current" data-fluvial-index="${index}" data-original-course-id="${escapeAttr(oceanFluvialCourseId(current))}">`,
          '<label class="ocean-cell-toggle ocean-fluvial-enable">',
          `<input type="checkbox" data-fluvial-field="enabled" data-initial="${enabled}"${enabled ? ' checked' : ''}>`,
          enabled ? `Tracé ${index + 1}` : 'Ajouter un tracé fluvial',
          '</label>',
          '<label>Nom du cours (registre)',
          `<input type="text" data-fluvial-field="riverId" data-initial="${escapeAttr(current ? oceanFluvialCourseName(current, grid) : '')}" value="${escapeAttr(current ? oceanFluvialCourseName(current, grid) : '')}" placeholder="Ex. Río Orénoque"${enabled ? '' : ' disabled'}>`,
          '</label>',
          '<label>Vitesse fluviale (nd)',
          `<input type="number" min="0" step="0.01" data-fluvial-field="speed" data-initial="${escapeAttr(speed.toFixed(2))}" value="${escapeAttr(speed.toFixed(2))}"${enabled ? '' : ' disabled'}>`,
          '</label>',
          '<label>Direction fluviale, vers (° compas)',
          `<input type="number" min="0" max="359.9" step="0.1" data-fluvial-field="direction" data-initial="${escapeAttr(direction.toFixed(1))}" value="${escapeAttr(direction.toFixed(1))}"${enabled ? '' : ' disabled'}>`,
          '</label>',
          formatFluvialAdvancedFields(current, enabled),
          oceanTargetKeys().length === 1 ? [
            policy?.type === 'unresolved'
              ? '<div class="sea-prop ocean-fluvial-topology-hint"><span>Terminaison :</span> non localisée (exception déclarée)</div>'
              : [
                '<label class="ocean-cell-toggle ocean-fluvial-outlet">',
                `<input type="checkbox" data-fluvial-field="mouth" data-initial="${isMouth}"${isMouth ? ' checked' : ''}${enabled ? '' : ' disabled'}>`,
                'Embouchure dans cette cellule',
                '</label>',
                '<label class="ocean-cell-toggle ocean-fluvial-outlet">',
                `<input type="checkbox" data-fluvial-field="multipleMouth" data-initial="${multipleMouth}"${multipleMouth ? ' checked' : ''}${enabled ? '' : ' disabled'}>`,
                'Embouchure multiple',
                '</label>',
              ].join(''),
          ].join('') : '',
          '</div>',
        ].join('');
      }).join('');
      return [
        `<fieldset id="ocean-fluvial-currents" class="ocean-fluvial-currents" data-initial="${escapeAttr(JSON.stringify(fluvialCurrentFormState(cell)))}">`,
        '<legend>Courants fluviaux</legend>',
        rows,
        '</fieldset>',
      ].join('');
    }

    function fluvialTopologyCandidates(cellKey) {
      const grid = getOceanGrid();
      const cell = grid.cells[cellKey];
      const local = oceanFluvialCurrents(cell)
        .map(current => ({ courseId: oceanFluvialCourseId(current), cellKey }));
      const candidates = [];
      const localCoursePairs = new Set();
      const coursePairSignature = (firstCourseId, secondCourseId) => (
        [firstCourseId, secondCourseId].sort().join('\u0000')
      );
      for (let firstIdx = 0; firstIdx < local.length; firstIdx++) {
        for (let secondIdx = firstIdx + 1; secondIdx < local.length; secondIdx++) {
          if (local[firstIdx].courseId !== local[secondIdx].courseId) {
            candidates.push({ first: local[firstIdx], second: local[secondIdx] });
            localCoursePairs.add(coursePairSignature(
              local[firstIdx].courseId,
              local[secondIdx].courseId,
            ));
          }
        }
      }
      oceanHexNeighbourKeys(cellKey, cell).forEach(neighbourKey => {
        oceanFluvialCurrents(grid.cells[neighbourKey]).forEach(current => {
          const neighbour = { courseId: oceanFluvialCourseId(current), cellKey: neighbourKey };
          local.forEach(first => {
            if (first.courseId === neighbour.courseId) return;
            // Si les deux tracés cohabitent dans la cellule éditée, leur
            // relation doit être ancrée ici. Proposer aussi leurs occurrences
            // voisines créerait plusieurs emplacements indiscernables pour
            // une même naissance ou confluence.
            if (localCoursePairs.has(coursePairSignature(first.courseId, neighbour.courseId))) return;
            candidates.push({ first, second: neighbour });
          });
        });
      });
      const seen = new Set();
      return candidates.filter(candidate => {
        const endpoints = [
          `${candidate.first.cellKey}\u0000${candidate.first.courseId}`,
          `${candidate.second.cellKey}\u0000${candidate.second.courseId}`,
        ].sort();
        const signature = endpoints.join('\u0001');
        if (seen.has(signature)) return false;
        seen.add(signature);
        return true;
      });
    }

    function fluvialPairConnection(candidate) {
      return oceanFluvialConnections().find(item => {
        const direct = item.fromCourseId === candidate.first.courseId
          && item.fromCellKey === candidate.first.cellKey
          && item.toCourseId === candidate.second.courseId
          && item.toCellKey === candidate.second.cellKey;
        const reverse = item.fromCourseId === candidate.second.courseId
          && item.fromCellKey === candidate.second.cellKey
          && item.toCourseId === candidate.first.courseId
          && item.toCellKey === candidate.first.cellKey;
        return direct || reverse;
      });
    }

    function fluvialPairRelationValue(candidate) {
      const connection = fluvialPairConnection(candidate);
      return connection
        ? `${connection.type}:${connection.fromCourseId}>${connection.toCourseId}`
        : '';
    }

    function formatFluvialTopologyControls(cell) {
      if (oceanTargetKeys().length !== 1) {
        return '<div class="sea-prop ocean-fluvial-topology-hint"><span>Topologie :</span> sélectionner une seule cellule pour renseigner embouchures, fourches et jonctions.</div>';
      }
      const cellKey = oceanTargetKeys()[0];
      const grid = getOceanGrid();
      const candidates = fluvialTopologyCandidates(cellKey);
      if (!candidates.length) return '';
      const rows = candidates.map((candidate, index) => {
        const { first, second } = candidate;
        const connection = fluvialPairConnection(candidate);
        const value = fluvialPairRelationValue(candidate);
        const multicell = !!oceanFluvialConnectionEventId(connection);
        const firstLabel = oceanFluvialCourseLabel(grid.cells[first.cellKey], first.courseId);
        const secondLabel = oceanFluvialCourseLabel(grid.cells[second.cellKey], second.courseId);
        const neighbourSuffix = first.cellKey === second.cellKey ? '' : ` — cellule voisine ${second.cellKey}`;
        const technicalSummary = `${first.courseId} (${first.cellKey}) ↔ ${second.courseId} (${second.cellKey})`;
        const option = (optionValue, label) => `<option value="${escapeAttr(optionValue)}"${value === optionValue ? ' selected' : ''}>${escapeHtmlText(label)}</option>`;
        return [
          `<div class="ocean-fluvial-relation" data-fluvial-pair-index="${index}" data-first-course-id="${escapeAttr(first.courseId)}" data-first-cell-key="${escapeAttr(first.cellKey)}" data-second-course-id="${escapeAttr(second.courseId)}" data-second-cell-key="${escapeAttr(second.cellKey)}">`,
          `<span>${escapeHtmlText(firstLabel)} / ${escapeHtmlText(secondLabel + neighbourSuffix)}<code>${escapeHtmlText(technicalSummary)}</code></span>`,
          `<select data-fluvial-relation data-initial="${escapeAttr(value)}">`,
          option('', 'Aucune connexion'),
          option(`fork:${first.courseId}>${second.courseId}`, `Fourche : ${firstLabel} → ${secondLabel}`),
          option(`fork:${second.courseId}>${first.courseId}`, `Fourche : ${secondLabel} → ${firstLabel}`),
          option(`junction:${first.courseId}>${second.courseId}`, `Jonction : ${firstLabel} se termine dans ${secondLabel}`),
          option(`junction:${second.courseId}>${first.courseId}`, `Jonction : ${secondLabel} se termine dans ${firstLabel}`),
          '</select>',
          '<label class="ocean-cell-toggle ocean-fluvial-multicell">',
          `<input type="checkbox" data-fluvial-multicell data-initial="${multicell}"${multicell ? ' checked' : ''}${value ? '' : ' disabled'}>`,
          'Connexion répartie sur plusieurs cellules',
          '</label>',
          '</div>',
        ].join('');
      }).join('');
      return [
        '<fieldset id="ocean-fluvial-topology" class="ocean-fluvial-currents ocean-fluvial-topology">',
        '<legend>Relations entre cours</legend>',
        rows,
        '</fieldset>',
      ].join('');
    }

    function formatOceanCellEditForm(cell) {
      if (!cell) return '';
      const domainOptions = [...new Set([
        ...Object.values(getOceanGrid()?.cells || {}).map(item => item.domain).filter(Boolean),
        'bariana',
        'fluvial',
      ])].sort();
      const mainSpeed = oceanCellSpeed(cell);
      const navigationValue = oceanNavigationValue(cell);
      const legacyNavigationValue = oceanNavigationCombinationAllowed(oceanNavigationTypes(cell))
        ? ''
        : navigationValue;
      const explicitCalm = cell.calmeRenseigne === true && mainSpeed === 0;
      const mainDir = capDepuisDirToDeg(Number.isFinite(Number(cell.dirToDeg))
        ? Number(cell.dirToDeg)
        : Math.atan2(Number(cell.yKnot) || 0, Number(cell.xKnot) || 0) * 180 / Math.PI);
      const hasCoastal = hasOceanCoastalCurrent(cell);
      const coastal = cell.coastal || cell;
      const coastalSpeed = oceanCellSpeed(coastal);
      const coastalDir = capDepuisDirToDeg(Number.isFinite(Number(coastal.dirToDeg))
        ? Number(coastal.dirToDeg)
        : Math.atan2(Number(coastal.yKnot) || 0, Number(coastal.xKnot) || 0) * 180 / Math.PI);
      const restoreButton = isOceanManualCell(cell) || hasCoastal
        ? '<button type="button" class="tool-btn" data-ocean-action="restore">Rétablir Copernicus</button>'
        : '';
      return [
        '<div class="ocean-cell-form">',
        '<label>Vitesse (nd)',
        `<input id="ocean-main-speed" type="number" min="0" step="0.01" value="${escapeAttr(mainSpeed.toFixed(2))}" data-initial="${escapeAttr(mainSpeed.toFixed(2))}"${explicitCalm ? ' disabled' : ''}>`,
        '</label>',
        '<label>Direction, vers (° compas, 0 = N)',
        `<input id="ocean-main-dir" type="number" min="0" max="359.9" step="0.1" value="${escapeAttr(mainDir.toFixed(1))}" data-initial="${escapeAttr(mainDir.toFixed(1))}"${explicitCalm ? ' disabled' : ''}>`,
        '</label>',
        '<label class="ocean-cell-toggle">',
        `<input id="ocean-main-calm" type="checkbox"${explicitCalm ? ' checked' : ''} data-initial="${explicitCalm}">`,
        'Courant nul renseigné (calme)',
        '</label>',
        '<label class="ocean-cell-toggle">',
        `<input id="ocean-has-coastal" type="checkbox"${hasCoastal ? ' checked' : ''} data-initial="${hasCoastal}">`,
        'Ajouter un courant côtier',
        '</label>',
        `<div id="ocean-coastal-fields" class="ocean-coastal-fields" style="${hasCoastal ? '' : 'display:none;'}">`,
        '<label>Vitesse côtière (nd)',
        `<input id="ocean-coastal-speed" type="number" min="0" step="0.01" value="${escapeAttr(coastalSpeed.toFixed(2))}" data-initial="${escapeAttr(coastalSpeed.toFixed(2))}">`,
        '</label>',
        '<label>Direction côtière, vers (° compas)',
        `<input id="ocean-coastal-dir" type="number" min="0" max="359.9" step="0.1" value="${escapeAttr(coastalDir.toFixed(1))}" data-initial="${escapeAttr(coastalDir.toFixed(1))}">`,
        '</label>',
        '</div>',
        formatFluvialCurrentRows(cell),
        formatFluvialTopologyControls(cell),
        '<label>Nature de navigation',
        `<select id="ocean-nature-nav" data-initial="${escapeAttr(navigationValue)}">`,
        legacyNavigationValue
          ? `<option value="${escapeAttr(legacyNavigationValue)}" selected disabled>Combinaison héritée invalide — choisir une nature valide</option>`
          : '',
        `<option value=""${oceanNavigationValue(cell) === '' ? ' selected' : ''}>Non renseignée</option>`,
        `<option value="hauturiere"${oceanNavigationValue(cell) === 'hauturiere' ? ' selected' : ''}>Haute mer</option>`,
        `<option value="cotiere"${oceanNavigationValue(cell) === 'cotiere' ? ' selected' : ''}>Côtière</option>`,
        `<option value="fluviale"${oceanNavigationValue(cell) === 'fluviale' ? ' selected' : ''}>Fluviale</option>`,
        `<option value="cotiere+hauturiere"${oceanNavigationValue(cell) === 'cotiere+hauturiere' ? ' selected' : ''}>Côtière + haute mer</option>`,
        `<option value="cotiere+fluviale"${oceanNavigationValue(cell) === 'cotiere+fluviale' ? ' selected' : ''}>Côtière + fluviale</option>`,
        '</select>',
        '</label>',
        '<label>Région de travail',
        `<select id="ocean-domain" data-initial="${escapeAttr(cell.domain || '')}">`,
        `<option value=""${!cell.domain ? ' selected' : ''}>Non renseignée</option>`,
        ...domainOptions.map(domain => `<option value="${escapeAttr(domain)}"${cell.domain === domain ? ' selected' : ''}>${escapeHtmlText(OCEAN_DOMAIN_LABELS[domain] || domain)}</option>`),
        '</select>',
        '</label>',
        '</div>',
        '<div class="ocean-cell-actions">',
        '<button type="button" class="tool-btn" data-ocean-action="apply">Appliquer</button>',
        '<button type="button" class="tool-btn" data-ocean-action="cancel">Annuler</button>',
        restoreButton,
        '</div>',
      ].join('');
    }

    // ═══════════════════════════════════════════════════════════
    // HAUTS-FONDS — survol de risque (SÉMAPHORE)
    // ═══════════════════════════════════════════════════════════
    // Les courants-axe (rubans SVG legacy) ont été retirés — la donnée
    // courant vit désormais exclusivement dans la grille OCEAN/Copernicus
    // (voir js/navigation-jaillot.js). Seuls les hauts-fonds restent des
    // entités polygonales ; leur géométrie est éditée comme n'importe
    // quel polygone en TOPOGRAPHIE — Géo (zonesEdit). Ici on ne fait que
    // relire ces polygones pour le survol non-interactif en SÉMAPHORE.

    function escapeAttr(value) {
      return String(value ?? '')
        .replace(/&/g, '&amp;')
        .replace(/"/g, '&quot;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;');
    }

    function escapeHtmlText(value) {
      return String(value ?? '')
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;');
    }

    const SEA_KNOTS_TO_KMH_EDITOR = 1.852;

    function getWorkingShoals() {
      if (!zonesWorkingCopy.SHOAL_META) return [];
      return Object.entries(zonesWorkingCopy.SHOAL_META).map(([id, meta]) => ({
        id,
        ...meta,
        zone: zonesEdit[id] || [],
      }));
    }

    function zoneSeaPolygons(zone) {
      if (Array.isArray(zone)) {
        if (zone.length && typeof zone[0]?.[0] === 'number') {
          return [{ exterior: zone, holes: [] }];
        }
        return zone
          .map(item => currentZoneAsEditableObject(item))
          .filter(poly => poly.exterior.length > 2);
      }
      if (zone && Array.isArray(zone.polygons)) {
        return zone.polygons
          .map(item => currentZoneAsEditableObject(item))
          .filter(poly => poly.exterior.length > 2);
      }
      const poly = currentZoneAsEditableObject(zone);
      return poly.exterior.length > 2 ? [poly] : [];
    }

    function seaZoneLatLngs(zone) {
      return zoneSeaPolygons(zone).map(poly => {
        const rings = [poly.exterior, ...poly.holes].filter(ring => ring.length > 2);
        return rings.map(ring => ring.map(([x, y]) => pxToLatLng(x, y)));
      });
    }

    function seaPointInRing(pt, ring) {
      const [x, y] = pt;
      let inside = false;
      for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
        const [xi, yi] = ring[i];
        const [xj, yj] = ring[j];
        const intersects = ((yi > y) !== (yj > y))
          && (x < (xj - xi) * (y - yi) / ((yj - yi) || 1e-9) + xi);
        if (intersects) inside = !inside;
      }
      return inside;
    }

    function seaPointInZone(pt, zone) {
      return zoneSeaPolygons(zone).some(poly => (
        seaPointInRing(pt, poly.exterior)
        && !poly.holes.some(hole => seaPointInRing(pt, hole))
      ));
    }

    function normalizeNavLevel(value) {
      const level = Number(value);
      if (!Number.isFinite(level)) return 0;
      return Math.max(0, Math.min(5, Math.round(level)));
    }

    function semaphoreShoalVisible(shoal) {
      return !ctx.isSemaphore || (shoal.visibiliteNav ?? 0) <= semaphoreNavLevel;
    }

    function semaphoreVisibleShoals() {
      return getWorkingShoals().filter(semaphoreShoalVisible);
    }

    function cloneRing(ring) {
      return (ring || []).map(([x, y]) => [x, y]);
    }

    function currentZoneAsEditableObject(zone) {
      if (zone && Array.isArray(zone.polygons)) {
        return currentZoneAsEditableObject(zone.polygons[0]);
      }
      if (Array.isArray(zone)) {
        return { exterior: cloneRing(zone), holes: [] };
      }
      if (!zone || !Array.isArray(zone.exterior)) {
        return { exterior: [], holes: [] };
      }
      const holes = Array.isArray(zone.holes) ? zone.holes : (Array.isArray(zone.hole) ? [zone.hole] : []);
      return {
        exterior: cloneRing(zone.exterior),
        holes: holes.map(cloneRing),
      };
    }

    function renderShoalHoverLayer() {
      clearShoalHoverLayer();
      // Survol de risque des hauts-fonds : SÉMAPHORE uniquement, non-interactif.
      if (!ctx.isSemaphore) return;
      const shoals = semaphoreVisibleShoals();

      shoalHoverLayer = L.layerGroup().addTo(map);

      shoals.forEach(s => {
        const latlngs = seaZoneLatLngs(s.zone);
        if (!latlngs.some(poly => poly[0]?.length > 2)) return;
        L.polygon(latlngs, {
          color: 'rgba(130,80,30,0.9)',
          weight: 1.5,
          dashArray: '5 4',
          fillColor: 'rgba(100,55,15,0.38)',
          fillOpacity: 1,
          interactive: false,
        }).addTo(shoalHoverLayer);
      });
    }

    // Code mort — liste "currents-list" (ancien panneau Infos-Mers) et
    // panneau "current-detail" (ancien Géo-Mers/Infos-Mers), remplacés par
    // updateTopoInfoDetail() en TOPOGRAPHIE — Info.

    function renderShoalMetaFieldsHtml(shoal) {
      return `
    <label style="display:flex; align-items:center; gap:6px; font-size:0.74rem; color:var(--text-dim);">
      <span style="flex:1;">Libelle</span>
      <input type="text" value="${escapeAttr(shoal.label || shoal.id)}" data-shoal-meta="label"
        style="width:170px; background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:3px 5px; border-radius:2px; font-size:0.74rem;">
    </label>
    <label style="display:flex; align-items:center; gap:6px; font-size:0.74rem; color:var(--text-dim);">
      <span style="flex:1;">Visibilite Nav</span>
      <input type="number" min="0" max="5" step="1" value="${escapeAttr(shoal.visibiliteNav ?? 1)}" data-shoal-meta="visibiliteNav"
        style="width:74px; background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:3px 5px; border-radius:2px; font-size:0.74rem;">
    </label>
    <label style="display:flex; align-items:center; gap:6px; font-size:0.74rem; color:var(--text-dim);">
      <span style="flex:1;">Tirant max libre (m)</span>
      <input type="number" min="0" max="12" step="0.1" value="${escapeAttr(shoal.tirantMax ?? 3.5)}" data-shoal-meta="tirantMax"
        style="width:74px; background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:3px 5px; border-radius:2px; font-size:0.74rem;">
    </label>
    <label style="display:flex; align-items:center; gap:6px; font-size:0.74rem; color:var(--text-dim);">
      <span style="flex:1;">Tirant max avec Nav (m)</span>
      <input type="number" min="0" max="12" step="0.1" value="${escapeAttr(shoal.tirantMaxNav ?? '')}" placeholder="—" data-shoal-meta="tirantMaxNav"
        style="width:74px; background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:3px 5px; border-radius:2px; font-size:0.74rem;">
    </label>
    <label style="display:flex; align-items:center; gap:6px; font-size:0.74rem; color:var(--text-dim);">
      <span style="flex:1;">Nav min (passageNav)</span>
      <input type="number" min="0" max="5" step="1" value="${escapeAttr(shoal.passageNav ?? '')}" placeholder="—" data-shoal-meta="passageNav"
        style="width:74px; background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:3px 5px; border-radius:2px; font-size:0.74rem;">
    </label>
    <label style="display:flex; flex-direction:column; gap:4px; font-size:0.74rem; color:var(--text-dim);">
      <span>Risque / effet de jeu</span>
      <textarea data-shoal-meta="risque" rows="3"
        style="background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:5px; border-radius:2px; font-size:0.74rem; resize:vertical;">${escapeHtmlText(shoal.risque || '')}</textarea>
    </label>
    <label style="display:flex; flex-direction:column; gap:4px; font-size:0.74rem; color:var(--text-dim);">
      <span>Contexte</span>
      <textarea data-shoal-meta="contexte" rows="5"
        style="background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:5px; border-radius:2px; font-size:0.74rem; resize:vertical;">${escapeHtmlText(shoal.contexte || '')}</textarea>
    </label>
    <label style="display:flex; flex-direction:column; gap:4px; font-size:0.74rem; color:var(--text-dim);">
      <span>Note MJ</span>
      <textarea data-shoal-meta="note_mj" rows="4"
        style="background:rgba(0,0,0,0.28); border:1px solid rgba(212,175,55,0.35);
        color:var(--text-light); padding:5px; border-radius:2px; font-size:0.74rem; resize:vertical;">${escapeHtmlText(shoal.note_mj || '')}</textarea>
    </label>`;
    }

    function updateShoalMeta(shoal, input, options = {}) {
      const key = input.dataset.shoalMeta;
      if (!key) return;
      // Écrit directement dans la copie de travail des métadonnées — shoal
      // (retourné par getWorkingShoals()) est un objet reconstruit à chaque
      // appel, pas une référence stable.
      const meta = zonesWorkingCopy.SHOAL_META?.[shoal.id];
      if (!meta) return;
      if (key === 'tirantMax' || key === 'tirantMaxNav' || key === 'passageNav') {
        const raw = input.value.trim();
        if (raw === '' || raw === '—') { delete meta[key]; return; }
        const value = key === 'passageNav'
          ? Math.max(0, Math.min(5, Math.round(Number(raw))))
          : Math.max(0, Math.min(12, Math.round(Number(raw) * 10) / 10));
        if (!Number.isFinite(value)) return;
        meta[key] = value;
      } else if (key === 'visibiliteNav') {
        const value = Math.max(0, Math.min(5, Math.round(Number(input.value))));
        if (!Number.isFinite(value)) return;
        meta.visibiliteNav = value;
      } else {
        const value = input.value.trim();
        if (value) meta[key] = value;
        else delete meta[key];
      }

      if (!options.soft) {
        refresh(R.PANEL);
      }
    }

    function clearShoalHoverLayer() {
      if (shoalHoverLayer) { map.removeLayer(shoalHoverLayer); shoalHoverLayer = null; }
    }

    // Affiche le contour de la cellule OCEAN actuellement inspectée (Sémaphore
    // ou Infos — Mers). L'ancien système SEA_CELLS (peinture manuelle
    // courant/vent case par case) a été retiré : il n'était plus lu par aucun
    // outil en aval et ses boutons n'étaient déjà plus rendus dans l'UI.
    function renderSeaCells() {
      if (!seaCellLayer) return;
      seaCellLayer.clearLayers();
      seaCellLayers = {};
      if (!(ctx.isSemaphore || ctx.isOcean)) return;
      const grid = getOceanGrid();
      const diagnosticKeys = ctx.isOcean
        ? filteredOceanEntries()
          .filter(([key]) => oceanSessionEditsVisible && sessionEditedOceanCellKeys.has(key))
          .map(([key]) => key)
        : [];
      const keys = ctx.isOcean
        ? [...new Set([...diagnosticKeys, ...selectedOceanCellKeys, selectedSeaCellKey].filter(Boolean))]
        : [selectedSeaCellKey].filter(Boolean);
      keys.forEach(key => {
        const cell = grid?.cells?.[key];
        if (grid.topology !== 'hex') throw new Error('Grille OCEAN invalide : seule la topologie hex est supportée.');
        const shape = L.polygon(oceanCellLatLngsFromKey(key, cell), seaCellStyle(key));
        shape.addTo(seaCellLayer);
        seaCellLayers[key] = shape;
      });
    }

    // Actions et presse-papiers OCÉANOGRAPHIE.
    function selectedOceanCell() {
      const grid = getOceanGrid();
      return selectedSeaCellKey ? grid?.cells?.[selectedSeaCellKey] : null;
    }

    function oceanTargetKeys({ includeMissing = false } = {}) {
      const grid = getOceanGrid();
      const keys = isOceanBatchSelection()
        ? orderedOceanKeys(selectedOceanCellKeys)
        : [selectedSeaCellKey].filter(Boolean);
      return includeMissing ? keys : keys.filter(key => !!grid?.cells?.[key]);
    }

    function oceanEditTargets() {
      if (isOceanBatchSelection()) return selectedOceanEntries().map(([, cell]) => cell);
      const cell = selectedOceanCell();
      return cell ? [cell] : [];
    }

    function oceanCopyEntries() {
      return isOceanBatchSelection()
        ? selectedOceanEntries()
        : [[selectedSeaCellKey, selectedOceanCell()]].filter(([, cell]) => !!cell);
    }

    function updateOceanToolbarActionState() {
      if (!ctx.isOcean) return;
      const copyBtn = document.querySelector('[data-ocean-toolbar-action="copy"]');
      const pasteBtn = document.querySelector('[data-ocean-toolbar-action="paste"]');
      const deleteBtn = document.querySelector('[data-ocean-toolbar-action="delete"]');
      if (copyBtn) copyBtn.disabled = oceanCopyEntries().length === 0;
      if (pasteBtn) pasteBtn.disabled = !hasOceanClipboard() || oceanTargetKeys({ includeMissing: true }).length === 0;
      if (deleteBtn) deleteBtn.disabled = oceanTargetKeys().length === 0;
    }

    function setOceanCellEditing(editing) {
      oceanCellEditing = !!editing && oceanEditTargets().length > 0;
      updateInfosMersOceanPanel();
    }

    // Ajuste la vitesse d'une cellule par un facteur multiplicatif, cible ou
    // voisine de halo. referenceResult (cible déjà ajustée) n'est fourni que
    // pour une voisine ; manualDir n'est fourni que pour une cible sans
    // aucune direction exploitable (résolu en amont dans applyOceanCellAdjustToKeys).
    // Priorité de direction quand il faut amorcer un vecteur nul :
    // 1) direction résiduelle propre à la cellule (fréquente sur les
    //    données Copernicus à vitesse nulle — cible ou voisine) ;
    // 2) direction de la cible déjà ajustée, héritée par une voisine sans
    //    direction propre ;
    // 3) direction saisie manuellement (cas d'une cible sans aucune des deux).
    function oceanApplyAdjustFactor(cell, factor, attenuate, referenceResult, manualDir) {
      rememberOriginalOceanCell(cell);
      const currentSpeed = oceanCellSpeed(cell);
      const residualDir = Number.isFinite(Number(cell.dirToDeg)) ? Number(cell.dirToDeg) : null;
      let newSpeed;
      let newDir;
      if (currentSpeed > 0) {
        newSpeed = currentSpeed * (attenuate ? (1 - factor) : (1 + factor));
        newDir = residualDir ?? 0;
      } else if (attenuate) {
        newSpeed = 0;
        newDir = residualDir ?? 0;
      } else {
        newDir = residualDir ?? referenceResult?.dir ?? manualDir;
        if (!Number.isFinite(newDir)) {
          throw new Error('Direction manquante pour amplifier une cellule sans vecteur.');
        }
        newSpeed = referenceResult
          ? Math.round(referenceResult.speed * OCEAN_ADJUST_HALO_RATIO * 1000) / 1000
          : OCEAN_ADJUST_TARGET_FLOOR;
      }
      Object.assign(cell, oceanVectorFromSpeedDir(newSpeed, newDir));
      return { speed: newSpeed, dir: newDir };
    }

    // Point d'entrée du clic en mode outil "Amplifier/Atténuer" : pot de
    // peinture. Si la cellule cliquée fait partie d'une sélection multiple
    // déjà constituée avec l'outil Sélection, le réglage s'applique à tout
    // le groupe ; sinon uniquement à la cellule cliquée.
    function applyOceanCellAdjustAt(clickedKey) {
      const grid = getOceanGrid();
      if (!grid?.cells?.[clickedKey]) return;
      const targetKeys = selectedOceanCellKeys.has(clickedKey)
        ? orderedOceanKeys(selectedOceanCellKeys)
        : [clickedKey];
      applyOceanCellAdjustToKeys(targetKeys);
    }

    function applyOceanCellAdjustToKeys(targetKeys) {
      const grid = getOceanGrid();
      if (!targetKeys.length || !grid) return;
      const attenuate = oceanAdjustAttenuate;
      // Le % personnalisé (sans plafond à 15%) prévaut sur le curseur 5/10/15%
      // s'il est renseigné. En mode Atténuer, plafonné à 100% : au-delà,
      // (1 - facteur) deviendrait négatif et donnerait une vitesse négative.
      const rawFactor = (Number.isFinite(oceanAdjustCustomFactor) && oceanAdjustCustomFactor > 0)
        ? oceanAdjustCustomFactor / 100
        : (OCEAN_ADJUST_FACTORS[oceanAdjustFactorIdx] ?? OCEAN_ADJUST_FACTORS[1]);
      const factor = attenuate ? Math.min(rawFactor, 1) : rawFactor;
      const halo = oceanAdjustHalo;

      // Validation : en mode Amplifier, toute cible sans vecteur ni direction
      // résiduelle doit recevoir une direction — demandée au clic puisqu'il
      // n'y a plus de formulaire à remplir avant application. Annulation
      // (ou saisie invalide) sur une seule cellule annule tout le clic :
      // pas d'application partielle.
      const manualDirs = {};
      if (!attenuate) {
        for (const key of targetKeys) {
          const cell = grid.cells[key];
          if (!cell || oceanCellSpeed(cell) > 0 || Number.isFinite(Number(cell.dirToDeg))) continue;
          const val = window.prompt(`La cellule ${key} n'a ni vecteur ni direction résiduelle.\nDirection à utiliser pour amplifier (° compas, vers où porte le courant, 0 = N) :`, '0');
          if (val === null) return;
          const num = Number(val);
          if (!Number.isFinite(num)) {
            alert(`Direction invalide pour ${key}.`);
            return;
          }
          manualDirs[key] = dirToDegDepuisCap(num);
        }
      }

      pushUndo(attenuate ? 'Atténuer cellules OCEAN' : 'Amplifier cellules OCEAN');

      const targetKeySet = new Set(targetKeys);
      const targetResults = {};
      targetKeys.forEach(key => {
        const cell = grid.cells[key];
        if (!cell) return;
        targetResults[key] = oceanApplyAdjustFactor(cell, factor, attenuate, null, manualDirs[key]);
        cell.source = 'manual';
        sessionEditedOceanCellKeys.add(key);
      });

      if (halo) {
        const haloFactor = factor * OCEAN_ADJUST_HALO_RATIO;
        // Regrouper les voisines par cibles bordantes, pour ne pas laisser
        // l'ordre de traitement (donc l'ordre de sélection) décider
        // arbitrairement quelle cible influence une voisine partagée.
        const neighborBorders = {};
        targetKeys.forEach(key => {
          if (!targetResults[key]) return;
          oceanHexNeighborKeys(key).forEach(nKey => {
            if (targetKeySet.has(nKey) || !grid.cells[nKey]) return; // déjà cible à part entière
            (neighborBorders[nKey] ??= []).push(key);
          });
        });
        // Une voisine à la frontière de plusieurs cibles ne reçoit le
        // facteur halo qu'une seule fois, quel que soit le nombre de cibles
        // qui la bordent — sinon un cumul la ferait dépasser l'amplification
        // du cœur de la zone sélectionnée. Référence unique : la cible
        // bordante la plus rapide (déjà le critère retenu pour établir la
        // direction/le plancher d'une voisine sans vecteur propre).
        Object.entries(neighborBorders).forEach(([nKey, borderingKeys]) => {
          const neighbor = grid.cells[nKey];
          const bestKey = borderingKeys.reduce((best, key) =>
            targetResults[key].speed > targetResults[best].speed ? key : best
          , borderingKeys[0]);
          oceanApplyAdjustFactor(neighbor, haloFactor, attenuate, targetResults[bestKey]);
          neighbor.source = 'manual';
          sessionEditedOceanCellKeys.add(nKey);
        });
      }

      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    function applyOceanCellEdit() {
      const targets = oceanEditTargets();
      if (!targets.length) return;
      const mainSpeedInput = document.getElementById('ocean-main-speed');
      const mainDirInput = document.getElementById('ocean-main-dir');
      const mainCalmInput = document.getElementById('ocean-main-calm');
      const hasCoastalInput = document.getElementById('ocean-has-coastal');
      const speedInput = document.getElementById('ocean-coastal-speed');
      const dirInput = document.getElementById('ocean-coastal-dir');
      const natureNavInput = document.getElementById('ocean-nature-nav');
      const domainInput = document.getElementById('ocean-domain');
      const fluvialContainer = document.getElementById('ocean-fluvial-currents');
      const mainSpeed = Number(mainSpeedInput?.value);
      const mainDir = dirToDegDepuisCap(Number(mainDirInput?.value));
      if (!Number.isFinite(mainSpeed) || mainSpeed < 0) {
        alert('La vitesse doit être un nombre positif ou nul.');
        mainSpeedInput?.focus();
        return;
      }
      if (!Number.isFinite(mainDir)) {
        alert('La direction doit être un nombre en degrés.');
        mainDirInput?.focus();
        return;
      }
      const hasCoastal = !!hasCoastalInput?.checked;
      const mainCalm = !!mainCalmInput?.checked;
      let coastalSpeed = 0;
      let coastalDir = 0;
      if (hasCoastal) {
        coastalSpeed = Number(speedInput?.value);
        coastalDir = dirToDegDepuisCap(Number(dirInput?.value));
        if (!Number.isFinite(coastalSpeed) || coastalSpeed < 0) {
          alert('La vitesse côtière doit être un nombre positif ou nul.');
          speedInput?.focus();
          return;
        }
        if (!Number.isFinite(coastalDir)) {
          alert('La direction côtière doit être un nombre en degrés.');
          dirInput?.focus();
          return;
        }
      }

      const fluvialRows = [...document.querySelectorAll('.ocean-fluvial-current')];
      const fluvialOperations = [];
      const fluvialRegistryEdits = [];
      const fluvialCourseIdRenames = [];
      const fluvialMouthEdits = [];
      const fluvialMouthModeEdits = [];
      for (const row of fluvialRows) {
        const enabledInput = row.querySelector('[data-fluvial-field="enabled"]');
        const enabled = enabledInput?.checked === true;
        const initiallyEnabled = enabledInput?.dataset.initial === 'true';
        const originalCourseId = String(row.dataset.originalCourseId || '');
        const riverIdInput = row.querySelector('[data-fluvial-field="riverId"]');
        const speedField = row.querySelector('[data-fluvial-field="speed"]');
        const directionField = row.querySelector('[data-fluvial-field="direction"]');
        const attachmentField = row.querySelector('[data-fluvial-field="attachmentCourseId"]');
        const technicalCourseIdField = row.querySelector('[data-fluvial-field="courseId"]');
        const renameCourseIdField = row.querySelector('[data-fluvial-field="renameCourseId"]');
        const watercourseIdField = row.querySelector('[data-fluvial-field="watercourseId"]');
        const branchField = row.querySelector('[data-fluvial-field="branch"]');
        const sourceField = row.querySelector('[data-fluvial-field="source"]');
        const terminalTypeField = row.querySelector('[data-fluvial-field="terminalType"]');
        const mouthModeField = row.querySelector('[data-fluvial-field="mouthMode"]');
        const terminalReasonField = row.querySelector('[data-fluvial-field="terminalReason"]');
        const mouthField = row.querySelector('[data-fluvial-field="mouth"]');
        const tirantMaxField = row.querySelector('[data-fluvial-field="tirantMax"]');
        const tirantMax = Number(tirantMaxField?.value) || null;
        const multipleMouthField = row.querySelector('[data-fluvial-field="multipleMouth"]');
        if (initiallyEnabled && !enabled) {
          fluvialOperations.push({ type: 'remove', originalCourseId });
          continue;
        }
        if (!enabled) continue;
        const riverId = String(riverIdInput?.value || '').trim();
        const speedKnot = Number(speedField?.value);
        const dirToDeg = dirToDegDepuisCap(Number(directionField?.value));
        if (!riverId) {
          alert('Chaque courant fluvial doit avoir un identifiant de fleuve.');
          riverIdInput?.focus();
          return;
        }
        if (!Number.isFinite(speedKnot) || speedKnot < 0) {
          alert('La vitesse fluviale doit être un nombre positif ou nul.');
          speedField?.focus();
          return;
        }
        if (!Number.isFinite(dirToDeg)) {
          alert('La direction fluviale doit être un nombre en degrés.');
          directionField?.focus();
          return;
        }
        const attachedCourseId = String(attachmentField?.value || '').trim();
        const requestedCourseId = String(technicalCourseIdField?.value || '').trim();
        const renameCourseId = initiallyEnabled && renameCourseIdField?.checked === true;
        const effectiveCourseId = requestedCourseId
          || attachedCourseId
          || nextOceanFluvialCourseId(riverId);
        const originalRegisteredCourse = oceanFluvialCourses()[originalCourseId] || null;
        const registeredCourse = renameCourseId
          ? originalRegisteredCourse
          : (oceanFluvialCourses()[effectiveCourseId] || null);
        const courseReassigned = initiallyEnabled
          && !renameCourseId
          && effectiveCourseId !== originalCourseId;
        const attachingExistingCourse = !renameCourseId
          && !!registeredCourse
          && effectiveCourseId !== originalCourseId;
        if (renameCourseId) {
          if (!originalRegisteredCourse) {
            alert(`Le tracé technique « ${originalCourseId} » n’existe plus dans le registre.`);
            technicalCourseIdField?.focus();
            return;
          }
          if (!requestedCourseId || requestedCourseId === originalCourseId) {
            alert('Saisir un nouvel identifiant technique différent de l’identifiant actuel.');
            technicalCourseIdField?.focus();
            return;
          }
          if (oceanFluvialCourses()[requestedCourseId]) {
            alert(`L’identifiant technique « ${requestedCourseId} » est déjà utilisé. Utiliser le menu de rattachement pour rejoindre ce tracé.`);
            technicalCourseIdField?.focus();
            return;
          }
          if (fluvialCourseIdRenames.some(edit => edit.toCourseId === requestedCourseId)) {
            alert(`Plusieurs tracés ne peuvent pas être renommés « ${requestedCourseId} » en même temps.`);
            technicalCourseIdField?.focus();
            return;
          }
        }
        if (!renameCourseId && !requestedCourseId && attachedCourseId && !registeredCourse) {
          alert(`Le tracé technique « ${attachedCourseId} » n’existe plus dans le registre.`);
          attachmentField?.focus();
          return;
        }
        const terminalType = attachingExistingCourse
          ? (registeredCourse.terminalPolicy?.type || 'sea')
          : (terminalTypeField?.value || registeredCourse?.terminalPolicy?.type || 'sea');
        const mouthMode = attachingExistingCourse
          ? (registeredCourse.terminalPolicy?.mouthMode || 'single')
          : (mouthModeField?.value || registeredCourse?.terminalPolicy?.mouthMode || 'single');
        const terminalReason = attachingExistingCourse
          ? String(registeredCourse.terminalPolicy?.reason || '').trim()
          : String(terminalReasonField?.value || '').trim();
        if (!['sea', 'junction', 'unresolved'].includes(terminalType)) {
          alert('La politique terminale sélectionnée est inconnue.');
          terminalTypeField?.focus();
          return;
        }
        if (terminalType === 'unresolved' && !terminalReason) {
          alert('Une terminaison non localisée doit être justifiée.');
          terminalReasonField?.focus();
          return;
        }
        const effectiveRiverId = attachingExistingCourse
          ? String(registeredCourse.riverId || effectiveCourseId)
          : riverId;
        const registry = attachingExistingCourse
          ? cloneJSON(registeredCourse)
          : {
            watercourseId: String(watercourseIdField?.value || '').trim() || effectiveCourseId,
            riverId: effectiveRiverId,
            branch: String(branchField?.value || '').trim() || null,
            terminalPolicy: terminalType === 'sea'
              ? { type: 'sea', mouthMode: mouthMode === 'multiple' ? 'multiple' : 'single' }
              : terminalType === 'junction'
                ? { type: 'junction' }
                : { type: 'unresolved', reason: terminalReason },
          };
        const source = String(sourceField?.value || '').trim() || 'manual';
        if (renameCourseId) {
          fluvialCourseIdRenames.push({
            fromCourseId: originalCourseId,
            toCourseId: effectiveCourseId,
            registry,
          });
        }
        if (registeredCourse) {
          const comparableRegistered = JSON.stringify({
            watercourseId: registeredCourse.watercourseId,
            riverId: registeredCourse.riverId,
            branch: registeredCourse.branch || null,
            terminalPolicy: registeredCourse.terminalPolicy,
          });
          if (!renameCourseId && JSON.stringify(registry) !== comparableRegistered) {
            fluvialRegistryEdits.push({
              courseId: effectiveCourseId,
              registry,
            });
          }
        }
        if (mouthField && String(mouthField.checked) !== mouthField.dataset.initial) {
          fluvialMouthEdits.push({ courseId: effectiveCourseId, checked: mouthField.checked });
        }
        if (multipleMouthField && String(multipleMouthField.checked) !== multipleMouthField.dataset.initial) {
          fluvialMouthModeEdits.push({ courseId: effectiveCourseId, multiple: multipleMouthField.checked });
        }
        if (!initiallyEnabled) {
          fluvialOperations.push({
            type: 'add',
            riverId: effectiveRiverId,
            courseId: effectiveCourseId,
            speedKnot,
            dirToDeg,
            tirantMax,
            source,
            registry,
          });
          continue;
        }
        const riverIdTouched = effectiveRiverId !== riverIdInput.dataset.initial;
        const speedTouched = Number(speedField.value) !== Number(speedField.dataset.initial);
        const directionTouched = Number(directionField.value) !== Number(directionField.dataset.initial);
        const sourceTouched = source !== sourceField?.dataset.initial;
        const tirantMaxTouched = !!tirantMaxField && tirantMaxField.value !== tirantMaxField.dataset.initial;
        if (tirantMaxTouched || courseReassigned || riverIdTouched || speedTouched || directionTouched || sourceTouched) {
          fluvialOperations.push({
            type: courseReassigned ? 'reassign' : 'update',
            originalCourseId,
            courseId: effectiveCourseId,
            riverId: effectiveRiverId,
            speedKnot: speedTouched ? speedKnot : null,
            dirToDeg: directionTouched ? dirToDeg : null,
            tirantMax: tirantMaxTouched ? tirantMax : undefined,
            source,
            registry,
          });
        }
      }

      const fluvialRelationEdits = [...document.querySelectorAll('.ocean-fluvial-relation')]
        .map(row => {
          const select = row.querySelector('[data-fluvial-relation]');
          const multicell = row.querySelector('[data-fluvial-multicell]');
          return {
            firstCourseId: String(row?.dataset.firstCourseId || ''),
            firstCellKey: String(row?.dataset.firstCellKey || ''),
            secondCourseId: String(row?.dataset.secondCourseId || ''),
            secondCellKey: String(row?.dataset.secondCellKey || ''),
            value: select?.value || '',
            multicell: multicell?.checked === true,
            touched: select?.value !== select?.dataset.initial
              || String(multicell?.checked === true) !== multicell?.dataset.initial,
          };
        })
        .filter(edit => edit.touched);

      const applyFluvialOperations = (cell) => {
        let currents = oceanFluvialCurrents(cell).map(current => oceanFluvialCurrentRecord(current));
        fluvialOperations.forEach(operation => {
          if (operation.type === 'remove') {
            currents = currents.filter(current => oceanFluvialCourseId(current) !== operation.originalCourseId);
            return;
          }
          if (operation.type === 'add') {
            currents.push({
              courseId: operation.courseId,
              ...oceanVectorFromSpeedDir(operation.speedKnot, operation.dirToDeg),
              source: operation.source,
              ...(operation.tirantMax ? { tirantMax: operation.tirantMax } : {}),
            });
            return;
          }
          const index = currents.findIndex(current => oceanFluvialCourseId(current) === operation.originalCourseId);
          if (index < 0) return;
          const current = currents[index];
          const currentSpeed = oceanCellSpeed(current);
          const currentDirection = Number.isFinite(Number(current.dirToDeg))
            ? normalizeAngle(Number(current.dirToDeg))
            : normalizeAngle(Math.atan2(Number(current.yKnot) || 0, Number(current.xKnot) || 0) * 180 / Math.PI);
          const updated = {
            ...current,
            courseId: operation.type === 'reassign' ? operation.courseId : oceanFluvialCourseId(current),
            source: operation.source,
          };
          delete updated.mouthCellKey;
          delete updated.riverId;
          if (operation.tirantMax) updated.tirantMax = operation.tirantMax;
          else if (operation.tirantMax === null) delete updated.tirantMax;
          if (operation.speedKnot !== null || operation.dirToDeg !== null) {
            Object.assign(updated, oceanVectorFromSpeedDir(
              operation.speedKnot !== null ? operation.speedKnot : currentSpeed,
              operation.dirToDeg !== null ? operation.dirToDeg : currentDirection,
            ));
          }
          currents[index] = updated;
        });
        return currents;
      };

      const applyFluvialTopology = () => {
        const grid = getOceanGrid();
        const selectedCellKey = oceanTargetKeys()[0] || null;
        const courses = oceanFluvialCourses(grid);
        const localReassignments = fluvialOperations
          .filter(operation => operation.type === 'reassign');
        const newlyCreatedLocalCourseIds = new Set(localReassignments
          .filter(operation => !courses[operation.courseId])
          .map(operation => operation.courseId));
        const courseIdRenameMap = new Map(fluvialCourseIdRenames
          .map(edit => [edit.fromCourseId, edit.toCourseId]));
        const remapCourseId = courseId => courseIdRenameMap.get(courseId) || courseId;
        const coursePresent = (courseId, cellKey) => oceanFluvialCurrents(grid.cells[cellKey])
          .some(current => oceanFluvialCourseId(current) === courseId);
        const remapCourseAtCell = (courseId, cellKey) => {
          const globallyMapped = remapCourseId(courseId);
          const localEdit = localReassignments.find(operation => (
            remapCourseId(operation.originalCourseId) === globallyMapped
            && targetKeys.includes(cellKey)
            && !coursePresent(globallyMapped, cellKey)
            && coursePresent(remapCourseId(operation.courseId), cellKey)
          ));
          return localEdit ? remapCourseId(localEdit.courseId) : globallyMapped;
        };
        let mouths = oceanFluvialMouths(grid).map(mouth => ({ ...mouth }));
        let connections = oceanFluvialConnections(grid).map(connection => ({ ...connection }));

        fluvialOperations.forEach(operation => {
          if (operation.type === 'add' || operation.type === 'reassign') {
            if (!courses[operation.courseId]) {
              const registry = cloneJSON(operation.registry);
              if (operation.type === 'reassign' && registry.terminalPolicy?.type === 'sea') {
                registry.terminalPolicy = { type: 'sea', mouthMode: 'single' };
              }
              courses[operation.courseId] = registry;
            }
          }
        });

        fluvialCourseIdRenames.forEach(edit => {
          const sourceCourse = courses[edit.fromCourseId];
          if (!sourceCourse || courses[edit.toCourseId]) return;
          courses[edit.toCourseId] = {
            ...sourceCourse,
            ...edit.registry,
          };
          delete courses[edit.fromCourseId];
          Object.entries(grid.cells).forEach(([cellKey, cell]) => {
            let touched = false;
            oceanFluvialCurrents(cell).forEach(current => {
              if (oceanFluvialCourseId(current) !== edit.fromCourseId) return;
              current.courseId = edit.toCourseId;
              delete current.riverId;
              touched = true;
            });
            if (touched) sessionEditedOceanCellKeys.add(cellKey);
          });
          mouths.forEach(mouth => {
            if (mouth.courseId === edit.fromCourseId) mouth.courseId = edit.toCourseId;
          });
          connections.forEach(connection => {
            if (connection.fromCourseId === edit.fromCourseId) connection.fromCourseId = edit.toCourseId;
            if (connection.toCourseId === edit.fromCourseId) connection.toCourseId = edit.toCourseId;
          });
        });
        const locallyAffectedCourseIds = new Set();
        localReassignments.forEach(operation => {
          const fromCourseId = remapCourseId(operation.originalCourseId);
          const toCourseId = remapCourseId(operation.courseId);
          targetKeys.forEach(cellKey => {
            // Les courants ont déjà été réécrits dans les cellules. Une
            // extrémité topologique ne suit le nouvel identifiant que si
            // l'ancien tracé a réellement disparu de cette cellule.
            if (coursePresent(fromCourseId, cellKey) || !coursePresent(toCourseId, cellKey)) return;
            mouths.forEach(mouth => {
              if (mouth.courseId === fromCourseId && mouth.cellKey === cellKey) {
                mouth.courseId = toCourseId;
              }
            });
            connections.forEach(connection => {
              if (connection.fromCourseId === fromCourseId && connection.fromCellKey === cellKey) {
                connection.fromCourseId = toCourseId;
              }
              if (connection.toCourseId === fromCourseId && connection.toCellKey === cellKey) {
                connection.toCourseId = toCourseId;
              }
            });
          });
          locallyAffectedCourseIds.add(fromCourseId);
          locallyAffectedCourseIds.add(toCourseId);
        });
        if (localReassignments.length) {
          connections = connections.filter(connection => connection.fromCourseId !== connection.toCourseId);
        }
        const terminalRegistryEdits = [
          ...fluvialRegistryEdits,
          ...fluvialCourseIdRenames.map(edit => ({
            courseId: edit.toCourseId,
            registry: edit.registry,
          })),
        ];
        terminalRegistryEdits.forEach(edit => {
          if (!courses[edit.courseId]) return;
          courses[edit.courseId] = {
            ...courses[edit.courseId],
            ...edit.registry,
          };
        });
        // Les renommages lisibles sont portés uniquement par le registre.

        terminalRegistryEdits.forEach(edit => {
          const type = edit.registry.terminalPolicy.type;
          if (type === 'sea') {
            connections = connections.filter(connection => !(connection.type === 'junction'
              && connection.fromCourseId === edit.courseId));
          } else if (type === 'junction') {
            mouths = mouths.filter(mouth => mouth.courseId !== edit.courseId);
          } else if (type === 'unresolved') {
            mouths = mouths.filter(mouth => mouth.courseId !== edit.courseId);
            connections = connections.filter(connection => !(connection.type === 'junction'
              && connection.fromCourseId === edit.courseId));
          }
        });

        fluvialMouthEdits.forEach(edit => {
          mouths = mouths.filter(mouth => !(mouth.courseId === edit.courseId && mouth.cellKey === selectedCellKey));
          if (edit.checked && selectedCellKey) {
            mouths.push({ courseId: edit.courseId, cellKey: selectedCellKey });
            courses[edit.courseId] ||= {
              watercourseId: edit.courseId,
              riverId: edit.courseId,
              branch: null,
            };
            courses[edit.courseId].terminalPolicy = {
              type: 'sea',
              mouthMode: courses[edit.courseId].terminalPolicy?.mouthMode || 'single',
            };
          }
        });
        fluvialMouthModeEdits.forEach(edit => {
          if (!courses[edit.courseId]) return;
          courses[edit.courseId].terminalPolicy = {
            type: 'sea',
            mouthMode: edit.multiple ? 'multiple' : 'single',
          };
        });

        const maritimeCourses = new Set(fluvialMouthEdits
          .filter(edit => edit.checked)
          .map(edit => edit.courseId));
        if (maritimeCourses.size) {
          connections = connections.filter(connection => !(connection.type === 'junction'
            && maritimeCourses.has(connection.fromCourseId)));
        }
        fluvialRelationEdits.forEach(edit => {
          const firstCourseId = remapCourseAtCell(edit.firstCourseId, edit.firstCellKey);
          const secondCourseId = remapCourseAtCell(edit.secondCourseId, edit.secondCellKey);
          const anchoredConnections = connections.filter(connection => {
            const direct = connection.fromCourseId === firstCourseId
              && connection.fromCellKey === edit.firstCellKey
              && connection.toCourseId === secondCourseId
              && connection.toCellKey === edit.secondCellKey;
            const reverse = connection.fromCourseId === secondCourseId
              && connection.fromCellKey === edit.secondCellKey
              && connection.toCourseId === firstCourseId
              && connection.toCellKey === edit.firstCellKey;
            return direct || reverse;
          });
          connections = connections.filter(connection => {
            const direct = connection.fromCourseId === firstCourseId
              && connection.fromCellKey === edit.firstCellKey
              && connection.toCourseId === secondCourseId
              && connection.toCellKey === edit.secondCellKey;
            const reverse = connection.fromCourseId === secondCourseId
              && connection.fromCellKey === edit.secondCellKey
              && connection.toCourseId === firstCourseId
              && connection.toCellKey === edit.firstCellKey;
            return !direct && !reverse;
          });
          if (!edit.value) return;
          const [type, direction] = edit.value.split(':');
          const [rawFromCourseId] = String(direction || '').split('>');
          const fromFirst = rawFromCourseId === edit.firstCourseId;
          const fromCourseId = fromFirst ? firstCourseId : secondCourseId;
          const toCourseId = fromFirst ? secondCourseId : firstCourseId;
          const connection = {
            type,
            fromCourseId,
            fromCellKey: fromFirst ? edit.firstCellKey : edit.secondCellKey,
            toCourseId,
            toCellKey: fromFirst ? edit.secondCellKey : edit.firstCellKey,
          };
          if (edit.multicell) {
            const compatible = candidate => candidate.type === type
              && candidate.fromCourseId === fromCourseId
              && candidate.toCourseId === toCourseId;
            const candidates = connections.filter(compatible);
            const cluster = [];
            let expanded = true;
            while (expanded) {
              expanded = false;
              candidates.forEach(candidate => {
                if (cluster.includes(candidate)) return;
                const touches = oceanFluvialConnectionAnchorsTouch(candidate, connection)
                  || cluster.some(anchor => oceanFluvialConnectionAnchorsTouch(candidate, anchor));
                if (!touches) return;
                cluster.push(candidate);
                expanded = true;
              });
            }
            const priorEventIds = anchoredConnections
              .filter(compatible)
              .map(oceanFluvialConnectionEventId)
              .filter(Boolean);
            const clusterEventIds = cluster
              .map(oceanFluvialConnectionEventId)
              .filter(Boolean);
            const eventId = priorEventIds[0]
              || clusterEventIds[0]
              || nextOceanFluvialConnectionEventId(connections);
            cluster.forEach(anchor => { anchor.eventId = eventId; });
            connection.eventId = eventId;
          } else if (type === 'fork') {
            // Sans mode multicellulaire, placer la naissance d'un bras la
            // déplace vers le nouvel ancrage.
            connections = connections.filter(candidate => !(candidate.type === 'fork'
              && candidate.fromCourseId === fromCourseId
              && candidate.toCourseId === toCourseId));
          } else if (type === 'junction') {
            // Sans mode multicellulaire, une jonction terminale conserve un
            // seul ancrage.
            connections = connections.filter(candidate => !(candidate.type === 'junction'
              && candidate.fromCourseId === fromCourseId));
          }
          connections.push(connection);
          if (type === 'junction' && courses[fromCourseId]) {
            courses[fromCourseId].terminalPolicy = { type: 'junction' };
            mouths = mouths.filter(mouth => mouth.courseId !== fromCourseId);
          }
        });

        locallyAffectedCourseIds.forEach(courseId => {
          const course = courses[courseId];
          if (!course) return;
          const mouthCount = mouths.filter(mouth => mouth.courseId === courseId).length;
          const junctionCount = connections.filter(connection => connection.type === 'junction'
            && connection.fromCourseId === courseId).length;
          if (mouthCount && !junctionCount) {
            course.terminalPolicy = {
              type: 'sea',
              mouthMode: mouthCount > 1 ? 'multiple' : 'single',
            };
          } else if (junctionCount && !mouthCount) {
            course.terminalPolicy = { type: 'junction' };
          } else if (!mouthCount && !junctionCount
            && newlyCreatedLocalCourseIds.has(courseId)
            && course.terminalPolicy?.type === 'sea') {
            course.terminalPolicy = { type: 'sea', mouthMode: 'single' };
          }
        });
        mouths = mouths.filter(mouth => coursePresent(mouth.courseId, mouth.cellKey));
        connections = connections.filter(connection => coursePresent(connection.fromCourseId, connection.fromCellKey)
          && coursePresent(connection.toCourseId, connection.toCellKey));

        grid.fluvialCourses = courses;
        grid.fluvialMouths = mouths;
        grid.fluvialConnections = connections;
        pruneOceanFluvialTopology(grid);
        if (fluvialCourseIdRenames.length || localReassignments.length) populateOceanFluvialInspectorSelect();
      };

      // Un champ n'est appliqué que s'il a réellement été modifié par
      // rapport à sa valeur d'ouverture (data-initial). Sur une sélection
      // multiple, appliquer un champ non touché homogénéiserait toutes les
      // cellules sur la valeur affichée pour la seule cellule de référence
      // — par exemple, ajouter un courant côtier à toute une bande de
      // cellules ne doit pas réécrire leur vecteur principal respectif.
      const isTouched = (input) => !!input && input.dataset.initial !== undefined
        && Number(input.value) !== Number(input.dataset.initial);
      const speedTouched = isTouched(mainSpeedInput);
      const dirTouched = isTouched(mainDirInput);
      const mainCalmTouched = !!mainCalmInput && mainCalmInput.dataset.initial !== undefined
        && String(mainCalm) !== mainCalmInput.dataset.initial;
      const hasCoastalTouched = !!hasCoastalInput && hasCoastalInput.dataset.initial !== undefined
        && String(hasCoastal) !== hasCoastalInput.dataset.initial;
      const coastalSpeedTouched = isTouched(speedInput);
      const coastalDirTouched = isTouched(dirInput);
      const natureNavTouched = !!natureNavInput && natureNavInput.dataset.initial !== undefined
        && natureNavInput.value !== natureNavInput.dataset.initial;
      const domainTouched = !!domainInput && domainInput.dataset.initial !== undefined
        && domainInput.value !== domainInput.dataset.initial;
      const fluvialTouched = fluvialOperations.length > 0;
      const fluvialTopologyTouched = fluvialMouthEdits.length > 0
        || fluvialMouthModeEdits.length > 0
        || fluvialRegistryEdits.length > 0
        || fluvialCourseIdRenames.length > 0
        || fluvialRelationEdits.length > 0
        || fluvialOperations.some(operation => operation.type === 'remove');

      if (!speedTouched && !dirTouched && !mainCalmTouched && !hasCoastalTouched && !coastalSpeedTouched && !coastalDirTouched
        && !fluvialTouched && !fluvialTopologyTouched && !natureNavTouched && !domainTouched) {
        oceanCellEditing = false;
        refresh(R.SEA_PANEL);
        return; // rien à appliquer
      }

      const targetKeys = oceanTargetKeys();
      const missingReassignedCourse = fluvialOperations
        .filter(operation => operation.type === 'reassign')
        .find(operation => targets.some(cell => (
          !oceanFluvialCurrentByCourseId(cell, operation.originalCourseId)
        )));
      if (missingReassignedCourse) {
        alert(`Le tracé « ${missingReassignedCourse.originalCourseId} » doit être présent dans toutes les cellules sélectionnées pour modifier son courseId par lot.`);
        return;
      }
      const requestedNavigationTypes = natureNavTouched
        ? natureNavInput.value.split('+').filter(Boolean)
        : null;
      if (requestedNavigationTypes && !oceanNavigationCombinationAllowed(requestedNavigationTypes)) {
        alert('Une cellule fluviale ne peut pas être simultanément de haute mer. Utiliser « Côtière + fluviale » pour une embouchure.');
        return;
      }
      const incompatibleFluvialTarget = targets.some(cell => {
        const resultingCurrents = fluvialTouched ? applyFluvialOperations(cell) : oceanFluvialCurrents(cell);
        const resultingTypes = requestedNavigationTypes || oceanNavigationTypes(cell);
        const ids = resultingCurrents.map(oceanFluvialCourseId);
        return (resultingCurrents.length && !resultingTypes.includes('fluviale'))
          || ids.some((id, index) => !id || ids.indexOf(id) !== index);
      });
      if (incompatibleFluvialTarget) {
        alert('Les courants fluviaux exigent une nature « Fluviale » et des identifiants uniques dans chaque cellule.');
        return;
      }
      pushUndo('Modifier cellule OCEAN');
      targets.forEach((cell, idx) => {
        rememberOriginalOceanCell(cell);
        let touchedSomething = false;

        if ((speedTouched || dirTouched) && !mainCalm) {
          const currentSpeed = oceanCellSpeed(cell);
          const currentDir = Number.isFinite(Number(cell.dirToDeg))
            ? normalizeAngle(Number(cell.dirToDeg))
            : normalizeAngle(Math.atan2(Number(cell.yKnot) || 0, Number(cell.xKnot) || 0) * 180 / Math.PI);
          Object.assign(cell, oceanVectorFromSpeedDir(
            speedTouched ? mainSpeed : currentSpeed,
            dirTouched ? mainDir : currentDir,
          ));
          touchedSomething = true;
        }

        if (mainCalmTouched) {
          if (mainCalm) {
            Object.assign(cell, { xKnot: 0, yKnot: 0, speedKnot: 0, dirToDeg: null });
            cell.calme = true;
            cell.calmeRenseigne = true;
          } else {
            delete cell.calmeRenseigne;
          }
          touchedSomething = true;
        } else if ((speedTouched || dirTouched) && oceanCellSpeed(cell) > 0) {
          delete cell.calme;
        }

        if (hasCoastalTouched) {
          if (hasCoastal) cell.coastal = oceanVectorFromSpeedDir(coastalSpeed, coastalDir);
          else delete cell.coastal;
          touchedSomething = true;
        } else if (hasCoastal && cell.coastal && (coastalSpeedTouched || coastalDirTouched)) {
          // Case côtière non touchée, mais vitesse/direction côtière
          // modifiées : ne s'applique qu'aux cellules qui ont déjà un
          // courant côtier — on ne force pas sa création ailleurs.
          const currentCoastalSpeed = oceanCellSpeed(cell.coastal);
          const currentCoastalDir = Number.isFinite(Number(cell.coastal.dirToDeg))
            ? normalizeAngle(Number(cell.coastal.dirToDeg))
            : normalizeAngle(Math.atan2(Number(cell.coastal.yKnot) || 0, Number(cell.coastal.xKnot) || 0) * 180 / Math.PI);
          cell.coastal = oceanVectorFromSpeedDir(
            coastalSpeedTouched ? coastalSpeed : currentCoastalSpeed,
            coastalDirTouched ? coastalDir : currentCoastalDir,
          );
          touchedSomething = true;
        }

        if (touchedSomething) {
          const clearedGeneratedCalm = mainCalmTouched && !mainCalm && oceanCellSpeed(cell) === 0
            && !(Number(cell.sources) > 0) && !(Number(cell.sourceCells) > 0);
          cell.source = clearedGeneratedCalm ? 'calm' : 'manual';
          if (targetKeys[idx]) sessionEditedOceanCellKeys.add(targetKeys[idx]);
        }

        if (fluvialTouched) {
          const updatedFluvialCurrents = applyFluvialOperations(cell);
          if (updatedFluvialCurrents.length) cell.fluvialCurrents = updatedFluvialCurrents;
          else delete cell.fluvialCurrents;
          if (targetKeys[idx]) sessionEditedOceanCellKeys.add(targetKeys[idx]);
        }

        // Nature de navigation : indépendante du vecteur de courant, ne marque
        // pas la cellule "manual" (le bouton Rétablir Copernicus ne doit pas
        // apparaître pour un simple tag de zone — voir REPRISE_74).
        if (natureNavTouched) {
          const types = natureNavInput.value.split('+').filter(Boolean);
          if (types.length === 1) {
            cell.natureNav = types[0];
            delete cell.naturesNav;
            cell.natureNavSource = 'manual';
          } else if (types.length > 1) {
            cell.naturesNav = types;
            delete cell.natureNav;
            cell.natureNavSource = 'manual';
          } else {
            delete cell.natureNav;
            delete cell.naturesNav;
            delete cell.natureNavSource;
          }
        }
        // Région technique utilisée pour filtrer et travailler par lots. Elle
        // ne détermine ni la connexité maritime ni la nature de navigation.
        if (domainTouched) {
          if (domainInput.value) cell.domain = domainInput.value;
          else delete cell.domain;
        }
      });
      if (fluvialTouched || fluvialTopologyTouched) applyFluvialTopology();
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    function restoreOceanCellCopernicus() {
      const targets = oceanEditTargets();
      if (!targets.length) return;
      pushUndo('Restaurer cellule OCEAN');
      targets.forEach(cell => {
        if (cell._copernicusOriginal) {
          Object.assign(cell, cell._copernicusOriginal);
          delete cell._copernicusOriginal;
        }
        delete cell.coastal;
        delete cell.source;
      });
      oceanTargetKeys().forEach(key => sessionEditedOceanCellKeys.add(key));
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    // Sélectionne toutes les cellules dont la vitesse principale tombe dans
    // la bande de l'égaliseur (remplace la sélection courante, comme le
    // Lasso ou un clic simple) — pour enchaîner avec Accentuer/Estomper sur
    // exactement le courant isolé visuellement.
    function oceanSelectByEqBand() {
      const grid = getOceanGrid();
      if (!grid?.cells) return;
      const matches = Object.entries(grid.cells)
        .filter(([, cell]) => Math.abs(oceanCellSpeed(cell) - oceanEqTargetSpeed) <= oceanEqBandwidth)
        .map(([key]) => key);
      selectedOceanCellKeys = new Set(matches);
      selectedSeaCellKey = matches[0] || null;
      oceanCellEditing = false;
      refresh(R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    // Nudge précis des curseurs de l'égaliseur — un curseur seul ne permet
    // pas d'atteindre une valeur exacte sous 1 nd (zone d'intérêt typique).
    function oceanNudgeEqValue(which, delta) {
      if (which === 'target') {
        oceanEqTargetSpeed = Math.max(0, Math.min(oceanSpeedColorCap, Math.round((oceanEqTargetSpeed + delta) * 100) / 100));
      } else {
        oceanEqBandwidth = Math.max(0.01, Math.min(2, Math.round((oceanEqBandwidth + delta) * 100) / 100));
      }
      refresh(R.TOOLS | (oceanEqActive ? R.OCEAN_HEX_GRID : 0));
    }

    function handleOceanCellAction(action) {
      // ANÉMOLOGIE : ni copier-coller ni suppression de cellules, ni réglages des courants.
      if (ctx.isVent && !['edit', 'cancel', 'apply', 'vent-effacer', 'clear-selection'].includes(action)) return;
      if (action === 'edit') setOceanCellEditing(true);
      else if (action === 'cancel') setOceanCellEditing(false);
      else if (action === 'apply') (ctx.isVent ? applyVentCellEdit : applyOceanCellEdit)();
      else if (action === 'vent-effacer') effacerVentCellules();
      else if (action === 'restore') restoreOceanCellCopernicus();
      else if (action === 'copy') copyOceanCells();
      else if (action === 'paste') pasteOceanCells();
      else if (action === 'delete') deleteOceanCells();
      else if (action === 'eq-toggle') {
        oceanEqActive = !oceanEqActive;
        refresh(R.TOOLS | R.OCEAN_HEX_GRID);
      }
      else if (action === 'eq-select') oceanSelectByEqBand();
      else if (action === 'eq-target-minus') oceanNudgeEqValue('target', -0.01);
      else if (action === 'eq-target-plus') oceanNudgeEqValue('target', 0.01);
      else if (action === 'eq-band-minus') oceanNudgeEqValue('bandwidth', -0.01);
      else if (action === 'eq-band-plus') oceanNudgeEqValue('bandwidth', 0.01);
      else if (action === 'clear-selection') {
        selectedOceanCellKeys.clear();
        oceanCellEditing = false;
        refresh(R.OCEAN_SELECTION | R.SEA_PANEL);
      }
    }

    function cloneOceanCellForClipboard(cell) {
      return oceanCellTransferData(cell);
    }

    function copyOceanCells() {
      const entries = oceanCopyEntries();
      if (!entries.length) return;
      const referenceKey = selectedSeaCellKey && entries.some(([key]) => key === selectedSeaCellKey)
        ? selectedSeaCellKey
        : entries[0][0];
      oceanCellClipboard = entries.map(([key, cell]) => ({
        key,
        offset: oceanRelativeOffset(key, referenceKey),
        cell: cloneOceanCellForClipboard(cell),
      }));
      // Partagé via localStorage : permet de copier depuis une grille chargée dans
      // un autre onglet (comparaison de checkpoints) et coller ici.
      try {
        localStorage.setItem('pn-ocean-clipboard', JSON.stringify({
          savedAt: Date.now(),
          source: customOceanGridLabel || 'js/ocean-hex-grid.js',
          referenceKey,
          entries: oceanCellClipboard,
        }));
      } catch (err) {
        console.warn('Presse-papiers OCÉANOGRAPHIE : échec localStorage', err);
      }
      updateOceanClipboardStatus();
      updateInfosMersOceanPanel();
    }

    function readOceanClipboardShared() {
      try {
        const raw = localStorage.getItem('pn-ocean-clipboard');
        if (!raw) return null;
        const parsed = JSON.parse(raw);
        return Array.isArray(parsed?.entries) ? parsed : null;
      } catch (err) {
        console.warn('Presse-papiers OCÉANOGRAPHIE : lecture invalide', err);
        return null;
      }
    }

    function hasOceanClipboard() {
      return !!(oceanCellClipboard?.length || readOceanClipboardShared()?.entries?.length);
    }

    function updateOceanClipboardStatus() {
      const el = document.getElementById('ocean-clipboard-status');
      if (!el) return;
      const shared = readOceanClipboardShared();
      if (!shared?.entries?.length) {
        el.innerHTML = '<span>Presse-papiers :</span> vide';
        updateOceanToolbarActionState();
        return;
      }
      const age = Math.max(0, Math.round((Date.now() - (shared.savedAt || 0)) / 1000));
      const ageLabel = age < 60 ? `${age}s` : `${Math.round(age / 60)}min`;
      el.innerHTML = `<span>Presse-papiers :</span> ${shared.entries.length} cellule(s) — depuis ${escapeHtmlText(shared.source || '?')} (${ageLabel})`;
      updateOceanToolbarActionState();
    }

    function cloneOceanCellForPasteTarget(key, source) {
      const grid = getOceanGrid();
      const existing = grid.cells[key] || null;
      const pasted = cloneJSON(oceanCellTransferData(source));
      Object.assign(pasted, oceanCellGeometryForKey(key));
      pasted.source = 'manual';
      pasted.domain = existing?.domain || inferOceanCellDomain(key);
      if (!oceanNavigationTypes(existing).includes('fluviale')) delete pasted.fluvialCurrents;
      return pasted;
    }

    function pasteOceanBlockFromAnchor(anchorKey, clipboard) {
      const grid = getOceanGrid();
      const pastedKeys = [];
      clipboard.forEach(entry => {
        const key = entry?.offset ? oceanKeyAtRelativeOffset(anchorKey, entry.offset) : anchorKey;
        const source = entry?.cell;
        if (!key || !source) return;
        grid.cells[key] = cloneOceanCellForPasteTarget(key, source);
        sessionEditedOceanCellKeys.add(key);
        pastedKeys.push(key);
      });
      return pastedKeys;
    }

    function pasteOceanCells() {
      const shared = readOceanClipboardShared();
      const clipboard = shared?.entries?.length ? shared.entries : oceanCellClipboard;
      if (!clipboard?.length) return;
      const grid = getOceanGrid();
      if (!grid?.cells) return;
      const keys = oceanTargetKeys({ includeMissing: true });
      if (!keys.length) return;
      pushUndo('Coller cellules OCEAN');
      if (keys.length === 1 && clipboard.length > 1 && clipboard.some(entry => entry?.offset)) {
        const pastedKeys = pasteOceanBlockFromAnchor(keys[0], clipboard);
        pruneOceanFluvialTopology(grid);
        selectedOceanCellKeys = new Set(pastedKeys);
        selectedSeaCellKey = keys[0];
        oceanCellEditing = false;
        refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
        return;
      }
      keys.forEach((key, idx) => {
        const source = clipboard[idx % clipboard.length]?.cell;
        if (!source) return;
        grid.cells[key] = cloneOceanCellForPasteTarget(key, source);
        sessionEditedOceanCellKeys.add(key);
      });
      pruneOceanFluvialTopology(grid);
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    function deleteOceanCells() {
      const grid = getOceanGrid();
      if (!grid?.cells) return;
      const keys = oceanTargetKeys();
      if (!keys.length) return;
      if (!confirm(`Supprimer ${keys.length} cellule(s) OCEAN de la grille ?`)) return;
      pushUndo('Supprimer cellules OCEAN');
      keys.forEach(key => delete grid.cells[key]);
      pruneOceanFluvialTopology(grid);
      keys.forEach(key => sessionEditedOceanCellKeys.delete(key));
      selectedOceanCellKeys = new Set([...selectedOceanCellKeys].filter(key => grid.cells[key]));
      if (selectedSeaCellKey && !grid.cells[selectedSeaCellKey]) selectedSeaCellKey = null;
      oceanCellEditing = false;
      refresh(R.OCEAN_HEX_GRID | R.OCEAN_SELECTION | R.SEA_PANEL);
    }

    function normalizeAngle(deg) {
      return ((deg % 360) + 360) % 360;
    }
