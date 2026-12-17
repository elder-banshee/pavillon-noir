# Convention des géométries du réseau fluvial

Décision de Ronan du 15 décembre 2026. Cette convention remplace les anciennes règles qui excluaient les surfaces du réseau et imposaient exclusivement des connexions déclarées.

## Types et identité

- Sans attribut `data-navigation-geometry` : géométrie **axe**, suivant un tracé linéaire. Ne pas ajouter cet attribut à tous les axes existants.
- `data-navigation-geometry="surface"` : chemin de navigation à calculer dans un polygone. Les contours ne sont pas eux-mêmes des trajectoires axiales.
- `id` identifie un objet SVG, unique dans le document.
- `data-course-id` identifie un cours ou un bras. Plusieurs objets, axes et surfaces, peuvent partager ce courseId pour des portions distinctes. Les bras distincts gardent des courseId distincts. Aucune continuité ne découle du seul partage d'identité.

## Espace praticable et connexions

L'espace utilisable d'une surface est **l'intersection de son polygone et du masque navigable existant**. Conserver les composantes séparées et les trous : aucune liaison à travers une île, un obstacle, une rive ou une exclusion. Le masque porte exclusivement rives, îles et obstacles ; ne pas créer un deuxième catalogue d'obstacles dans le SVG fluvial.

Connexions déclarées préférées ; inférence permise par contact géométrique réel entre axes ou avec l'espace navigable d'une surface. Le contact avec une simple enveloppe, hors masque, ne démontre pas un passage. Ne pas confondre proximité, partage de courseId, partage de cellule OCEAN et contact. La tolérance numérique éventuelle reste à définir à l'import, sans raccorder silencieusement des tracés éloignés.

Les connexions et le sens des bras doivent respecter les décisions utilisateur. Yayrepo, Boccades/B, Trigu et les deux bras Colorado sont des bras sortants du delta, pas des affluents s'y jetant. Le seul attribut de surface ne crée pas de connexion particulière de ces bras au polygone.

### Interfaces entre surfaces

| Contact | Géométrie de connexion |
| --- | --- |
| Axe–axe | Point d'intersection |
| Axe–surface | Point d'entrée/sortie de l'axe |
| Surface–surface | Interface navigable : portion de frontière commune ou zone de recouvrement |

Une connexion surface–surface n'est jamais réduite par convention à un point unique. Lorsque les surfaces se touchent, conserver la portion de frontière commune ; lorsqu'elles se chevauchent, conserver la zone de recouvrement. Dans les deux cas, ne retenir que la partie située dans le masque navigable et préserver ses éventuelles composantes séparées.

Tout point de cette interface peut être franchi. Le calculateur choisit le passage adapté au trajet, en tenant compte des obstacles et des conditions portées par les cellules OCEAN. Aucun rabattement imposé vers un centre, un point représentatif ou une médiane. Le graphe conserve la relation de communication, tandis que la géométrie de la connexion reste une ligne ou une surface. Un échantillonnage numérique est permis pour le calcul, sans transformer un échantillon unique en passage obligatoire.

Un contact ponctuel entre polygones ne crée aucun passage surfacique : une ouverture réellement praticable doit exister dans le masque. Une frontière commune peut être une interface valide ; elle ne doit pas être rejetée au seul motif qu'elle est une ligne d'aire nulle. Il faut distinguer cette ouverture de longueur non nulle d'un simple contact en un sommet, et vérifier que le masque permet effectivement de passer d'un côté à l'autre.

Exemple : **Lac Nicaragua ⇄ surface San Juan/Colorado ⇄ mer des Caraïbes**. Les deux interfaces sont franchissables sur toute leur étendue navigable, puis la route circule dans chaque surface. Cet exemple définit le comportement attendu ; il n'atteste pas que l'ensemble de ces surfaces et interfaces est déjà importé ou routable.

## Courants et workflow

Les cellules OCEAN portent vitesses et directions des courants. Les géométries SVG définissent les passages ; elles ne transmettent pas de courant d'un objet ou d'un cours à l'autre. Le calcul du courant reste lié à la cellule parcourue.

Dans Illustrator, Ronan nomme les objets et précise leur rôle. Lors de l'intégration, maintenir les métadonnées dans le SVG principal, conserver ses IDs stables et son masque exact, et préserver l'export utilisateur. Les conflits avec les anciennes cellules se règlent ultérieurement : le nouveau dessin validé est prioritaire.

## Premier cas et état d'implémentation

Le polygone `r-colorado-main` porte désormais :

```xml
data-course-id="r-colorado-main"
data-navigation-geometry="surface"
```

Ses points restent inchangés. Les quinze objets `r-colorado--island-*` sont supprimés comme redondants ; toute correction d'obstacle devra porter sur le masque lui-même. Les deux bras Colorado restent des axes avec leurs propres courseId, sans attribut surface.

**Navigation surfacique non opérationnelle à ce stade.** Le SVG est une source de travail hors runtime. Aucun importeur de ce réseau ni prise en charge de ces métadonnées dans `js/navigation-jaillot.js` n'a été identifié dans la recherche ciblée de cette session.

Travail ultérieur d'import et de routage :

1. Lire axes et surfaces (polygones et éventuels paths fermés), appliquer les transformations, valider le type ; regrouper par courseId sans fusionner les objets ni leurs composantes.
2. Construire l'intersection exacte des surfaces avec le masque courant, garder les trous et composantes, diagnostiquer les surfaces vides et passages coupés.
3. Construire les contacts réels et connexions déclarées, avec sens explicite ; ne jamais connecter par cellule seule. Conserver les interfaces surface–surface comme lignes ou surfaces, découpées par le masque ; exclure les contacts ponctuels et ouvertures bloquées.
4. Router les portions axiales le long des axes et les portions surfaciques dans l'espace praticable, en contournant les obstacles ; choisir le point de franchissement sur toute l'interface navigable selon le trajet et les conditions OCEAN. L'échantillonnage éventuel ne doit pas imposer un centre ou une médiane. Échantillonner le courant dans les cellules OCEAN traversées.
5. Vérifier les trajets axe–surface–axe, les bras sortants, les îles, les composantes disjointes, les objets de même courseId sans contact et les surfaces vides. Tester les interfaces par frontière commune et recouvrement, les contacts ponctuels refusés, les interfaces coupées par des obstacles et des trajets dont le meilleur franchissement se situe à des endroits différents. Un ajout d'attribut ne prouve aucun de ces comportements.

La réconciliation des cellules et du registre Zone-Editor reste un chantier distinct et différé.

## Surfaces lacustres validées

| ID SVG | Libellé Illustrator | courseId |
| --- | --- | --- |
| lago-de-izabal | Lago de Izabal | r-dulce-main |
| el-golfete | El Golfete | r-dulce-main |
| lac-amuitan | Lac Amuitan | r-michataya-main |

Ces trois objets portent `data-navigation-geometry="surface"`. Les portions axiales du principal gardent le même courseId ; les affluents distincts conservent leurs identités. Géométries conservées ; les références des axes et des repères lacustres sont mises à jour vers les nouveaux IDs. Les quatre repères entrée/sortie du Dulce restent des contacts axe–surface, sans imposer un centre de traversée des lacs. Identité commune ne remplace ni contact réel ni interface navigable. La navigation dans ces surfaces reste à implémenter.

## Domaine lacustre fourni par le masque

Pour le lac Nicaragua, un nouveau dessin des rives dans le SVG n’est pas obligatoire. Le futur import pourra référencer une sélection explicite du domaine lacustre dans le masque existant, avec son identité `lac-nicaragua-main`, ses composantes, obstacles et interfaces. Le masque seul définit la praticabilité, mais ne désigne pas automatiquement le domaine sémantique du lac : le complément des terres inclut aussi la mer et les autres passages. La méthode de sélection et les interfaces restent à implémenter et à vérifier. Aucun nouveau polygone ni attribut de référence non spécifié n’est ajouté au SVG à ce stade.

## Polygones lacustres ajoutés le 16 décembre 2026

L’utilisateur a fourni les polygones `lac-nicaragua-main` et `lac-maracaibo-main`, désormais intégrés avec le même `data-course-id` que leur ID et `data-navigation-geometry="surface"`. Le domaine Nicaragua n’est donc plus en attente de sélection : il est explicitement délimité par ce polygone. Après intersection avec le masque navigable, Nicaragua et San Juan/Colorado partagent une frontière linéaire de 27,294688 px, sans imposer de point de franchissement fixe. Les anciens propos sur une sélection sans nouveau dessin restent une possibilité générale, pas une tâche encore requise pour ce lac. La navigation surfacique reste à implémenter dans l’import et le routage.


## Déclarations ponctuelles vérifiées du 17 décembre 2026

Les raccords axe–axe et axe–surface inspectés peuvent être stockés sur l’axe avec le préfixe `data-start-connection-` ou `data-end-connection-` : `course` identifie le cours cible, `object` l’objet SVG précis, `point` ses coordonnées x,y, `gap-px` l’écart exact avec l’extrémité de l’axe, `tolerance-px` la limite locale contrôlée, `status="declaree-verifiee"`, `reviewed` la date, `method` le mode de vérification. Pour une cible axiale, `target-segment` (indice de segment à partir de zéro) et `target-t` (paramètre local entre 0 et 1) permettent de revalider la projection sur la courbe exacte.

Ces déclarations explicitent les raccords inspectés sans modifier les courbes. La tolérance est locale à chaque déclaration, généralement 0,5 px ; deux raccords examinés séparément sont limités à 1 px (Marateka D → Marateka B, décision utilisateur, et Bariquicometo → Orénoque, revue de la confluence dessinée). Ne jamais utiliser ces valeurs comme un rayon global de connexion automatique. Si une géométrie change, revalider les coordonnées, le paramètre et l’écart avant de conserver le statut vérifié. Elles ne prouvent pas à elles seules un passage opérationnel : l’import doit les lire, vérifier les objets et le masque, puis construire la connexion.

Les champs ponctuels décrivent uniquement des contacts d’axes. Les interfaces surface–surface restent des lignes ou des zones navigables, jamais un point fixe. Pánuco B peut déclarer une entrée dans B1 et une sortie dans B2 portant le même courseId : seuls les contacts réels avec ces objets précis établissent les passages.

Décisions utilisateur : Marateka D de Copanama vers Marateka B ; Costaricha débouche dans San Juan/Colorado ; Pánuco B de B1 au sud vers B2 au nord. Aucun courant n’est transmis d’un objet à l’autre par ces relations : les cellules OCEAN restent la source des courants.


## Identifiants harmonisés — 17 décembre 2026

La convention d’identité est désormais appliquée à tout le SVG : courseId toponymique ASCII à tirets, sans `-main`, suffixes de bras distincts préservés. Un objet graphique est nommé `<courseId>--axe` ou `<courseId>--surface`, avec un suffixe descriptif lorsque plusieurs portions de même rôle partagent une identité. Exemples actuels : `colorado--surface`, `dulce--surface-izabal`, `dulce--surface-el-golfete`, `dulce--axe-izabal-golfete`, `michataya--surface-amuitan`, `laguna-termina--surface`. Les noms historiques lisibles sont conservés dans les métadonnées et étiquettes. `data-branch="main"` reste un rôle valide.

Les exemples plus anciens de ce document restent compréhensibles via le manifeste de migration ; ils ne constituent pas une obligation de rétablir les anciennes clés. `data-watercourse-id`, les champs de provenance et `data-registry-target-course-id` restent historiques. Les références actives de connexions et de portions sont toutes harmonisées.

Dossier de liaison : `Accessoires site pavillon noir/Sources SVG/Reference-fluviale-2026-12-14/Audit-OCEAN/Harmonisation/RAPPORT-TRANSMISSION-CLAUDE.md`, CSV distincts pour les courseId et les objets, manifeste JSON avant/après. La table `correspondance-courseids-svg-ocean.json` compose les anciens identifiants directement vers les nouvelles identités ; la répartition Tabasco/Usumacinta reste une exception par objet/cellule.

Aucune migration OCEAN/index appliquée. **La navigation surfacique reste à implémenter dans l’import et le routage.**


## Mise à jour de watercourseId et du registre — après migration de l’index

La décision du 17 décembre qui suit l’harmonisation remplace la conservation provisoire des anciens `data-watercourse-id` : les 213 cours/bras utilisent désormais la table exhaustive `familles-watercourse-id.json` (167 familles), répercutée dans le SVG et le registre. Les bras recensés partagent leur radical ; les affluents numérotés de Dulce et du lac Nicaragua restent chacun une famille indépendante. Les deux bras Colorado appartiennent à colorado. Partager une famille ne fusionne ni courseId, ni objets, ni géométries, ni interfaces.

Les champs de provenance et `data-registry-target-course-id` anciens restent historiques et ne constituent pas des clés actives du nouveau registre. Les noms d’affichage viennent du SVG. Le registre conserve son champ `riverId` comme nom ; les 1594 courants n’ont plus ce champ et référencent seulement `courseId`.

Le registre est en version 3 avec 213 identités canoniques et une entrée transitoire tabasco-r-main (vingt courants non répartis). Cette exception ne doit pas être aliasée globalement vers tabasco, ni présentée comme un cours supplémentaire. Les ancrages et conditions physiques restent hérités jusqu’à la réconciliation géographique. Détails : `Audit-OCEAN/Migration-index/MIGRATION-INDEX.md`.

La navigation surfacique reste à implémenter dans l’import et le routage.
