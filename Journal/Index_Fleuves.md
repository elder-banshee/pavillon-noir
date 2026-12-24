# Index des cours d'eau de la carte

*Annexe du [Guide du Pilote Automatique](Guide_Utilisateur_Navigation.md), § 1.5. Généré par
`tools/fleuves/generer-index.js` : ne pas corriger ici. Les noms modernes se corrigent dans
`tools/fleuves/noms-modernes.json`, les tracés dans le SVG de référence.*

**172 fleuves, 216 cours ou bras, 245 objets dessinés.** Les bras suivent leur cours principal.

## Lire le tableau

- **Identifiant** : le `courseId`, commun au SVG, à la grille et au Pilote.
- **Nom courant** : celui qu'emploie le projet.
- **Sur Jaillot** : l'étiquette relevée sur la carte de 1708. « Sans nom » : le cours y est dessiné sans
  étiquette. « — » : non relevé, le cours ayant été ajouté ou séparé d'un autre après l'inventaire.
- **Nom moderne** : « idem » quand c'est le nom courant, aux accents près. **(?)** : identification
  plausible ; **(??)** : simple piste ; sans marque : quasi certaine d'après les recherches de juillet
  2026 ; **✓** : retenue par Ronan en décembre 2026, elle prime sur juillet. « — » : pas encore recherché.
  Il vaut pour le fleuve entier : un bras peut porter un autre nom.
- **Origine** et **Fin** : coordonnées x, y en pixels de la carte (8500 × 5320), dans le sens du
  courant. L'origine est le début du tracé, pas forcément la source réelle ; la fin est l'embouchure ou
  la confluence.
- **Objets** : tracés du SVG, axes (lignes) et surfaces (lacs, baies, estuaires).

## Tableau

| Identifiant | Nom courant | Sur Jaillot | Nom moderne | Origine | Fin | Se jette dans | Objets |
|---|---|---|---|---|---|---|---|
| `almaria` | Almaria | Almaria | Système Misantla / Colipa (?) | 1099, 2373 | 1161, 2375 | mer | 1 axe |
| `amachara` | Río Amachara | — | Río Amacuro | 7682, 4334 | 7664, 4303 | Orénoque (`orenoque`) | 1 axe |
| `amacuro` | Río Amacuro | R. Amacuro | Río Barima | 7699, 4387 | 7746, 4313 | mer | 1 axe |
| `arba-de-canaveral` | Arba de Canaveral | Arba de Canaveral | pas un fleuve réel | 3891, 1181 | 3967, 1221 | mer | 1 axe |
| `ashley` | Ashley River | sans nom | idem | 4361, 455 | 4389, 478 | Baie de Charleston (`charleston-harbor`) | 1 axe |
| `atoyac` | Río Atoyac | Atoyac R. | Río Balsas (cours inférieur) ✓ | 760, 2505 | 568, 2681 | Baie de Zacatula (`zacatula-harbor`) | 1 axe |
| `auyamas` | Río Auyamas | Auyamas | Quebrada La Ahuyamala / Río Torbes | 5704, 4426 | 5430, 4505 | Río Cesar Pompatao (`cesar-pompatao`) | 1 axe |
| `auzuelos` | Río Auzuelos | R. Auzuelos | Río Pacuare | 3450, 4101 | 3477, 4051 | mer | 1 axe |
| `baie-de-san-miguel` | Golfe de San Miguel | Golfe de St Michael | idem ✓ | plan d'eau, centre 4214, 4623 | — | mer | 1 surface |
| `balsas` | Río Balsas | Gold Riv. and Mines | idem (ou Río Tucutí) ✓ | 4304, 4674 | 4232, 4640 | mer | 1 axe |
| `barania` | Río Barania | Barania R. | Cuautitlán–Tula (Desagüe de Huehuetoca) | 739, 1813 | 185, 1953 | hors de la carte | 1 axe |
| `barania-b` | Río Barania | Barania R. | Cuautitlán–Tula (Desagüe de Huehuetoca) | 702, 2133 | 616, 2103 | Río Barania (`barania`) | 1 axe |
| `barania-c` | Río Barania | Barania R. | Cuautitlán–Tula (Desagüe de Huehuetoca) | 611, 2191 | 642, 2121 | Río Barania (`barania-b`) | 1 axe |
| `bariquicometo` | Río Bariquicometo | Bariquicometo R. | Río Turbio (puis Cojedes, Portuguesa et Apure) | 6198, 4444 | 7115, 4894 | Orénoque (`orenoque`) | 1 axe + 1 surface |
| `bariquicometo-b` | Río Bariquicometo | Bariquicometo R. | Río Turbio (puis Cojedes, Portuguesa et Apure) | 6176, 4583 | 6319, 4550 | Río Bariquicometo (`bariquicometo`) | 1 axe |
| `bariquicometo-c` | Río Bariquicometo | Bariquicometo R. | Río Turbio (puis Cojedes, Portuguesa et Apure) | 6846, 5028 | 7032, 4920 | Río Bariquicometo (`bariquicometo`) | 1 axe |
| `belem` | Río Belem | R. Belem | Río Calovébora (?) | 3712, 4279 | 3719, 4227 | mer | 1 axe |
| `belle-riviere` | Belle Rivière | Ochio ou Belle Rivière | Ohio River | 1960, 398 | 1254, 365 | Mississippi (`mississippi`) | 1 axe |
| `belle-riviere-b` | Belle Rivière | Ochio ou Belle Rivière | Ohio River | 1535, 489 | 1153, 473 | Mississippi (`mississippi`) | 1 axe |
| `berbice` | Berbice | R. Berbice | idem | 7906, 4892 | 7980, 4610 | mer | 1 axe |
| `boca-nueva` | Río Boca Nueva | sans nom | idem (??) | 1817, 3146 | 1856, 3195 | Río Dulce (`dulce`) | 1 axe |
| `bocay` | Río Bocay | sans nom | idem (?) | 2979, 3787 | 3180, 3673 | Río Segovia (`segovia`) | 1 axe |
| `boccades` | Río Boccades | Boccades R. | non identifié | 3310, 3909 | 3431, 3836 | mer | 1 axe |
| `boccades-b` | Río Boccades | Boccades R. | non identifié | 3336, 3905 | 3359, 3848 | Río Boccades (`boccades`) | 1 axe |
| `brave-river` | Brave River | North ou Brave Riv. | Río Bravo ✓ | 236, 563 | 1165, 1678 | mer | 1 axe |
| `buchia` | Río Buchia | R. Buchia | Río Ranchería | 5565, 4039 | 5490, 3904 | mer | 1 axe |
| `buria-o-de-san-pedro` | Buria o de San Pedro | Buria o de San Pedro | Río Buría (ou Río Nirgua) | 6335, 4386 | 6543, 4624 | Río Bariquicometo (`bariquicometo`) | 1 axe |
| `cahabon` | Río Cahabón | sans nom | idem ✓ | 1887, 3125 | 1934, 3217 | Río Dulce (`dulce`) | 1 axe |
| `caimito` | Río Caimito | sans nom | idem (?) | 3888, 4385 | 3994, 4390 | mer | 1 axe |
| `candelaria` | Río Candelaria | — | idem ✓ | 2108, 2938 | 2100, 2895 | Laguna Termina (`laguna-termina`) | 1 axe |
| `cano-bariquen` | Caño Bariquen | — | idem ✓ | 7067, 4184 (sort de : Río Ovarabiche) | 7182, 4108 | mer | 1 axe |
| `capuri` | Río Capuri | Capuri River | Río Apurito | 6907, 4914 (sort de : Río Bariquicometo) | 7131, 4649 | Orénoque (`orenoque`) | 1 axe |
| `caranaco` | Río Caranaco | R. Caranaco | Río Sixaola (?) | 3544, 4127 | 3565, 4097 | mer | 1 axe |
| `carrizal` | Río Carrizal | sans nom | idem | 1598, 2881 | 1622, 2838 | mer | 1 axe |
| `catatumbo` | Río Catatumbo | sans nom | idem (ou Río Escalante) (?) | 5809, 4351 | 5947, 4233 | Lac Maracaibo (`lac-maracaibo`) | 1 axe |
| `caturi-voari` | Río Caturi Voari | Caturi Voari River | Río Espino | 6864, 4622 | 7119, 4592 | Orénoque (`orenoque`) | 1 axe |
| `cempel` | Río Cempel | Cempel R. | Río La Antigua (Huitzilapan) | 920, 2586 | 1176, 2572 | mer | 1 axe |
| `cenu` | Río Cenu | Cenu | Río Sinú | 4743, 4314 | 4677, 4207 | mer | 1 axe |
| `cesar-pompatao` | Río Cesar Pompatao | Cesar Pompatao | Río Cesar | 5302, 4102 | 5067, 4560 | Río Grande de la Madalena (`grande-de-la-madalena`) | 1 axe |
| `cesar-pompatao-b` | Río Cesar Pompatao | Cesar Pompatao | Río Cesar | 5506, 4129 | 5381, 4197 | Río Cesar Pompatao (`cesar-pompatao`) | 1 axe |
| `chagre` | Río Chagre | Chagre R. | Río Chagres | 4105, 4310 | 3882, 4250 | mer | 1 axe |
| `chagre-b` | Río Chagre | Chagre R. | Río Chagres | 4038, 4223 | 4008, 4317 | Río Chagre (`chagre`) | 1 axe |
| `chagre-c` | Río Chagre | Chagre R. | Río Chagres | 4060, 4271 | 4002, 4294 | Río Chagre (`chagre-b`) | 1 axe |
| `charleston-harbor` | Baie de Charleston | — | idem ✓ | plan d'eau, centre 4410, 475 | — | mer | 1 surface |
| `chepo` | Río Chepo | Cheapo R. | Río Bayano (ou Río Chepo) | 4292, 4346 | 4077, 4368 | mer | 1 axe |
| `chepo-b` | Río Chepo | Cheapo R. | Río Bayano (ou Río Chepo) | 4218, 4363 | 4147, 4288 | Río Chepo (`chepo`) | 1 axe |
| `chequapeque` | Chequapeque | Chequapeque | non identifié | 1881, 2934 | 1870, 2860 | mer | 1 axe |
| `chiriqui` | Río Chiriquí | sans nom | idem | 3386, 4358 | 3445, 4421 | mer | 1 axe |
| `chiriqui-viejo` | Río Chiriquí Viejo | sans nom | idem | 3365, 4383 | 3403, 4424 | mer | 1 axe |
| `chucunaque` | Río Chucunaque | S. Maria River | idem ✓ | 4369, 4453 | 4313, 4599 | Río Tuira (`tuira`) | 1 axe |
| `cihuatlan` | Río Cihuatlán | sans nom | idem (ou Río Marabasco) | 299, 2378 | 249, 2536 | mer | 1 axe |
| `commewijne` | Commewijne | — | idem | 8361, 4641 (sort de : Marrawini) | 8239, 4600 | Suriname (`suriname`) | 1 axe + 1 surface |
| `congo` | Río Congo | Congo R. | idem | 4256, 4481 | 4206, 4600 | mer | 1 axe |
| `cooper` | Cooper River | sans nom | idem | 4389, 399 | 4417, 450 | Baie de Charleston (`charleston-harbor`) | 1 axe |
| `copanama` | Copanama | R. Copanama | Coppename (??) | 8153, 4773 | 8130, 4585 | mer | 1 axe |
| `copanama-b` | Copanama | R. Copanama | Coppename (??) | 8151, 4745 | 8105, 4745 | Marateka (`marateka-b`) | 1 axe |
| `coqueto` | Río Coqueto | R. Coqueto | Río Coclé del Norte (?) | 3743, 4279 | 3870, 4247 | mer | 1 axe |
| `coqueto-b` | Río Coqueto | R. Coqueto | Río Coclé del Norte (?) | 3740, 4332 | 3805, 4290 | Río Coqueto (`coqueto`) | 1 axe |
| `corobana` | Río Corobana | — | Río Imataca | 7557, 4488 | 7537, 4396 | Orénoque (`orenoque`) | 1 axe |
| `corretine` | Corentyne | R. Corretine | Corantijn / Courantyne | 8026, 4964 | 7998, 4749 | mer | 1 axe + 1 surface |
| `corretine-b` | Corentyne | R. Corretine | Corantijn / Courantyne | 7936, 4881 | 7995, 4806 | Corentyne (`corretine`) | 1 axe |
| `corretine-c` | Corentyne | R. Corretine | Corantijn / Courantyne | 8096, 4908 | 8010, 4847 | Corentyne (`corretine`) | 1 axe |
| `coyrama` | Río Coyrama | Coyrama R. | pas un fleuve réel | 7412, 4599 | 7383, 4350 | Orénoque (`orenoque`) | 1 axe |
| `coyrama-b` | Río Coyrama | Coyrama R. | pas un fleuve réel | 7439, 4555 | 7403, 4497 | Río Coyrama (`coyrama`) | 1 axe |
| `coyuquilla` | Río Coyuquilla | sans nom | idem (ou Río Petatlán) (?) | 787, 2571 | 711, 2839 | mer | 1 axe |
| `cupatitzio` | Río Cupatitzio | sans nom | idem (?) | 560, 2309 | 560, 2677 | Baie de Zacatula (`zacatula-harbor`) | 1 axe |
| `cuyutlan` | Río de Cuyutlán | sans nom | Exutoire de la Laguna de Cuyutlán (?) | 317, 2512 | 302, 2562 | mer | 1 axe |
| `david` | Río David | sans nom | idem (?) | 3577, 4340 | 3524, 4390 | mer | 1 axe |
| `de-aluerado` | Río de Aluerado | Rio de Aluerado | Río Papaloapan | 1352, 2877 | 1401, 2721 | mer | 1 axe |
| `de-carare` | Río de Carare | Rio de Carare | idem | 5558, 5019 | 5095, 4721 | Río Grande de la Madalena (`grande-de-la-madalena`) | 1 axe |
| `de-carare-b` | Río de Carare | Rio de Carare | idem | 5416, 5014 | 5413, 4821 | Río de Carare (`de-carare`) | 1 axe |
| `de-costaricha` | Río de Costaricha | R. de Costaricha | Río Frío | 3238, 4159 | 3238, 4012 | Río Nicaragua (`nicaragua`) | 1 axe |
| `de-los-redes` | Río de los Redes | Rio de los Redes | Río Caimán Nuevo (?) | 4564, 4569 | 4484, 4567 | mer | 1 axe |
| `de-los-yopes` | Río de los Yopes | R de los Yopes | non identifié | 793, 2358 | 857, 3013 | mer | 1 axe |
| `de-medelin` | Río de Medelin | R. de Medelin | Río Jamapa | 1176, 2736 | 1295, 2676 | mer | 1 axe |
| `de-vera-cruz` | Río de Vera Cruz | R. de Vera Cruz | non identifié | 1057, 2716 | 1189, 2634 | mer | 1 axe |
| `del-canaveral` | Río del Canaveral | Rio del Canaveral | Choctawhatchee River | 2300, 433 | 2524, 769 | mer | 1 axe |
| `del-spirito-sancto` | Río del Spirito Sancto | Rio del Spirito Sancto | Tampa Bay (baie, prise pour un fleuve) (?) | 3584, 383 | 3498, 817 | mer | 1 axe + 1 surface |
| `dulce` | Río Dulce | R. Dulce | idem ; Río Polochic en amont du lac d’Izabal ✓ | 1785, 3194 | 2233, 3204 | mer | 3 axes + 2 surfaces |
| `escambia` | Río Escambia | Escambia R. | Perdido River | 1775, 775 | 1764, 855 | mer | 1 axe |
| `essequebe` | Essequibo | R. Essequebe | idem | 7770, 5030 | 7827, 4626 | mer | 1 axe + 1 surface |
| `europa` | Río Europa | Europa River | Caño Mánamo ✓ | 7115, 4446 | 7315, 4238 | mer | 1 axe |
| `five-fathom-creek` | Five Fathom Creek | sans nom | idem ✓ | 4445, 406 | 4460, 443 | mer | 1 axe |
| `flores` | Río Flores | R. Flores | Econfina Creek (?) | 2463, 471 | 2616, 753 | mer | 1 axe |
| `folly` | Folly River | — | idem ✓ | 4402, 499 (sort de : Baie de Charleston) | 4367, 537 | mer | 1 axe |
| `galer` | Río Galer | R. Galer | Río Cozoaltepec | 1348, 3089 | 1301, 3129 | mer | 1 axe |
| `golfe-uraba` | Golfe d'Urabá | — | idem ✓ | plan d'eau, centre 4458, 4526 | — | mer | 1 surface |
| `granda` | Río Granda | R. Granda | Río Sico / Tinto (Black River) (??) | 3089, 3428 | 3097, 3202 | mer | 1 axe |
| `grande-de-cocle` | Río Grande de Coclé | sans nom | idem (ou Río Chico) | 3833, 4427 | 3868, 4502 | mer | 1 axe |
| `grande-de-la-madalena` | Río Grande de la Madalena | Rio Grande de la Madalena | Río Magdalena | 5070, 5030 | 4980, 3988 | mer | 1 axe + 2 surfaces |
| `grande-de-la-madalena-b` | Río Grande de la Madalena | Rio Grande de la Madalena | Río Magdalena | 4960, 4108 | 5144, 3952 | mer | 1 axe |
| `grande-de-la-madalena-c` | Río Grande de la Madalena | Rio Grande de la Madalena | Río Magdalena | 5214, 4855 | 5097, 4831 | Río Grande de la Madalena (`grande-de-la-madalena`) | 1 axe |
| `grande-de-la-madalena-d` | Río Grande de la Madalena | Rio Grande de la Madalena | Río Magdalena | 5153, 5028 | 5100, 4903 | Río Grande de la Madalena (`grande-de-la-madalena`) | 1 axe |
| `grande-de-la-madalena-e` | Río Grande de la Madalena | Rio Grande de la Madalena | Río Magdalena | 5204, 5022 | 5171, 4982 | Río Grande de la Madalena (`grande-de-la-madalena-d`) | 1 axe |
| `grande-de-santa-martha` | Río Grande de Santa Martha | Rio Grande de Santa Martha | Río Cauca (?) | 4779, 5022 | 4935, 4277 | Río Grande de la Madalena (`grande-de-la-madalena`) | 1 axe |
| `grande-de-santa-martha-b` | Río Grande de Santa Martha | Rio Grande de Santa Martha | Río Cauca (?) | 4760, 4587 | 4806, 4629 | Río Grande de Santa Martha (`grande-de-santa-martha`) | 1 axe |
| `grande-del-darien` | Río Grande del Darien | Rio Grande del Darién | Río Atrato | 4516, 5012 | 4484, 4647 | mer | 1 axe |
| `green-creek` | Green Creek | — | idem ✓ | 4327, 512 (sort de : Stono River) | 4359, 517 | Folly River (`folly`) | 1 axe |
| `guaiapo` | Río Guaiapo | R. Guaiapo | Río Paulaya | 3007, 3457 | 3082, 3353 | Río Granda (`granda`) | 1 axe |
| `guazacoalco-ou-guashigwalp` | Río Guazacoalco | R. Guazacoalco - ou Guashigwalp | Río Coatzacoalcos | 1623, 3073 | 1675, 2857 | mer | 1 axe |
| `indio` | Río Indio | sans nom | idem (?) | 3783, 4402 | 3894, 4289 | Río Chagre (`chagre`) | 1 axe |
| `jiboa` | Río Jiboa | sans nom | idem (?) | 1983, 3535 | 1946, 3617 | mer | 1 axe |
| `lac-de-caslipa` | Lac de Caslipa | Lac de Caslipa | pas un fleuve réel | plan d'eau, centre 7225, 4732 | — | Orénoque (`orenoque`) | 1 surface |
| `lac-de-mexico` | Lac de Mexico | Lac de Mexico | Lacs de la vallée de Mexico (Texcoco, Zumpango) | plan d'eau, centre 718, 2161 | — | Río Barania (`barania-b`) | 1 surface |
| `lac-maracaibo` | Lac Maracaibo | Lac Maracaibo | idem | plan d'eau, centre 5992, 4136 | — | mer | 1 surface |
| `lac-nicaragua` | Lac Nicaragua | Lac Nicaragua | Lacs Cocibolca et Xolotlán réunis ✓ | plan d'eau, centre 2832, 3932 | — | Río Nicaragua (`nicaragua`) | 1 surface |
| `laguna-termina` | Laguna Termina | Logwood Creek | Laguna de Términos ✓ | plan d'eau, centre 2072, 2910 | — | mer | 1 surface |
| `las-lajas` | Río Las Lajas | sans nom | idem (??) | 2827, 4057 | 2928, 4010 | Lac Nicaragua (`lac-nicaragua`) | 1 axe |
| `lempa` | Río Lempa | R. Lempa | idem | 2133, 3639 | 2107, 3730 | mer | 1 axe |
| `marateka` | Marateka | R. Marateka | Maratakka (??) | 8115, 4830 | 8057, 4601 | mer | 1 axe |
| `marateka-b` | Marateka | R. Marateka | Maratakka (??) | 8147, 4820 | 8061, 4644 | Marateka (`marateka`) | 1 axe |
| `maritere` | Río Maritere | — | Río Arature | 7646, 4415 | 7624, 4335 | Orénoque (`orenoque`) | 1 axe |
| `marpequeue` | Marpequeue | Marpequeue | Blackwater River | 2210, 578 | 2169, 642 | mer | 1 axe |
| `marrawini` | Marrawini | R. Marrawini | Marowijne / Maroni | 8297, 5025 | 8274, 4787 | mer | 1 axe + 1 surface |
| `marrawini-b` | Marrawini [B] | R. Marrawini | Marowijne / Maroni | 8317, 4824 | 8292, 4769 | Marrawini (`marrawini`) | 1 axe |
| `maryowapaneko` | Maryowapaneko | R. Maryowapaneko | pas un fleuve réel | 7495, 4525 | 7454, 4376 | Orénoque (`orenoque`) | 1 axe |
| `maryowapaneko-b` | Maryowapaneko | R. Maryowapaneko | pas un fleuve réel | 7525, 4501 | 7478, 4450 | Maryowapaneko (`maryowapaneko`) | 1 axe |
| `matapec` | Río Matapec | Matapec R. | Río Verde | 1243, 2914 | 1118, 3053 | mer | 1 axe |
| `may` | Rivière de May | May R. | St. Johns River | 3945, 909 | 4063, 893 | mer | 1 axe |
| `mayales` | Río Mayales | sans nom | idem (?) | 2812, 3781 | 2884, 3872 | Lac Nicaragua (`lac-nicaragua`) | 1 axe |
| `meracaybo` | Río Meracaybo | Meracaybo R. | Río Chama (?) | 5910, 4407 | 6039, 4289 | Lac Maracaibo (`lac-maracaibo`) | 1 axe |
| `michataya` | Río Michataya | R Michataya | Río Michatoya | 1702, 3321 | 1697, 3458 | mer | 1 axe + 1 surface |
| `mississippi` | Mississippi | Mississippi | idem | 1288, 320 | 1195, 1237 | mer | 1 axe + 2 surfaces |
| `mississippi-b` | Mississippi | Mississippi | idem | 1236, 366 | 1132, 475 | Mississippi (`mississippi`) | 1 axe + 1 surface |
| `negro` | Río Negro | Rio Negro | Río Caimán Viejo (?) | 4659, 4497 | 4474, 4507 | mer | 1 axe |
| `nicaragua` | Río Nicaragua | Nicaragua ou Colorado R. | Río San Juan ✓ | plan d'eau, centre 3272, 3961 | — | mer | 1 surface |
| `nicaragua-bras-1` | Río Nicaragua — bras 1 | Nicaragua ou Colorado R. | Río San Juan ✓ | 3390, 3931 | 3428, 3913 | mer | 1 axe |
| `nicaragua-bras-2` | Río Nicaragua — bras 2 | Nicaragua ou Colorado R. | Río San Juan ✓ | 3404, 3946 | 3435, 3932 | mer | 1 axe |
| `nieves` | Río Nieves | Nieves R. | Apalachicola River | 2704, 391 | 2887, 786 | mer | 1 axe |
| `ochlockonee` | Ochlockonee River | sans nom | idem (?) | 2978, 490 | 3195, 809 | mer | 1 axe |
| `ochomogo` | Río Ochomogo | sans nom | idem (?) | 2710, 4042 | 2803, 4005 | Lac Nicaragua (`lac-nicaragua`) | 1 axe |
| `orenoque` | Orénoque | Orénoque | idem | 7176, 5023 (sort de : Lac de Caslipa) | 7470, 4359 | mer | 2 axes + 3 surfaces |
| `orenoque-b` | Orénoque | Orénoque | idem | 7247, 4351 | 7282, 4398 | Orénoque (`orenoque`) | 1 axe |
| `orenoque-c` | Orénoque | Orénoque | idem | 7181, 4414 | 7234, 4455 | Orénoque (`orenoque`) | 1 axe |
| `orenoque-d` | Orénoque | Orénoque | idem | 7187, 4580 | 7124, 4541 | Orénoque (`orenoque`) | 1 axe |
| `ostras` | Ostras | Ostras | Escambia River | 1881, 582 | 1989, 724 | mer | 1 axe |
| `ouachita` | Rivière Ouachita | sans nom | idem | 1093, 1396 | 1055, 1194 | Mississippi (`mississippi`) | 1 axe |
| `ovarabiche` | Río Ovarabiche | Ovarabiche R. | Caño Guariquén ✓ | 6859, 4230 | 7183, 4153 | mer | 1 axe |
| `oyate` | Río Oyate | sans nom | idem (?) | 2926, 3774 | 2969, 3860 | Lac Nicaragua (`lac-nicaragua`) | 1 axe |
| `palmas-dos-bogas` | Río Palmas dos Bogas | Rio Palmas dos Bogas | Río Palizada | 1829, 2884 | 1828, 2868 | mer | 1 axe |
| `panuco` | Río Pánuco | Panuco | idem | 606, 1348 | 1191, 2014 | mer | 1 axe + 1 surface |
| `panuco-b` | Río Pánuco | Panuco | idem | 1165, 2103 | 1170, 2063 | Río Pánuco (`panuco`) | 1 axe + 2 surfaces |
| `panuco-c` | Río Pánuco | Panuco | idem | 1107, 1969 | 1155, 1921 | Río Tamesí (`tamesi`) | 1 axe |
| `pato` | Río Pato | Pato R. | Río Pao | 6218, 4768 | 6775, 4895 | Río Bariquicometo (`bariquicometo`) | 1 axe |
| `pato-b` | Río Pato | Pato R. | Río Pao | 6191, 4974 | 6418, 4938 | Río Pato (`pato`) | 1 axe |
| `pech` | Río Pech | R. Pech | Río Patuca (??) | 2097, 3406 | 2283, 3229 | mer | 1 axe |
| `pech-b` | Río Pech | R. Pech | Río Patuca (??) | 2222, 3449 | 2199, 3364 | Río Pech (`pech`) | 1 axe |
| `perdido` | Perdido | Perdido | Wolf Creek / Sandy Creek | 1685, 793 | 1713, 873 | mer | 1 axe |
| `poumaron` | Pomeroon | R. Poumaron | idem | 7766, 4567 | 7837, 4449 | mer | 1 axe |
| `quemades` | Río Quemades | R. Quemades | Río Changuinola (??) | 3621, 4156 | 3629, 4133 | mer | 1 axe |
| `rat-island-creek` | Rat Island Creek | — | idem ✓ | 4396, 504 (sort de : Folly River) | 4405, 522 | mer | 1 axe |
| `riviere-aux-vaches` | Rivière aux Vaches | Rivière aux Vaches | Lavaca River | 817, 1165 | 1216, 1526 | mer | 1 axe |
| `sabana` | Río de la Sabana | sans nom | idem (?) | 1178, 2912 | 967, 3059 | mer | 1 axe |
| `sablomuere` | Rivière Sablomuere | Rivière Sablomuere | Red River | 688, 768 | 1034, 1146 | Mississippi (`mississippi`) | 1 axe |
| `sablomuere-b` | Rivière Sablomuere | Rivière Sablomuere | Red River | 964, 1153 | 1042, 1190 | Mississippi (`mississippi`) | 1 axe |
| `sablomuere-c` | Rivière Sablomuere | Rivière Sablomuere | Red River | 992, 1172 | 1031, 1163 | Mississippi (`mississippi`) | 1 axe |
| `sal` | Río Sal | Sal R | Río Cangrejal (?) | 2673, 3569 | 2491, 3281 | mer | 1 axe |
| `sal-b` | Río Sal | Sal R | Río Cangrejal (?) | 2361, 3507 | 2506, 3450 | Río Sal (`sal`) | 1 axe |
| `salinas` | Salinas | Salinas | pas un fleuve réel | 1599, 3078 | 1439, 3295 | mer | 1 axe |
| `sambu` | Río Sambú | sans nom | idem (??) | 4336, 4776 | 4225, 4652 | mer | 1 axe |
| `sampoval` | Río Sampoval | Sampoval R | Río Actopan / Chachalacas | 963, 2504 | 1186, 2447 | mer | 1 axe |
| `san-jorge` | Río San Jorge | sans nom | idem | 4787, 4380 | 4922, 4202 | Río Grande de la Madalena (`grande-de-la-madalena`) | 1 axe |
| `san-juan` | Río San Juan | sans nom | idem ✓ | 7129, 4237 | 7188, 4233 | mer | 1 axe |
| `san-juan-vicente` | Río San Juan Vicente | sans nom | idem ✓ | 1970, 3300 | 2062, 3222 | Río Dulce (`dulce`) | 1 axe |
| `san-pedro` | Río San Pedro | R. St Pedro | Río Tecolutla | 752, 2210 | 1097, 2280 | mer | 1 axe + 1 surface |
| `san-pedro-b` | Río San Pedro | R. St Pedro | Río Tecolutla | 1052, 2331 | 1123, 2294 | Río San Pedro (`san-pedro`) | 1 axe |
| `san-pedro-y-san-pablo` | Río San Pedro y San Pablo | S. Pet. et Paul | idem ✓ | 1886, 3070 | 1958, 2995 | Río Usumacinta (`usumacinta`) | 1 axe |
| `sapoa` | Río Sapoá | sans nom | idem (?) | 2966, 4064 | 2975, 4021 | Lac Nicaragua (`lac-nicaragua`) | 1 axe |
| `saramacca` | Saramacca | — | idem ✓ | 8196, 4793 | 8174, 4591 | mer | 1 axe |
| `sarstun` | Río Sarstún | sans nom | idem | 1995, 3099 | 2086, 3100 | mer | 1 axe |
| `sauce` | Río Sauce | sans nom | idem (?) | 1948, 3148 | 1989, 3219 | Río Dulce (`dulce`) | 1 axe |
| `sebarrima` | Río Sebarrima | — | Río Aguirre | 7615, 4471 | 7590, 4359 | Orénoque (`orenoque`) | 1 axe |
| `segovia` | Río Segovia | sans nom | Río Coco, cours supérieur ✓ | 2794, 3706 | 3279, 3614 | Río Yare (`yare`) | 1 axe |
| `serapique` | Río Serapique | R. Serapique | Río Sarapiquí | 3342, 4142 | 3301, 3982 | Río Nicaragua (`nicaragua`) | 1 axe |
| `sholes` | Sholes | Sholes | Río Chimán (?) | 4331, 4437 | 4189, 4451 | mer | 1 axe |
| `snelo` | Río Snelo | R. Snelo | Bon Secour River | 1576, 828 | 1654, 968 | mer | 1 axe |
| `spruyt` | Spruyt | — | Río Moruca | 7748, 4426 | 7793, 4352 | mer | 1 axe |
| `st-anns` | St Anns | St Anns | non identifié | 1771, 2912 | 1774, 2875 | mer | 1 axe + 1 surface |
| `st-marks` | St Marks River | sans nom | idem (ou Apalachee River) | 3106, 456 | 3317, 775 | mer | 1 axe |
| `stono` | Stono River | sans nom | idem (?) | 4322, 392 | 4323, 546 | mer | 1 axe |
| `subutla` | Subutla | Subutla | Río Armería (??) | 416, 2583 | 409, 2622 | mer | 1 axe |
| `suere-ou-blewfield` | Suere | Suere ou Blewfield River | Río Matina | 3401, 4201 | 3521, 4077 | mer | 1 axe |
| `suriname` | Suriname | Suriname | idem | 8215, 4756 | 8235, 4585 | mer | 1 axe + 1 surface |
| `tabasco` | Río Tabasco | Tabasco R. | Río Grijalva ✓ | 1695, 3095 | 1939, 2859 | mer | 1 axe |
| `tabasco-b` | Río Tabasco | Tabasco R. | Río Grijalva ✓ | 1797, 3008 | 1862, 3021 | Río Tabasco (`tabasco`) | 1 axe |
| `tabasco-c` | Río Tabasco | Tabasco R. | Río Grijalva ✓ | 1837, 3081 | 1851, 3034 | Río Tabasco (`tabasco`) | 1 axe |
| `talamanca` | Río Talamanca | R. Talamanca | Río San San (?) | 3580, 4143 | 3599, 4119 | mer | 1 axe |
| `tamesi` | Río Tamesí | sans nom | idem (ou Río Guayalejo) | 916, 1566 | 1153, 1912 | mer | 1 axe + 1 surface |
| `tepalcatepec` | Río Tepalcatepec | sans nom | idem (?) | 385, 2398 | 541, 2683 | Baie de Zacatula (`zacatula-harbor`) | 1 axe |
| `testa` | Río Testa | R. Testa | Río Chiquito ✓ | 2514, 3975 | 2449, 4006 | mer | 1 axe |
| `tinajas` | Río Tinajas | sans nom | idem (?) | 1834, 3299 | 1944, 3229 | Río Dulce (`dulce`) | 1 axe |
| `tispe` | Río Tispe | R Tispe | Río Tuxpan | 1062, 2169 | 1183, 2169 | mer | 1 axe |
| `tondelo` | Tondelo | Tondelo | non identifié | 1731, 2885 | 1731, 2859 | mer | 1 axe |
| `trigu` | Río Trigu | Trigu R. | Branche Taura du delta ? (??) | 3359, 3907 | 3429, 3876 | mer | 1 axe |
| `tuira` | Río Tuira | S. Maria River | idem ✓ | 4399, 4608 | 4231, 4616 | mer | 1 axe |
| `tuquesa` | Río Tuquesa | sans nom | idem ✓ | 4394, 4522 | 4340, 4553 | Río Chucunaque (`chucunaque`) | 1 axe |
| `turbo` | Río Turbo | sans nom | idem (?) | 4602, 4728 | 4502, 4615 | mer | 1 axe |
| `uracoa` | Río Uracoa | — | idem ✓ | 6945, 4341 | 7158, 4364 | Río Europa (`europa`) | 1 axe |
| `usumacinta` | Río Usumacinta | — | idem ✓ | 1954, 3038 | 1985, 2859 | mer | 1 axe |
| `usumacinta-b` | Río Usumacinta | — | idem ✓ | 1974, 2948 | 1933, 2906 | Río Tabasco (`tabasco`) | 1 axe |
| `usumacinta-c` | Río Usumacinta | — | idem ✓ | 1993, 2899 | 2040, 2878 | Laguna Termina (`laguna-termina`) | 1 axe |
| `valladolid` | Río Valladolid | sans nom | pas un fleuve réel | 2763, 2570 | 2812, 2579 | mer | 1 axe |
| `varacoyari` | Río Varacoyari | Varacoyari River | Río Caroní | 7411, 4732 | 7198, 4474 | Orénoque (`orenoque`) | 2 axes + 1 surface |
| `veragua` | Río Veragua | Veragua R. | Río Cricamola (?) | 3651, 4320 | 3671, 4242 | mer | 1 axe |
| `vergues` | Río Vergues | — | Río Parismina | 3402, 4063 | 3447, 4030 | mer | 1 axe |
| `wando` | Wando River | — | idem ✓ | 4442, 440 | 4423, 454 | Baie de Charleston (`charleston-harbor`) | 1 axe |
| `waymy` | R. Waymy | R. Waymy | Waini River | 7766, 4348 | 7777, 4333 | mer | 1 axe |
| `xagua` | Río Xagua | Xagua R. | Río Aguán | 2852, 3529 | 2818, 3306 | mer | 1 axe |
| `xagua-b` | Río Xagua | Xagua R. | Río Aguán | 2725, 3514 | 2825, 3391 | Río Xagua (`xagua`) | 1 axe |
| `yare` | Río Yare | Yare R. (R. Yara à l’embouchure) | Río Coco, cours inférieur ; Río Guayape (?) en amont de la jonction avec le Segovia ✓ | 2848, 3547 | 3457, 3685 | mer | 1 axe |
| `yayrepo` | Río Yayrepo | R Yayrepo | Bas Río San Juan (San Juan del Norte) | 3295, 3933 | 3438, 3750 | mer | 1 axe |
| `yayrepo-b` | Río Yayrepo | R Yayrepo | Bas Río San Juan (San Juan del Norte) | 3341, 3794 | 3418, 3835 | Río Boccades (`boccades`) | 1 axe |
| `yellow` | Yellow River | — | idem | 2288, 564 | 2193, 660 | mer | 1 axe |
| `zacatula` | Río Zacatula | — | Arroyo Zorcua (ou Surcua) (??) | 636, 2663 | 574, 2678 | Río Atoyac (`atoyac`) | 1 axe |
| `zacatula-harbor` | Baie de Zacatula | — | surface technique | plan d'eau, centre 550, 2707 | — | mer | 1 surface |
| `zuata` | Río Zuata | sans nom | idem | 6907, 4542 | 7124, 4566 | Orénoque (`orenoque`) | 1 axe |

## Notes sur les noms

- **Río Amacuro** (`amacuro`) : Faux ami : le nom d’Amacuro est porté aujourd’hui par le cours voisin.
- **Arba de Canaveral** (`arba-de-canaveral`) : Barra de Cañaveral : passe sableuse au droit du cap Canaveral, pas un fleuve.
- **Río Atoyac** (`atoyac`) : Jaillot ne montre que le bas Balsas ; il ignore le cours supérieur ou le confond avec d’autres (décision de Ronan, 24/12/2026).
- **Río Balsas** (`balsas`) : Au Darién ; sans rapport avec le grand Río Balsas du Mexique (cours atoyac). Le « Gold River » de Wafer. S’appelait tuira avant le 24/12/2026.
- **Belle Rivière** (`belle-riviere`) : Nom français préféré à « Ochio », le cours étant en Louisiane (décision de Ronan, 24/12/2026).
- **Río Boca Nueva** (`boca-nueva`) : Affluent nord du Polochic, vers La Tinta. Autre lecture : le haut Cahabón mal raccordé, si le symbole Vera Pax désigne Cobán (décision de Ronan, 24/12/2026).
- **Río Bocay** (`bocay`) : Sur l’axe N. Segovia – embouchure du Coco, naît à 12 % et conflue à 49 % chez Jaillot, 15 % et 39 % en réalité. Autre grand affluent, moins probable : le Waspuk (décision de Ronan, 24/12/2026).
- **Río Boccades** (`boccades`) : Une des branches secondaires du delta du Colorado, laquelle n’est pas tranché.
- **Brave River** (`brave-river`) : Aussi appelé Rio Grande. « Brave » figure deux fois sur la carte, le long du cours et à l’embouchure (« Mouth ou Embouchure du Brave R. ») (décision de Ronan, 24/12/2026).
- **Río Cahabón** (`cahabon`) : Principal affluent du Polochic, qu’il rejoint en aval de Panzós (décision de Ronan, 24/12/2026).
- **Caño Bariquen** (`cano-bariquen`) : Bras nord de l’Ovarabiche, séparé en décembre 2026. Aussi appelé Caño Ajíes.
- **Río Catatumbo** (`catatumbo`) : S’appelait chama avant le 24/12/2026. Les deux embouchures réelles conviennent ; le Catatumbo est le principal affluent du lac, l’Escalante correspond mieux à la faible longueur du tracé (décision de Ronan, 24/12/2026).
- **Chequapeque** (`chequapeque`) : Petit cours côtier du secteur du delta du Grijalva.
- **Río Chucunaque** (`chucunaque`) : Branche nord de la S. Maria River, qui porte l’étiquette sur la carte.
- **Copanama** (`copanama`) : Nom réel, probablement mal placé par Jaillot.
- **Río Coqueto** (`coqueto`) : Le bras B serait le Río Toabré.
- **Río Coyrama** (`coyrama`) : Rivière imaginaire, assumée comme telle.
- **Río Cupatitzio** (`cupatitzio`) : Descend plein sud vers Zacatula, comme le Cupatitzio depuis Uruapan. En réalité il rejoint le Tepalcatepec, et non l’embouchure du Balsas. Tacámbaro écarté, trop à l’est (décision de Ronan, 24/12/2026).
- **Río de los Yopes** (`de-los-yopes`) : Probable erreur de Jaillot, écho déformé du Balsas.
- **Río de Vera Cruz** (`de-vera-cruz`) : Petit cours côtier au sud de Veracruz (lagune de Mandinga).
- **Río Dulce** (`dulce`) : Jaillot écrit « R. Dulce » sur la partie qui est aujourd’hui le Polochic ; l’identifiant dulce est gardé d’un bout à l’autre (décision de Ronan, 24/12/2026).
- **Río Escambia** (`escambia`) : Le nom a glissé : l’Escambia actuelle est le cours ostras.
- **Río Europa** (`europa`) : A remplacé l’hypothèse du Caño Macareo.
- **Five Fathom Creek** (`five-fathom-creek`) : Appelé North Edisto River avant la correction de décembre 2026.
- **Lac de Caslipa** (`lac-de-caslipa`) : Lac Cassipa, lac légendaire de la cartographie de Guyane.
- **Lac Nicaragua** (`lac-nicaragua`) : Jaillot prolonge le lac à l’ouest de Granada et le dessine presque à l’horizontale, alors que l’axe Granada – San Juan descend de 35° vers le sud-est (décision de Ronan, 24/12/2026).
- **Río Las Lajas** (`las-lajas`) : Débouche au sud-est de Rivas (« Nicaragua » chez Jaillot), vers 11.390, -85.767 ; ne pas confondre avec son homonyme voisin de l’Ochomogo. Autre candidat : le Gil González, au nord de la ville (décision de Ronan, 24/12/2026).
- **Marateka** (`marateka`) : Nom réel, probablement mal placé par Jaillot.
- **Maryowapaneko** (`maryowapaneko`) : Rivière imaginaire, assumée comme telle.
- **Río Mayales** (`mayales`) : Embouchure à 33 % de l’axe Granada – San Juan chez Jaillot, 32 % en réalité. Le Malacatoya arrive trop à l’ouest, à la hauteur de Granada (décision de Ronan, 24/12/2026).
- **Río Meracaybo** (`meracaybo`) : Naît près de Mérida et finit à la pointe sud du lac. Jaillot a fait pivoter toute la région, de Mérida à Barquisimeto, d’environ 48° dans le sens horaire, mais pas le lac. Le « Truxillo » de l’embouchure est Gibraltar ; la vraie Trujillo est plus au sud sur la carte, ce qui écarte le Motatán (décision de Ronan, 24/12/2026).
- **Río Nicaragua** (`nicaragua`) : Exutoire du lac Nicaragua. Le nom de Río Colorado ne s’emploie plus que pour le bras sud de son delta, au Costa Rica. S’appelait colorado avant le 24/12/2026 (décision de Ronan, 24/12/2026).
- **Río Ochomogo** (`ochomogo`) : Premier cours notable au sud-est de Granada (décision de Ronan, 24/12/2026).
- **Río Ovarabiche** (`ovarabiche`) : Embouchure sud seulement ; le bras nord est le Caño Bariquen.
- **Río Oyate** (`oyate`) : Embouchure à 58 % de l’axe Granada – San Juan chez Jaillot, 59 % en réalité. Le Tepenaguasapa est trop près du San Juan (décision de Ronan, 24/12/2026).
- **Perdido** (`perdido`) : Le nom a glissé : la Perdido actuelle est le cours escambia.
- **Salinas** (`salinas`) : Zone salinière du Soconusco plutôt qu’un fleuve.
- **Río Sambú** (`sambu`) : Faute de meilleur candidat. S’appelait tucuti avant le 24/12/2026. Autre lecture : celui-ci serait le Balsas, et le cours balsas le Pihuila.
- **Río San Juan** (`san-juan`) : Dans l’État de Monagas, au Venezuela ; sans rapport avec le Río San Juan du Nicaragua (cours nicaragua). A remplacé l’hypothèse du Caño Mánamo, attribué depuis au Río Europa.
- **Río San Juan Vicente** (`san-juan-vicente`) : Nom de Google Maps ; aussi appelé Río Juan Vicente, ou San Marcos sur OpenStreetMap. Embouchure vers 15.667, -88.983 (décision de Ronan, 24/12/2026).
- **Río San Pedro** (`san-pedro`) : Le bras B serait le Río Chichicatzapan.
- **Río San Pedro y San Pablo** (`san-pedro-y-san-pablo`) : Étiquette relevée à l’embouchure ; Jaillot mêle anglais, français et espagnol dans ce secteur. Nom espagnol retenu (décision de Ronan, 24/12/2026).
- **Río Sapoá** (`sapoa`) : Placé d’après sa distance à Rivas (« Nicaragua » chez Jaillot) (décision de Ronan, 24/12/2026).
- **Río Sauce** (`sauce`) : Le Sauce réel finit dans le lac d’Izabal, vers El Estor ; Jaillot le raccorde juste en amont (décision de Ronan, 24/12/2026).
- **Río Segovia** (`segovia`) : Nom historique du Coco. Passe au pied de la ville de N. Segovia, fondée en 1543 au confluent du Coco et du Jícaro (décision de Ronan, 24/12/2026).
- **St Anns** (`st-anns`) : Petit cours ou lagune à l’est de Villahermosa.
- **Subutla** (`subutla`) : Subutla est un village sur la carte, pas un fleuve.
- **Suere** (`suere-ou-blewfield`) : Pas le Bluefields actuel.
- **Río Tepalcatepec** (`tepalcatepec`) : Grand affluent du Balsas (cours atoyac) venu du nord-ouest. En réalité le confluent est à environ 110 km de la mer. Las Juntas et Paso Ancho écartés : trop petits pour que Jaillot les dessine en omettant le Tepalcatepec (décision de Ronan, 24/12/2026).
- **Río Tinajas** (`tinajas`) : Affluent sud du Polochic, venu de la Sierra de las Minas. Le Matanzas, plus long, rejoint le Polochic trop en amont (décision de Ronan, 24/12/2026).
- **Tondelo** (`tondelo`) : Petit cours côtier à l’est de Villahermosa.
- **Río Tuira** (`tuira`) : La ville de Santa Maria (El Real) est sur sa rive sud, comme chez Wafer (1699). Remplace les anciens cours S. Maria River (aval) et Rio Chico.
- **Río Valladolid** (`valladolid`) : Pas de fleuve réel à cet endroit.
- **Río Yare** (`yare`) : Jaillot fait naître la Yare à Olancho : son cours supérieur est sans doute le Guayape, qui rejoint en réalité le Patuca. Deux fleuves y seraient soudés en un seul (décision de Ronan, 24/12/2026).
- **Río Zacatula** (`zacatula`) : Petit cours proche de l’embouchure du Balsas, vers 18.033, -102.081 (décision de Ronan, 24/12/2026).
- **Baie de Zacatula** (`zacatula-harbor`) : Surface technique, sans nom à rechercher : elle relie les cours à la mer et justifie de passer ses cellules en côtière + fluviale.
