// FLEUVES_DATA — identité, familles explicites et topologie déclarée du SVG.
// Généré par tools/fluvial-research/generate-fleuves-data.js ; ne pas éditer.
// Clés : watercourseId ; branches[].courseId = identité stable du cours/bras.
// Les objets nommés d'un même cours peuvent être des axes et/ou des surfaces.
// relations contient des contacts déclarés, sans inventer de continuité du seul
// partage d'identité ; la géométrie des passages reste dans le SVG et le masque.
// cellCount est indicatif : les affectations OCEAN restent à réconcilier.
// Le statut de réconciliation OCEAN est indiqué par branche et par source.
// Les courants/vitesses restent dans OCEAN. Aucune coordonnée pixel ici.
// La navigation surfacique reste à implémenter dans l'import et le routage.

const FLEUVES_DATA = {
  "almaria": {
    "name": "Almaria",
    "branches": [
      {
        "courseId": "almaria",
        "name": "Almaria",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "almaria--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "almaria",
        "type": "sea",
        "cellKey": "55_22",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "amachara": {
    "name": "Rio Amachara",
    "branches": [
      {
        "courseId": "amachara",
        "name": "Rio Amachara",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "amachara--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "amachara",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "amachara",
        "sourceSvgId": "amachara--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "amacuro": {
    "name": "Rio Amacuro",
    "branches": [
      {
        "courseId": "amacuro",
        "name": "Rio Amacuro",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "amacuro--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "amacuro",
        "type": "sea",
        "cellKey": "100_156",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "arba-de-canaveral": {
    "name": "Arba de Canaveral",
    "branches": [
      {
        "courseId": "arba-de-canaveral",
        "name": "Arba de Canaveral",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "arba-de-canaveral--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "arba-de-canaveral",
        "type": "sea",
        "cellKey": "28_80",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "ashley": {
    "name": "Ashley River",
    "branches": [
      {
        "courseId": "ashley",
        "name": "Ashley River",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ashley--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "ashley",
        "type": "junction",
        "targetCourseId": "charleston-harbor",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "ashley",
        "sourceSvgId": "ashley--axe",
        "extremite": "end",
        "targetCourseId": "charleston-harbor",
        "targetSvgId": "charleston-harbor--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "atoyac": {
    "name": "Rio Atoyac",
    "branches": [
      {
        "courseId": "atoyac",
        "name": "Rio Atoyac",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "atoyac--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "atoyac",
        "type": "junction",
        "targetCourseId": "zacatula-harbor",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "atoyac",
        "sourceSvgId": "atoyac--axe",
        "extremite": "end",
        "targetCourseId": "zacatula-harbor",
        "targetSvgId": "zacatula-harbor--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "auyamas": {
    "name": "Rio Auyamas",
    "branches": [
      {
        "courseId": "auyamas",
        "name": "Rio Auyamas",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "auyamas--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "auyamas",
        "type": "junction",
        "targetCourseId": "cesar-pompatao",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "auyamas",
        "sourceSvgId": "auyamas--axe",
        "extremite": "end",
        "targetCourseId": "cesar-pompatao",
        "targetSvgId": "cesar-pompatao--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "auzuelos": {
    "name": "Rio Auzuelos",
    "branches": [
      {
        "courseId": "auzuelos",
        "name": "Rio Auzuelos",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "auzuelos--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "auzuelos",
        "type": "sea",
        "cellKey": "94_70",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "balsas": {
    "name": "Rio Balsas",
    "branches": [
      {
        "courseId": "balsas",
        "name": "Rio Balsas",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "balsas--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "balsas-b",
        "name": "Rio Balsas",
        "branch": "b",
        "cellCount": 11,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "balsas-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 20,
    "outlets": [
      {
        "courseId": "balsas",
        "type": "junction",
        "targetCourseId": "zacatula-harbor",
        "source": "svg-declaration"
      },
      {
        "courseId": "balsas-b",
        "type": "junction",
        "targetCourseId": "zacatula-harbor",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "balsas",
        "sourceSvgId": "balsas--axe",
        "extremite": "end",
        "targetCourseId": "zacatula-harbor",
        "targetSvgId": "zacatula-harbor--surface",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "balsas-b",
        "sourceSvgId": "balsas-b--axe",
        "extremite": "end",
        "targetCourseId": "zacatula-harbor",
        "targetSvgId": "zacatula-harbor--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "barania": {
    "name": "Rio Barania",
    "branches": [
      {
        "courseId": "barania",
        "name": "Rio Barania",
        "branch": "main",
        "cellCount": 30,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "unresolved",
          "reason": "Embouchure non localisable sur l’emprise de la carte."
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "barania--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "barania-b",
        "name": "Rio Barania",
        "branch": "b",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "barania-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "barania-c",
        "name": "Rio Barania",
        "branch": "c",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "barania-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 34,
    "outlets": [
      {
        "courseId": "barania-c",
        "type": "junction",
        "targetCourseId": "barania-b",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "barania-c",
        "sourceSvgId": "barania-c--axe",
        "extremite": "end",
        "targetCourseId": "barania-b",
        "targetSvgId": "barania-b--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "bariquicometo": {
    "name": "Rio Bariquicometo",
    "branches": [
      {
        "courseId": "bariquicometo",
        "name": "Rio Bariquicometo",
        "branch": "main",
        "cellCount": 37,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "bariquicometo--axe",
            "geometry": "axe"
          },
          {
            "id": "bariquicometo--surface",
            "geometry": "surface",
            "featureName": "Bariquicometo — largeur aval"
          }
        ]
      },
      {
        "courseId": "bariquicometo-b",
        "name": "Rio Bariquicometo",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "bariquicometo-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "bariquicometo-c",
        "name": "Rio Bariquicometo",
        "branch": "c",
        "cellCount": 7,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "bariquicometo-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 45,
    "outlets": [
      {
        "courseId": "bariquicometo",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      },
      {
        "courseId": "bariquicometo-b",
        "type": "junction",
        "targetCourseId": "bariquicometo",
        "source": "svg-declaration"
      },
      {
        "courseId": "bariquicometo-c",
        "type": "junction",
        "targetCourseId": "bariquicometo",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "bariquicometo",
        "sourceSvgId": "bariquicometo--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-amont",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "bariquicometo-b",
        "sourceSvgId": "bariquicometo-b--axe",
        "extremite": "end",
        "targetCourseId": "bariquicometo",
        "targetSvgId": "bariquicometo--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "bariquicometo-c",
        "sourceSvgId": "bariquicometo-c--axe",
        "extremite": "end",
        "targetCourseId": "bariquicometo",
        "targetSvgId": "bariquicometo--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "belem": {
    "name": "Rio Belem",
    "branches": [
      {
        "courseId": "belem",
        "name": "Rio Belem",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "belem--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "belem",
        "type": "sea",
        "cellKey": "98_75",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "berbice": {
    "name": "Berbice",
    "branches": [
      {
        "courseId": "berbice",
        "name": "Berbice",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "berbice--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 10,
    "outlets": [
      {
        "courseId": "berbice",
        "type": "sea",
        "cellKey": "107_160",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "boccades": {
    "name": "Rio Boccades",
    "branches": [
      {
        "courseId": "boccades",
        "name": "Rio Boccades",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "boccades--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "boccades-b",
        "name": "Rio Boccades",
        "branch": "b",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "boccades-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "boccades",
        "type": "sea",
        "cellKey": "89_68",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "brave-north": {
    "name": "Brave (North) River",
    "branches": [
      {
        "courseId": "brave-north",
        "name": "Brave (North) River",
        "branch": "main",
        "cellCount": 48,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "brave-north--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 48,
    "outlets": [
      {
        "courseId": "brave-north",
        "type": "sea",
        "cellKey": "38_23",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "buchia": {
    "name": "Rio Buchia",
    "branches": [
      {
        "courseId": "buchia",
        "name": "Rio Buchia",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "buchia--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "buchia",
        "type": "sea",
        "cellKey": "90_110",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "buria-o-de-san-pedro": {
    "name": "Buria o de San Pedro",
    "branches": [
      {
        "courseId": "buria-o-de-san-pedro",
        "name": "Buria o de San Pedro",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "buria-o-de-san-pedro--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 9,
    "outlets": [
      {
        "courseId": "buria-o-de-san-pedro",
        "type": "junction",
        "targetCourseId": "bariquicometo",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "buria-o-de-san-pedro",
        "sourceSvgId": "buria-o-de-san-pedro--axe",
        "extremite": "end",
        "targetCourseId": "bariquicometo",
        "targetSvgId": "bariquicometo--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "caimito": {
    "name": "Rio Caimito",
    "branches": [
      {
        "courseId": "caimito",
        "name": "Rio Caimito",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "caimito--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "caimito",
        "type": "sea",
        "cellKey": "102_80",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "candelaria": {
    "name": "Rio Candelaria",
    "branches": [
      {
        "courseId": "candelaria",
        "name": "Rio Candelaria",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "candelaria--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [],
    "relations": []
  },
  "cano-bariquen": {
    "name": "Caño Bariquen",
    "branches": [
      {
        "courseId": "cano-bariquen",
        "name": "Caño Bariquen",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cano-bariquen--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "cano-bariquen",
        "type": "sea",
        "cellKey": "95_144",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "cano-bariquen",
        "sourceSvgId": "cano-bariquen--axe",
        "extremite": "start",
        "targetCourseId": "ovarabiche",
        "targetSvgId": "ovarabiche--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "capuri": {
    "name": "Rio Capuri",
    "branches": [
      {
        "courseId": "capuri",
        "name": "Rio Capuri",
        "branch": "main",
        "cellCount": 12,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "capuri--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 12,
    "outlets": [
      {
        "courseId": "capuri",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "capuri",
        "sourceSvgId": "capuri--axe",
        "extremite": "start",
        "targetCourseId": "bariquicometo",
        "targetSvgId": "bariquicometo--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "capuri",
        "sourceSvgId": "capuri--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--axe-aval",
        "status": "declaree-verifiee"
      }
    ]
  },
  "caranaco": {
    "name": "Rio Caranaco",
    "branches": [
      {
        "courseId": "caranaco",
        "name": "Rio Caranaco",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "caranaco--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "caranaco",
        "type": "sea",
        "cellKey": "95_71",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "carrizal": {
    "name": "Rio Carrizal",
    "branches": [
      {
        "courseId": "carrizal",
        "name": "Rio Carrizal",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "carrizal--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "carrizal",
        "type": "sea",
        "cellKey": "65_32",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "caturi-voari": {
    "name": "Rio Caturi Voari",
    "branches": [
      {
        "courseId": "caturi-voari",
        "name": "Rio Caturi Voari",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "caturi-voari--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "caturi-voari",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "caturi-voari",
        "sourceSvgId": "caturi-voari--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-aval",
        "status": "declaree-verifiee"
      }
    ]
  },
  "cempel": {
    "name": "Rio Cempel",
    "branches": [
      {
        "courseId": "cempel",
        "name": "Rio Cempel",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cempel--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 9,
    "outlets": [
      {
        "courseId": "cempel",
        "type": "sea",
        "cellKey": "59_23",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "cenu": {
    "name": "Rio Cenu",
    "branches": [
      {
        "courseId": "cenu",
        "name": "Rio Cenu",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cenu--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "cenu",
        "type": "sea",
        "cellKey": "98_94",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "cesar-pompatao": {
    "name": "Rio Cesar Pompatao",
    "branches": [
      {
        "courseId": "cesar-pompatao",
        "name": "Rio Cesar Pompatao",
        "branch": "main",
        "cellCount": 22,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cesar-pompatao--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "cesar-pompatao-b",
        "name": "Rio Cesar Pompatao",
        "branch": "b",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cesar-pompatao-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 26,
    "outlets": [
      {
        "courseId": "cesar-pompatao",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena",
        "source": "svg-declaration"
      },
      {
        "courseId": "cesar-pompatao-b",
        "type": "junction",
        "targetCourseId": "cesar-pompatao",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "cesar-pompatao",
        "sourceSvgId": "cesar-pompatao--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "cesar-pompatao-b",
        "sourceSvgId": "cesar-pompatao-b--axe",
        "extremite": "end",
        "targetCourseId": "cesar-pompatao",
        "targetSvgId": "cesar-pompatao--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "chagre": {
    "name": "Rio Chagre",
    "branches": [
      {
        "courseId": "chagre",
        "name": "Rio Chagre",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chagre--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "chagre-b",
        "name": "Rio Chagre",
        "branch": "b",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chagre-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "chagre-c",
        "name": "Rio Chagre",
        "branch": "c",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chagre-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 11,
    "outlets": [
      {
        "courseId": "chagre",
        "type": "sea",
        "cellKey": "98_78",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "chagre-b",
        "type": "junction",
        "targetCourseId": "chagre",
        "source": "svg-declaration"
      },
      {
        "courseId": "chagre-c",
        "type": "junction",
        "targetCourseId": "chagre-b",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "chagre-b",
        "sourceSvgId": "chagre-b--axe",
        "extremite": "end",
        "targetCourseId": "chagre",
        "targetSvgId": null,
        "status": "declaree"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "chagre-c",
        "sourceSvgId": "chagre-c--axe",
        "extremite": "end",
        "targetCourseId": "chagre-b",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "chama": {
    "name": "Rio Chama",
    "branches": [
      {
        "courseId": "chama",
        "name": "Rio Chama",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chama--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "chama",
        "type": "junction",
        "targetCourseId": "lac-maracaibo",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "chama",
        "sourceSvgId": "chama--axe",
        "extremite": "end",
        "targetCourseId": "lac-maracaibo",
        "targetSvgId": "lac-maracaibo--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "charleston-harbor": {
    "name": "Baie de Charleston",
    "branches": [
      {
        "courseId": "charleston-harbor",
        "name": "Baie de Charleston",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "charleston-harbor--surface",
            "geometry": "surface",
            "featureName": "Baie de Charleston"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "charleston-harbor",
        "type": "sea",
        "cellKey": "11_88",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "chepo": {
    "name": "Rio Chepo",
    "branches": [
      {
        "courseId": "chepo",
        "name": "Rio Chepo",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chepo--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "chepo-b",
        "name": "Rio Chepo",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chepo-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 11,
    "outlets": [
      {
        "courseId": "chepo",
        "type": "sea",
        "cellKey": "101_81",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "chepo-b",
        "type": "junction",
        "targetCourseId": "chepo",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "chepo-b",
        "sourceSvgId": "chepo-b--axe",
        "extremite": "end",
        "targetCourseId": "chepo",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "chequapeque": {
    "name": "Chequapeque",
    "branches": [
      {
        "courseId": "chequapeque",
        "name": "Chequapeque",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chequapeque--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "chequapeque",
        "type": "sea",
        "cellKey": "66_37",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "chico": {
    "name": "Rio Chico",
    "branches": [
      {
        "courseId": "chico",
        "name": "Rio Chico",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chico--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "chico",
        "type": "junction",
        "targetCourseId": "santa-maria",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "chico",
        "sourceSvgId": "chico--axe",
        "extremite": "end",
        "targetCourseId": "santa-maria",
        "targetSvgId": "santa-maria--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "chiriqui": {
    "name": "Rio Chiriquí",
    "branches": [
      {
        "courseId": "chiriqui",
        "name": "Rio Chiriquí",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chiriqui--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "chiriqui",
        "type": "sea",
        "cellKey": "102_69",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "chiriqui-viejo": {
    "name": "Rio Chiriquí Viejo",
    "branches": [
      {
        "courseId": "chiriqui-viejo",
        "name": "Rio Chiriquí Viejo",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "chiriqui-viejo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "chiriqui-viejo",
        "type": "sea",
        "cellKey": "102_68",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "cihuatlan": {
    "name": "Rio Cihuatlán",
    "branches": [
      {
        "courseId": "cihuatlan",
        "name": "Rio Cihuatlán",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cihuatlan--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "cihuatlan",
        "type": "sea",
        "cellKey": "59_4",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "colorado": {
    "name": "San Juan / Colorado",
    "branches": [
      {
        "courseId": "colorado",
        "name": "San Juan / Colorado",
        "branch": "main",
        "cellCount": 16,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "colorado--surface",
            "geometry": "surface",
            "featureName": "San Juan / Colorado"
          }
        ]
      },
      {
        "courseId": "colorado-bras-1",
        "name": "Colorado — bras 1",
        "branch": "1",
        "cellCount": 1,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "colorado-bras-1--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "colorado-bras-2",
        "name": "Colorado — bras 2",
        "branch": "2",
        "cellCount": 1,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "colorado-bras-2--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 16,
    "outlets": [
      {
        "courseId": "colorado",
        "type": "sea",
        "cellKey": "92_69",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "colorado-bras-1",
        "type": "sea",
        "cellKey": "91_68",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "colorado-bras-2",
        "type": "sea",
        "cellKey": "91_68",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "commewijne": {
    "name": "Commewijne",
    "branches": [
      {
        "courseId": "commewijne",
        "name": "Commewijne",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "commewijne--axe",
            "geometry": "axe"
          },
          {
            "id": "commewijne--surface",
            "geometry": "surface",
            "featureName": "Commewijne"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "commewijne",
        "type": "junction",
        "targetCourseId": "suriname",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "commewijne",
        "sourceSvgId": "commewijne--axe",
        "extremite": "start",
        "targetCourseId": "marrawini",
        "targetSvgId": "marrawini--surface",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "commewijne",
        "sourceSvgId": "commewijne--axe",
        "extremite": "end",
        "targetCourseId": "suriname",
        "targetSvgId": "suriname--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "congo": {
    "name": "Rio Congo",
    "branches": [
      {
        "courseId": "congo",
        "name": "Rio Congo",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "congo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "congo",
        "type": "sea",
        "cellKey": "107_84",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "cooper": {
    "name": "Cooper River",
    "branches": [
      {
        "courseId": "cooper",
        "name": "Cooper River",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cooper--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "cooper",
        "type": "junction",
        "targetCourseId": "charleston-harbor",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "cooper",
        "sourceSvgId": "cooper--axe",
        "extremite": "end",
        "targetCourseId": "charleston-harbor",
        "targetSvgId": "charleston-harbor--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "copanama": {
    "name": "Copanama",
    "branches": [
      {
        "courseId": "copanama",
        "name": "Copanama",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "copanama--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "copanama-b",
        "name": "Copanama",
        "branch": "b",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "copanama-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "copanama",
        "type": "sea",
        "cellKey": "106_164",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "copanama-b",
        "type": "junction",
        "targetCourseId": "marateka-b",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "copanama-b",
        "sourceSvgId": "copanama-b--axe",
        "extremite": "start",
        "targetCourseId": "copanama",
        "targetSvgId": "copanama--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "copanama-b",
        "sourceSvgId": "copanama-b--axe",
        "extremite": "end",
        "targetCourseId": "marateka-b",
        "targetSvgId": "marateka-b--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "coqueto": {
    "name": "Rio Coqueto",
    "branches": [
      {
        "courseId": "coqueto",
        "name": "Rio Coqueto",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "coqueto--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "coqueto-b",
        "name": "Rio Coqueto",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "coqueto-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "coqueto",
        "type": "sea",
        "cellKey": "98_78",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "coqueto-b",
        "type": "junction",
        "targetCourseId": "coqueto",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "coqueto-b",
        "sourceSvgId": "coqueto-b--axe",
        "extremite": "end",
        "targetCourseId": "coqueto",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "corobana": {
    "name": "Rio Corobana",
    "branches": [
      {
        "courseId": "corobana",
        "name": "Rio Corobana",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "corobana--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "corobana",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "corobana",
        "sourceSvgId": "corobana--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "corretine": {
    "name": "Corentyne",
    "branches": [
      {
        "courseId": "corretine",
        "name": "Corentyne",
        "branch": "main",
        "cellCount": 13,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "multiple"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "corretine--axe",
            "geometry": "axe"
          },
          {
            "id": "corretine--surface",
            "geometry": "surface",
            "featureName": "Corentyne"
          }
        ]
      },
      {
        "courseId": "corretine-b",
        "name": "Corentyne",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "corretine-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "corretine-c",
        "name": "Corentyne",
        "branch": "c",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "corretine-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 17,
    "outlets": [
      {
        "courseId": "corretine",
        "type": "sea",
        "cellKey": "107_161",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "corretine",
        "type": "sea",
        "cellKey": "107_160",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "coyrama": {
    "name": "Rio Coyrama",
    "branches": [
      {
        "courseId": "coyrama",
        "name": "Rio Coyrama",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "coyrama--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "coyrama-b",
        "name": "Rio Coyrama",
        "branch": "b",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "coyrama-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "coyrama",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      },
      {
        "courseId": "coyrama-b",
        "type": "junction",
        "targetCourseId": "coyrama",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "coyrama",
        "sourceSvgId": "coyrama--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-aval",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "coyrama-b",
        "sourceSvgId": "coyrama-b--axe",
        "extremite": "end",
        "targetCourseId": "coyrama",
        "targetSvgId": "coyrama--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "coyuquilla": {
    "name": "Rio Coyuquilla",
    "branches": [
      {
        "courseId": "coyuquilla",
        "name": "Rio Coyuquilla",
        "branch": "main",
        "cellCount": 11,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "coyuquilla--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 11,
    "outlets": [
      {
        "courseId": "coyuquilla",
        "type": "sea",
        "cellKey": "66_14",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "cuyutlan": {
    "name": "Rio de Cuyutlán",
    "branches": [
      {
        "courseId": "cuyutlan",
        "name": "Rio de Cuyutlán",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "cuyutlan--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "cuyutlan",
        "type": "sea",
        "cellKey": "59_5",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "david": {
    "name": "Rio David",
    "branches": [
      {
        "courseId": "david",
        "name": "Rio David",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "david--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "david",
        "type": "sea",
        "cellKey": "102_71",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "de-aluerado": {
    "name": "Rio de Aluerado",
    "branches": [
      {
        "courseId": "de-aluerado",
        "name": "Rio de Aluerado",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-aluerado--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "de-aluerado",
        "type": "sea",
        "cellKey": "63_27",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "de-carare": {
    "name": "Rio de Carare",
    "branches": [
      {
        "courseId": "de-carare",
        "name": "Rio de Carare",
        "branch": "main",
        "cellCount": 17,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-carare--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "de-carare-b",
        "name": "Rio de Carare",
        "branch": "b",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-carare-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 21,
    "outlets": [
      {
        "courseId": "de-carare",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena",
        "source": "svg-declaration"
      },
      {
        "courseId": "de-carare-b",
        "type": "junction",
        "targetCourseId": "de-carare",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "de-carare",
        "sourceSvgId": "de-carare--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "de-carare-b",
        "sourceSvgId": "de-carare-b--axe",
        "extremite": "end",
        "targetCourseId": "de-carare",
        "targetSvgId": "de-carare--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "de-costaricha": {
    "name": "Rio de Costaricha",
    "branches": [
      {
        "courseId": "de-costaricha",
        "name": "Rio de Costaricha",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-costaricha--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "de-costaricha",
        "type": "junction",
        "targetCourseId": "colorado",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "de-costaricha",
        "sourceSvgId": "de-costaricha--axe",
        "extremite": "end",
        "targetCourseId": "colorado",
        "targetSvgId": "colorado--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "de-los-redes": {
    "name": "Rio de los Redes",
    "branches": [
      {
        "courseId": "de-los-redes",
        "name": "Rio de los Redes",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-los-redes--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "de-los-redes",
        "type": "sea",
        "cellKey": "106_90",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "de-los-yopes": {
    "name": "Rio de los Yopes",
    "branches": [
      {
        "courseId": "de-los-yopes",
        "name": "Rio de los Yopes",
        "branch": "main",
        "cellCount": 24,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-los-yopes--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 24,
    "outlets": [
      {
        "courseId": "de-los-yopes",
        "type": "sea",
        "cellKey": "70_17",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "de-medelin": {
    "name": "Rio de Medelin",
    "branches": [
      {
        "courseId": "de-medelin",
        "name": "Rio de Medelin",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-medelin--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "de-medelin",
        "type": "sea",
        "cellKey": "62_26",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "de-vera-cruz": {
    "name": "Rio de Vera Cruz",
    "branches": [
      {
        "courseId": "de-vera-cruz",
        "name": "Rio de Vera Cruz",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "de-vera-cruz--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "de-vera-cruz",
        "type": "sea",
        "cellKey": "61_23",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "del-canaveral": {
    "name": "Rio del Canaveral",
    "branches": [
      {
        "courseId": "del-canaveral",
        "name": "Rio del Canaveral",
        "branch": "main",
        "cellCount": 12,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "del-canaveral--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 12,
    "outlets": [
      {
        "courseId": "del-canaveral",
        "type": "sea",
        "cellKey": "17_50",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "del-spirito-sancto": {
    "name": "Rio del Spirito Sancto",
    "branches": [
      {
        "courseId": "del-spirito-sancto",
        "name": "Rio del Spirito Sancto",
        "branch": "main",
        "cellCount": 14,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "del-spirito-sancto--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 14,
    "outlets": [
      {
        "courseId": "del-spirito-sancto",
        "type": "sea",
        "cellKey": "18_70",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "dulce": {
    "name": "Rio Dulce",
    "branches": [
      {
        "courseId": "dulce",
        "name": "Rio Dulce",
        "branch": "main",
        "cellCount": 15,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "dulce--axe-amont-izabal",
            "geometry": "axe"
          },
          {
            "id": "dulce--axe-aval-golfete",
            "geometry": "axe"
          },
          {
            "id": "dulce--axe-izabal-golfete",
            "geometry": "axe"
          },
          {
            "id": "dulce--surface-el-golfete",
            "geometry": "surface",
            "featureName": "El Golfete"
          },
          {
            "id": "dulce--surface-izabal",
            "geometry": "surface",
            "featureName": "Lago de Izabal"
          }
        ]
      }
    ],
    "cellCount": 15,
    "outlets": [
      {
        "courseId": "dulce",
        "type": "sea",
        "cellKey": "74_45",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "dulce-1": {
    "name": "Rio Dulce",
    "branches": [
      {
        "courseId": "dulce-1",
        "name": "Rio Dulce",
        "branch": "1",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "dulce-1--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "dulce-1",
        "type": "junction",
        "targetCourseId": "dulce",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "dulce-1",
        "sourceSvgId": "dulce-1--axe",
        "extremite": "end",
        "targetCourseId": "dulce",
        "targetSvgId": "dulce--axe-amont-izabal",
        "status": "declaree"
      }
    ]
  },
  "dulce-2": {
    "name": "Rio Dulce",
    "branches": [
      {
        "courseId": "dulce-2",
        "name": "Rio Dulce",
        "branch": "2",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "dulce-2--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "dulce-2",
        "type": "junction",
        "targetCourseId": "dulce",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "dulce-2",
        "sourceSvgId": "dulce-2--axe",
        "extremite": "end",
        "targetCourseId": "dulce",
        "targetSvgId": "dulce--axe-amont-izabal",
        "status": "declaree"
      }
    ]
  },
  "dulce-3": {
    "name": "Rio Dulce",
    "branches": [
      {
        "courseId": "dulce-3",
        "name": "Rio Dulce",
        "branch": "3",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "dulce-3--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "dulce-3",
        "type": "junction",
        "targetCourseId": "dulce",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "dulce-3",
        "sourceSvgId": "dulce-3--axe",
        "extremite": "end",
        "targetCourseId": "dulce",
        "targetSvgId": "dulce--axe-amont-izabal",
        "status": "declaree"
      }
    ]
  },
  "dulce-4": {
    "name": "Rio Dulce",
    "branches": [
      {
        "courseId": "dulce-4",
        "name": "Rio Dulce",
        "branch": "4",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "dulce-4--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "dulce-4",
        "type": "junction",
        "targetCourseId": "dulce",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "dulce-4",
        "sourceSvgId": "dulce-4--axe",
        "extremite": "end",
        "targetCourseId": "dulce",
        "targetSvgId": "dulce--axe-amont-izabal",
        "status": "declaree"
      }
    ]
  },
  "dulce-5": {
    "name": "Rio Dulce",
    "branches": [
      {
        "courseId": "dulce-5",
        "name": "Rio Dulce",
        "branch": "5",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "dulce-5--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "dulce-5",
        "type": "junction",
        "targetCourseId": "dulce",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "dulce-5",
        "sourceSvgId": "dulce-5--axe",
        "extremite": "end",
        "targetCourseId": "dulce",
        "targetSvgId": "dulce--axe-izabal-golfete",
        "status": "declaree-verifiee"
      }
    ]
  },
  "escambia": {
    "name": "Rio Escambia",
    "branches": [
      {
        "courseId": "escambia",
        "name": "Rio Escambia",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "escambia--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "escambia",
        "type": "sea",
        "cellKey": "19_35",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "essequebe": {
    "name": "Essequibo",
    "branches": [
      {
        "courseId": "essequebe",
        "name": "Essequibo",
        "branch": "main",
        "cellCount": 15,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "essequebe--axe",
            "geometry": "axe"
          },
          {
            "id": "essequebe--surface",
            "geometry": "surface",
            "featureName": "Essequibo"
          }
        ]
      }
    ],
    "cellCount": 15,
    "outlets": [
      {
        "courseId": "essequebe",
        "type": "sea",
        "cellKey": "105_158",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "europa": {
    "name": "Rio Europa",
    "branches": [
      {
        "courseId": "europa",
        "name": "Rio Europa",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "europa--axe",
            "geometry": "axe"
          }
        ],
        "modernNames": [
          "Caño Manamo"
        ]
      }
    ],
    "cellCount": 10,
    "outlets": [
      {
        "courseId": "europa",
        "type": "sea",
        "cellKey": "98_147",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "five-fathom-creek": {
    "name": "Five Fathom Creek",
    "branches": [
      {
        "courseId": "five-fathom-creek",
        "name": "Five Fathom Creek",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "five-fathom-creek--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "five-fathom-creek",
        "type": "sea",
        "cellKey": "10_90",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "flores": {
    "name": "Rio Flores",
    "branches": [
      {
        "courseId": "flores",
        "name": "Rio Flores",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "flores--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 9,
    "outlets": [
      {
        "courseId": "flores",
        "type": "sea",
        "cellKey": "17_52",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "folly": {
    "name": "Folly River",
    "branches": [
      {
        "courseId": "folly",
        "name": "Folly River",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "folly--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "folly",
        "type": "sea",
        "cellKey": "12_88",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "folly",
        "sourceSvgId": "folly--axe",
        "extremite": "start",
        "targetCourseId": "charleston-harbor",
        "targetSvgId": "charleston-harbor--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "galer": {
    "name": "Rio Galer",
    "branches": [
      {
        "courseId": "galer",
        "name": "Rio Galer",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "galer--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "galer",
        "type": "sea",
        "cellKey": "72_26",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "granda": {
    "name": "Rio Granda",
    "branches": [
      {
        "courseId": "granda",
        "name": "Rio Granda",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "granda--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "granda",
        "type": "sea",
        "cellKey": "74_62",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "grande-de-cocle": {
    "name": "Rio Grande de Coclé",
    "branches": [
      {
        "courseId": "grande-de-cocle",
        "name": "Rio Grande de Coclé",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-cocle--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "grande-de-cocle",
        "type": "sea",
        "cellKey": "104_78",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "grande-de-la-madalena": {
    "name": "Rio Grande de la Madalena",
    "branches": [
      {
        "courseId": "grande-de-la-madalena",
        "name": "Rio Grande de la Madalena",
        "branch": "main",
        "cellCount": 32,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "grande-de-la-madalena--axe",
            "geometry": "axe"
          },
          {
            "id": "grande-de-la-madalena--surface",
            "geometry": "surface",
            "featureName": "Rio Grande de la Madalena"
          },
          {
            "id": "grande-de-la-madalena--surface-2",
            "geometry": "surface",
            "featureName": "Rio Grande de la Madalena — largeur"
          }
        ]
      },
      {
        "courseId": "grande-de-la-madalena-b",
        "name": "Rio Grande de la Madalena",
        "branch": "b",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-la-madalena-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "grande-de-la-madalena-c",
        "name": "Rio Grande de la Madalena",
        "branch": "c",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-la-madalena-c--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "grande-de-la-madalena-d",
        "name": "Rio Grande de la Madalena",
        "branch": "d",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-la-madalena-d--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "grande-de-la-madalena-e",
        "name": "Rio Grande de la Madalena",
        "branch": "e",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-la-madalena-e--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 50,
    "outlets": [
      {
        "courseId": "grande-de-la-madalena",
        "type": "sea",
        "cellKey": "92_100",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "grande-de-la-madalena-b",
        "type": "sea",
        "cellKey": "91_103",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "grande-de-la-madalena-c",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena",
        "source": "svg-declaration"
      },
      {
        "courseId": "grande-de-la-madalena-d",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena",
        "source": "svg-declaration"
      },
      {
        "courseId": "grande-de-la-madalena-e",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena-d",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "grande-de-la-madalena-b",
        "sourceSvgId": "grande-de-la-madalena-b--axe",
        "extremite": "start",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "grande-de-la-madalena-c",
        "sourceSvgId": "grande-de-la-madalena-c--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "grande-de-la-madalena-d",
        "sourceSvgId": "grande-de-la-madalena-d--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "grande-de-la-madalena-e",
        "sourceSvgId": "grande-de-la-madalena-e--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena-d",
        "targetSvgId": "grande-de-la-madalena-d--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "grande-de-santa-martha": {
    "name": "Rio Grande de Santa Martha",
    "branches": [
      {
        "courseId": "grande-de-santa-martha",
        "name": "Rio Grande de Santa Martha",
        "branch": "main",
        "cellCount": 19,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-santa-martha--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "grande-de-santa-martha-b",
        "name": "Rio Grande de Santa Martha",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-de-santa-martha-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 21,
    "outlets": [
      {
        "courseId": "grande-de-santa-martha",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena",
        "source": "svg-declaration"
      },
      {
        "courseId": "grande-de-santa-martha-b",
        "type": "junction",
        "targetCourseId": "grande-de-santa-martha",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "grande-de-santa-martha",
        "sourceSvgId": "grande-de-santa-martha--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "grande-de-santa-martha-b",
        "sourceSvgId": "grande-de-santa-martha-b--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-santa-martha",
        "targetSvgId": "grande-de-santa-martha--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "grande-del-darien": {
    "name": "Rio Grande del Darien",
    "branches": [
      {
        "courseId": "grande-del-darien",
        "name": "Rio Grande del Darien",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "grande-del-darien--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 10,
    "outlets": [
      {
        "courseId": "grande-del-darien",
        "type": "sea",
        "cellKey": "108_90",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "green-creek": {
    "name": "Green Creek",
    "branches": [
      {
        "courseId": "green-creek",
        "name": "Green Creek",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "green-creek--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "green-creek",
        "type": "junction",
        "targetCourseId": "folly",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "green-creek",
        "sourceSvgId": "green-creek--axe",
        "extremite": "start",
        "targetCourseId": "stono",
        "targetSvgId": "stono--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "green-creek",
        "sourceSvgId": "green-creek--axe",
        "extremite": "end",
        "targetCourseId": "folly",
        "targetSvgId": "folly--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "guaiapo": {
    "name": "Rio Guaiapo",
    "branches": [
      {
        "courseId": "guaiapo",
        "name": "Rio Guaiapo",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "guaiapo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "guaiapo",
        "type": "junction",
        "targetCourseId": "granda",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "guaiapo",
        "sourceSvgId": "guaiapo--axe",
        "extremite": "end",
        "targetCourseId": "granda",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "guazacoalco-ou-guashigwalp": {
    "name": "Rio Guazacoalco",
    "branches": [
      {
        "courseId": "guazacoalco-ou-guashigwalp",
        "name": "Rio Guazacoalco",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "guazacoalco-ou-guashigwalp--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "guazacoalco-ou-guashigwalp",
        "type": "sea",
        "cellKey": "66_33",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "indio": {
    "name": "Rio Indio",
    "branches": [
      {
        "courseId": "indio",
        "name": "Rio Indio",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "indio--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "indio",
        "type": "junction",
        "targetCourseId": "chagre",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "indio",
        "sourceSvgId": "indio--axe",
        "extremite": "end",
        "targetCourseId": "chagre",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "jiboa": {
    "name": "Rio Jiboa",
    "branches": [
      {
        "courseId": "jiboa",
        "name": "Rio Jiboa",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "jiboa--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "jiboa",
        "type": "sea",
        "cellKey": "84_39",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "lac-de-caslipa": {
    "name": "Lac de Caslipa",
    "branches": [
      {
        "courseId": "lac-de-caslipa",
        "name": "Lac de Caslipa",
        "branch": "main",
        "cellCount": 19,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "lac-de-caslipa--surface",
            "geometry": "surface",
            "featureName": "Lac de Caslipa"
          }
        ]
      }
    ],
    "cellCount": 19,
    "outlets": [],
    "relations": []
  },
  "lac-de-mexico": {
    "name": "Lac de Mexico",
    "branches": [
      {
        "courseId": "lac-de-mexico",
        "name": "Lac de Mexico",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "lac-de-mexico--surface",
            "geometry": "surface",
            "featureName": "Lac de Mexico"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [],
    "relations": []
  },
  "lac-maracaibo": {
    "name": "Lac Maracaibo",
    "branches": [
      {
        "courseId": "lac-maracaibo",
        "name": "Lac Maracaibo",
        "branch": "main",
        "cellCount": 19,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "lac-maracaibo--surface",
            "geometry": "surface",
            "featureName": "Lac Maracaibo"
          }
        ]
      }
    ],
    "cellCount": 19,
    "outlets": [
      {
        "courseId": "lac-maracaibo",
        "type": "sea",
        "cellKey": "93_119",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "lac-nicaragua": {
    "name": "Lac Nicaragua",
    "branches": [
      {
        "courseId": "lac-nicaragua",
        "name": "Lac Nicaragua",
        "branch": "main",
        "cellCount": 46,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "lac-nicaragua--surface",
            "geometry": "surface",
            "featureName": "Lac Nicaragua"
          }
        ]
      }
    ],
    "cellCount": 46,
    "outlets": [],
    "relations": []
  },
  "lac-nicaragua-bras-1": {
    "name": "Affluent du lac Nicaragua",
    "branches": [
      {
        "courseId": "lac-nicaragua-bras-1",
        "name": "Affluent du lac Nicaragua",
        "branch": "bras-1",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "lac-nicaragua-bras-1--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [],
    "relations": []
  },
  "lac-nicaragua-bras-2": {
    "name": "Affluent du lac Nicaragua",
    "branches": [
      {
        "courseId": "lac-nicaragua-bras-2",
        "name": "Affluent du lac Nicaragua",
        "branch": "bras-2",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "lac-nicaragua-bras-2--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [],
    "relations": []
  },
  "lac-nicaragua-bras-3": {
    "name": "Affluent du lac Nicaragua",
    "branches": [
      {
        "courseId": "lac-nicaragua-bras-3",
        "name": "Affluent du lac Nicaragua",
        "branch": "bras-3",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "lac-nicaragua-bras-3--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [],
    "relations": []
  },
  "lac-nicaragua-bras-4": {
    "name": "Affluent du lac Nicaragua",
    "branches": [
      {
        "courseId": "lac-nicaragua-bras-4",
        "name": "Affluent du lac Nicaragua",
        "branch": "bras-4",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "lac-nicaragua-bras-4--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [],
    "relations": []
  },
  "lac-nicaragua-bras-5": {
    "name": "Affluent du lac Nicaragua",
    "branches": [
      {
        "courseId": "lac-nicaragua-bras-5",
        "name": "Affluent du lac Nicaragua",
        "branch": "bras-5",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "lac-nicaragua-bras-5--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [],
    "relations": []
  },
  "laguna-termina": {
    "name": "Laguna Termina",
    "branches": [
      {
        "courseId": "laguna-termina",
        "name": "Laguna Termina",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "multiple"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "laguna-termina--surface",
            "geometry": "surface",
            "featureName": "Laguna Termina"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "laguna-termina",
        "type": "sea",
        "cellKey": "67_41",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "laguna-termina",
        "type": "sea",
        "cellKey": "66_42",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "laguna-termina",
        "type": "sea",
        "cellKey": "66_41",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "lempa": {
    "name": "Rio Lempa",
    "branches": [
      {
        "courseId": "lempa",
        "name": "Rio Lempa",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "lempa--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "lempa",
        "type": "sea",
        "cellKey": "86_42",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "marateka": {
    "name": "Marateka",
    "branches": [
      {
        "courseId": "marateka",
        "name": "Marateka",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "marateka--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "marateka-b",
        "name": "Marateka",
        "branch": "b",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "marateka-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 10,
    "outlets": [
      {
        "courseId": "marateka",
        "type": "sea",
        "cellKey": "107_162",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "marateka-b",
        "type": "junction",
        "targetCourseId": "marateka",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "marateka-b",
        "sourceSvgId": "marateka-b--axe",
        "extremite": "end",
        "targetCourseId": "marateka",
        "targetSvgId": "marateka--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "maritere": {
    "name": "Rio Maritere",
    "branches": [
      {
        "courseId": "maritere",
        "name": "Rio Maritere",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "maritere--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "maritere",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "maritere",
        "sourceSvgId": "maritere--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "marpequeue": {
    "name": "Marpequeue",
    "branches": [
      {
        "courseId": "marpequeue",
        "name": "Marpequeue",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "marpequeue--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "marpequeue",
        "type": "sea",
        "cellKey": "14_43",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "marrawini": {
    "name": "Marrawini",
    "branches": [
      {
        "courseId": "marrawini",
        "name": "Marrawini",
        "branch": "main",
        "cellCount": 16,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "marrawini--axe",
            "geometry": "axe"
          },
          {
            "id": "marrawini--surface",
            "geometry": "surface",
            "featureName": "Marrawini"
          }
        ]
      },
      {
        "courseId": "marrawini-b",
        "name": "Marrawini [B]",
        "branch": "b",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "marrawini-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 17,
    "outlets": [
      {
        "courseId": "marrawini",
        "type": "sea",
        "cellKey": "106_169",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "marrawini-b",
        "type": "junction",
        "targetCourseId": "marrawini",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "marrawini-b",
        "sourceSvgId": "marrawini-b--axe",
        "extremite": "end",
        "targetCourseId": "marrawini",
        "targetSvgId": "marrawini--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "maryowapaneko": {
    "name": "Maryowapaneko",
    "branches": [
      {
        "courseId": "maryowapaneko",
        "name": "Maryowapaneko",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "maryowapaneko--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "maryowapaneko-b",
        "name": "Maryowapaneko",
        "branch": "b",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "maryowapaneko-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "maryowapaneko",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      },
      {
        "courseId": "maryowapaneko-b",
        "type": "junction",
        "targetCourseId": "maryowapaneko",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "maryowapaneko",
        "sourceSvgId": "maryowapaneko--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-aval",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "maryowapaneko-b",
        "sourceSvgId": "maryowapaneko-b--axe",
        "extremite": "end",
        "targetCourseId": "maryowapaneko",
        "targetSvgId": "maryowapaneko--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "matapec": {
    "name": "Rio Matapec",
    "branches": [
      {
        "courseId": "matapec",
        "name": "Rio Matapec",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "matapec--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "matapec",
        "type": "sea",
        "cellKey": "70_22",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "may": {
    "name": "Rivière de May",
    "branches": [
      {
        "courseId": "may",
        "name": "Rivière de May",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "may--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "may",
        "type": "sea",
        "cellKey": "20_82",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "meracaybo": {
    "name": "Meracaybo River",
    "branches": [
      {
        "courseId": "meracaybo",
        "name": "Meracaybo River",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "meracaybo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "meracaybo",
        "type": "junction",
        "targetCourseId": "lac-maracaibo",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "meracaybo",
        "sourceSvgId": "meracaybo--axe",
        "extremite": "end",
        "targetCourseId": "lac-maracaibo",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "michataya": {
    "name": "Rio Michataya",
    "branches": [
      {
        "courseId": "michataya",
        "name": "Rio Michataya",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "michataya--axe",
            "geometry": "axe"
          },
          {
            "id": "michataya--surface-amuitan",
            "geometry": "surface",
            "featureName": "Lac Amuitan"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "michataya",
        "type": "sea",
        "cellKey": "80_34",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "mississippi": {
    "name": "Mississippi",
    "branches": [
      {
        "courseId": "mississippi",
        "name": "Mississippi",
        "branch": "main",
        "cellCount": 43,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "multiple"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "mississippi--axe",
            "geometry": "axe"
          },
          {
            "id": "mississippi--surface",
            "geometry": "surface",
            "featureName": "Mississippi"
          },
          {
            "id": "mississippi--surface-2",
            "geometry": "surface",
            "featureName": "Mississippi — largeur"
          }
        ]
      },
      {
        "courseId": "mississippi-b",
        "name": "Mississippi",
        "branch": "b",
        "cellCount": 6,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "mississippi-b--axe",
            "geometry": "axe"
          },
          {
            "id": "mississippi-b--surface",
            "geometry": "surface",
            "featureName": "Mississippi B — largeur"
          }
        ]
      }
    ],
    "cellCount": 47,
    "outlets": [
      {
        "courseId": "mississippi",
        "type": "sea",
        "cellKey": "31_24",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "mississippi",
        "type": "sea",
        "cellKey": "30_25",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "mississippi-b",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "mississippi-b",
        "sourceSvgId": "mississippi-b--axe",
        "extremite": "start",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "mississippi-b",
        "sourceSvgId": "mississippi-b--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      }
    ]
  },
  "n-segovia": {
    "name": "N. Segovia River",
    "branches": [
      {
        "courseId": "n-segovia",
        "name": "N. Segovia River",
        "branch": "main",
        "cellCount": 15,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "n-segovia--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "n-segovia-b",
        "name": "N. Segovia River",
        "branch": "b",
        "cellCount": 9,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "n-segovia-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 22,
    "outlets": [
      {
        "courseId": "n-segovia",
        "type": "junction",
        "targetCourseId": "yare",
        "source": "svg-declaration"
      },
      {
        "courseId": "n-segovia-b",
        "type": "junction",
        "targetCourseId": "n-segovia",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "n-segovia",
        "sourceSvgId": "n-segovia--axe",
        "extremite": "end",
        "targetCourseId": "yare",
        "targetSvgId": "yare--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "n-segovia-b",
        "sourceSvgId": "n-segovia-b--axe",
        "extremite": "end",
        "targetCourseId": "n-segovia",
        "targetSvgId": "n-segovia--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "negro": {
    "name": "Rio Negro",
    "branches": [
      {
        "courseId": "negro",
        "name": "Rio Negro",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "negro--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "negro",
        "type": "sea",
        "cellKey": "104_90",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "nieves": {
    "name": "Rio Nieves",
    "branches": [
      {
        "courseId": "nieves",
        "name": "Rio Nieves",
        "branch": "main",
        "cellCount": 18,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "nieves--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 18,
    "outlets": [
      {
        "courseId": "nieves",
        "type": "sea",
        "cellKey": "18_58",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "ochio": {
    "name": "Ochio River",
    "branches": [
      {
        "courseId": "ochio",
        "name": "Ochio River",
        "branch": "main",
        "cellCount": 25,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ochio--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "ochio-b",
        "name": "Ochio River",
        "branch": "b",
        "cellCount": 15,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ochio-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 38,
    "outlets": [
      {
        "courseId": "ochio",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      },
      {
        "courseId": "ochio-b",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "ochio",
        "sourceSvgId": "ochio--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "ochio-b",
        "sourceSvgId": "ochio-b--axe",
        "extremite": "start",
        "targetCourseId": "ochio",
        "targetSvgId": null,
        "status": "declaree"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "ochio-b",
        "sourceSvgId": "ochio-b--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      }
    ]
  },
  "ochlockonee": {
    "name": "Ochlockonee River",
    "branches": [
      {
        "courseId": "ochlockonee",
        "name": "Ochlockonee River",
        "branch": "main",
        "cellCount": 12,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ochlockonee--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 12,
    "outlets": [
      {
        "courseId": "ochlockonee",
        "type": "sea",
        "cellKey": "18_64",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "orenoque": {
    "name": "Orénoque",
    "branches": [
      {
        "courseId": "orenoque",
        "name": "Orénoque",
        "branch": "main",
        "cellCount": 40,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "multiple"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "orenoque--axe-amont",
            "geometry": "axe"
          },
          {
            "id": "orenoque--axe-aval",
            "geometry": "axe"
          },
          {
            "id": "orenoque--surface",
            "geometry": "surface",
            "featureName": "Orénoque"
          },
          {
            "id": "orenoque--surface-amont",
            "geometry": "surface",
            "featureName": "Orénoque — amont"
          },
          {
            "id": "orenoque--surface-aval",
            "geometry": "surface",
            "featureName": "Orénoque — aval"
          }
        ]
      },
      {
        "courseId": "orenoque-b",
        "name": "Orénoque",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "orenoque-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "orenoque-c",
        "name": "Orénoque",
        "branch": "c",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "orenoque-c--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "orenoque-d",
        "name": "Orénoque",
        "branch": "d",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "orenoque-d--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 46,
    "outlets": [
      {
        "courseId": "orenoque",
        "type": "junction",
        "targetCourseId": "lac-de-caslipa",
        "source": "svg-declaration"
      },
      {
        "courseId": "orenoque",
        "type": "sea",
        "cellKey": "100_150",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "orenoque",
        "type": "sea",
        "cellKey": "100_151",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "orenoque",
        "type": "sea",
        "cellKey": "100_152",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "orenoque",
        "type": "sea",
        "cellKey": "100_153",
        "source": "ocean-reconcilie"
      },
      {
        "courseId": "orenoque-b",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      },
      {
        "courseId": "orenoque-c",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      },
      {
        "courseId": "orenoque-d",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "orenoque",
        "sourceSvgId": "orenoque--axe-amont",
        "extremite": "end",
        "targetCourseId": "lac-de-caslipa",
        "targetSvgId": "lac-de-caslipa--surface",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "orenoque",
        "sourceSvgId": "orenoque--axe-aval",
        "extremite": "start",
        "targetCourseId": "lac-de-caslipa",
        "targetSvgId": "lac-de-caslipa--surface",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "orenoque-b",
        "sourceSvgId": "orenoque-b--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-aval",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "orenoque-c",
        "sourceSvgId": "orenoque-c--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-aval",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "orenoque-d",
        "sourceSvgId": "orenoque-d--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--axe-aval",
        "status": "declaree-verifiee"
      }
    ]
  },
  "ostras": {
    "name": "Ostras",
    "branches": [
      {
        "courseId": "ostras",
        "name": "Ostras",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ostras--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "ostras",
        "type": "sea",
        "cellKey": "16_40",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "ouachita": {
    "name": "Rivière Ouachita",
    "branches": [
      {
        "courseId": "ouachita",
        "name": "Rivière Ouachita",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ouachita--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "ouachita",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "ouachita",
        "sourceSvgId": "ouachita--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      }
    ]
  },
  "ovarabiche": {
    "name": "Rio Ovarabiche",
    "branches": [
      {
        "courseId": "ovarabiche",
        "name": "Rio Ovarabiche",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "ovarabiche--axe",
            "geometry": "axe"
          }
        ],
        "modernNames": [
          "Caño Guariquén"
        ]
      }
    ],
    "cellCount": 10,
    "outlets": [
      {
        "courseId": "ovarabiche",
        "type": "sea",
        "cellKey": "96_145",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "palmas-dos-bogas": {
    "name": "Rio Palmas dos Bogas",
    "branches": [
      {
        "courseId": "palmas-dos-bogas",
        "name": "Rio Palmas dos Bogas",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "palmas-dos-bogas--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "palmas-dos-bogas",
        "type": "sea",
        "cellKey": "66_36",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "panuco": {
    "name": "Rio Pánuco",
    "branches": [
      {
        "courseId": "panuco",
        "name": "Rio Pánuco",
        "branch": "main",
        "cellCount": 26,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "panuco--axe",
            "geometry": "axe"
          },
          {
            "id": "panuco--surface",
            "geometry": "surface",
            "featureName": "Rio Pánuco"
          }
        ]
      },
      {
        "courseId": "panuco-b",
        "name": "Rio Pánuco",
        "branch": "b",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "panuco-b--axe",
            "geometry": "axe"
          },
          {
            "id": "panuco-b--surface-1",
            "geometry": "surface",
            "featureName": "Rio Pánuco"
          },
          {
            "id": "panuco-b--surface-2",
            "geometry": "surface",
            "featureName": "Rio Pánuco"
          }
        ]
      },
      {
        "courseId": "panuco-c",
        "name": "Rio Pánuco",
        "branch": "c",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "panuco-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 32,
    "outlets": [
      {
        "courseId": "panuco",
        "type": "sea",
        "cellKey": "46_24",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "panuco-b",
        "sourceSvgId": "panuco-b--axe",
        "extremite": "start",
        "targetCourseId": "panuco-b",
        "targetSvgId": "panuco-b--surface-1",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "panuco-b",
        "sourceSvgId": "panuco-b--axe",
        "extremite": "end",
        "targetCourseId": "panuco-b",
        "targetSvgId": "panuco-b--surface-2",
        "status": "declaree-verifiee"
      }
    ]
  },
  "pato": {
    "name": "Rio Pato",
    "branches": [
      {
        "courseId": "pato",
        "name": "Rio Pato",
        "branch": "main",
        "cellCount": 21,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "pato--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "pato-b",
        "name": "Rio Pato",
        "branch": "b",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "pato-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 26,
    "outlets": [
      {
        "courseId": "pato",
        "type": "junction",
        "targetCourseId": "bariquicometo",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "pato",
        "sourceSvgId": "pato--axe",
        "extremite": "end",
        "targetCourseId": "bariquicometo",
        "targetSvgId": "bariquicometo--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "pech": {
    "name": "Rio Pech",
    "branches": [
      {
        "courseId": "pech",
        "name": "Rio Pech",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "pech--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "pech-b",
        "name": "Rio Pech",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "pech-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 11,
    "outlets": [
      {
        "courseId": "pech",
        "type": "sea",
        "cellKey": "75_45",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "pech-b",
        "type": "junction",
        "targetCourseId": "pech",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "pech-b",
        "sourceSvgId": "pech-b--axe",
        "extremite": "end",
        "targetCourseId": "pech",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "perdido": {
    "name": "Perdido",
    "branches": [
      {
        "courseId": "perdido",
        "name": "Perdido",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "perdido--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "perdido",
        "type": "sea",
        "cellKey": "20_34",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "poumaron": {
    "name": "Pomeroon",
    "branches": [
      {
        "courseId": "poumaron",
        "name": "Pomeroon",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "poumaron--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "poumaron",
        "type": "sea",
        "cellKey": "103_157",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "quemades": {
    "name": "Rio Quemades",
    "branches": [
      {
        "courseId": "quemades",
        "name": "Rio Quemades",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "quemades--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "quemades",
        "type": "sea",
        "cellKey": "96_73",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "rat-island-creek": {
    "name": "Rat Island Creek",
    "branches": [
      {
        "courseId": "rat-island-creek",
        "name": "Rat Island Creek",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "rat-island-creek--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "rat-island-creek",
        "type": "sea",
        "cellKey": "11_88",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "rat-island-creek",
        "sourceSvgId": "rat-island-creek--axe",
        "extremite": "start",
        "targetCourseId": "folly",
        "targetSvgId": "folly--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "riviere-aux-vaches": {
    "name": "Rivière aux Vaches",
    "branches": [
      {
        "courseId": "riviere-aux-vaches",
        "name": "Rivière aux Vaches",
        "branch": "main",
        "cellCount": 18,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "riviere-aux-vaches--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 18,
    "outlets": [
      {
        "courseId": "riviere-aux-vaches",
        "type": "sea",
        "cellKey": "35_24",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "sabana": {
    "name": "Rio de la Sabana",
    "branches": [
      {
        "courseId": "sabana",
        "name": "Rio de la Sabana",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sabana--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 9,
    "outlets": [
      {
        "courseId": "sabana",
        "type": "sea",
        "cellKey": "70_19",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "sablomuere": {
    "name": "Rivière Sablomuere",
    "branches": [
      {
        "courseId": "sablomuere",
        "name": "Rivière Sablomuere",
        "branch": "main",
        "cellCount": 19,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sablomuere--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "sablomuere-b",
        "name": "Rivière Sablomuere",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sablomuere-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "sablomuere-c",
        "name": "Rivière Sablomuere",
        "branch": "c",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sablomuere-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 21,
    "outlets": [
      {
        "courseId": "sablomuere",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      },
      {
        "courseId": "sablomuere-b",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      },
      {
        "courseId": "sablomuere-c",
        "type": "junction",
        "targetCourseId": "mississippi",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "sablomuere",
        "sourceSvgId": "sablomuere--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "sablomuere-b",
        "sourceSvgId": "sablomuere-b--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "sablomuere-c",
        "sourceSvgId": "sablomuere-c--axe",
        "extremite": "end",
        "targetCourseId": "mississippi",
        "targetSvgId": "mississippi--surface-2",
        "status": "declaree-verifiee"
      }
    ]
  },
  "sal": {
    "name": "Rio Sal",
    "branches": [
      {
        "courseId": "sal",
        "name": "Rio Sal",
        "branch": "main",
        "cellCount": 13,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sal--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "sal-b",
        "name": "Rio Sal",
        "branch": "b",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sal-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 16,
    "outlets": [
      {
        "courseId": "sal",
        "type": "sea",
        "cellKey": "76_50",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "sal-b",
        "type": "junction",
        "targetCourseId": "sal",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "sal-b",
        "sourceSvgId": "sal-b--axe",
        "extremite": "end",
        "targetCourseId": "sal",
        "targetSvgId": "sal--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "salinas": {
    "name": "Salinas",
    "branches": [
      {
        "courseId": "salinas",
        "name": "Salinas",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "salinas--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "salinas",
        "type": "sea",
        "cellKey": "76_29",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "sampoval": {
    "name": "Rio Sampoval",
    "branches": [
      {
        "courseId": "sampoval",
        "name": "Rio Sampoval",
        "branch": "main",
        "cellCount": 7,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sampoval--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 7,
    "outlets": [
      {
        "courseId": "sampoval",
        "type": "sea",
        "cellKey": "56_23",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "san-jorge": {
    "name": "Rio San Jorge",
    "branches": [
      {
        "courseId": "san-jorge",
        "name": "Rio San Jorge",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "san-jorge--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "san-jorge",
        "type": "junction",
        "targetCourseId": "grande-de-la-madalena",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "san-jorge",
        "sourceSvgId": "san-jorge--axe",
        "extremite": "end",
        "targetCourseId": "grande-de-la-madalena",
        "targetSvgId": "grande-de-la-madalena--surface-2",
        "status": "declaree-verifiee"
      }
    ]
  },
  "san-juan-monagas": {
    "name": "Rio San Juan (Monagas)",
    "branches": [
      {
        "courseId": "san-juan-monagas",
        "name": "Rio San Juan (Monagas)",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "san-juan-monagas--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "san-juan-monagas",
        "type": "sea",
        "cellKey": "98_145",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "san-pedro": {
    "name": "Rio San Pedro",
    "branches": [
      {
        "courseId": "san-pedro",
        "name": "Rio San Pedro",
        "branch": "main",
        "cellCount": 16,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "san-pedro--axe",
            "geometry": "axe"
          },
          {
            "id": "san-pedro--surface",
            "geometry": "surface",
            "featureName": "Rio San Pedro"
          }
        ]
      },
      {
        "courseId": "san-pedro-b",
        "name": "Rio San Pedro",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "san-pedro-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 17,
    "outlets": [
      {
        "courseId": "san-pedro",
        "type": "sea",
        "cellKey": "53_23",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "san-pedro-y-san-pablo": {
    "name": "San Pedro y San Pablo River",
    "branches": [
      {
        "courseId": "san-pedro-y-san-pablo",
        "name": "San Pedro y San Pablo River",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "san-pedro-y-san-pablo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "san-pedro-y-san-pablo",
        "type": "junction",
        "targetCourseId": "usumacinta",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "san-pedro-y-san-pablo",
        "sourceSvgId": "san-pedro-y-san-pablo--axe",
        "extremite": "end",
        "targetCourseId": "usumacinta",
        "targetSvgId": "usumacinta--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "santa-maria": {
    "name": "S. Maria River",
    "branches": [
      {
        "courseId": "santa-maria",
        "name": "S. Maria River",
        "branch": "main",
        "cellCount": 8,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "santa-maria--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 8,
    "outlets": [
      {
        "courseId": "santa-maria",
        "type": "sea",
        "cellKey": "107_84",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "saramacca": {
    "name": "Rio Saramacca",
    "branches": [
      {
        "courseId": "saramacca",
        "name": "Rio Saramacca",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "saramacca--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "saramacca",
        "type": "sea",
        "cellKey": "107_164",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "sarstun": {
    "name": "Rio Sarstún",
    "branches": [
      {
        "courseId": "sarstun",
        "name": "Rio Sarstún",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sarstun--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "sarstun",
        "type": "sea",
        "cellKey": "72_42",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "sebarrima": {
    "name": "Rio Sebarrima",
    "branches": [
      {
        "courseId": "sebarrima",
        "name": "Rio Sebarrima",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sebarrima--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "sebarrima",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "sebarrima",
        "sourceSvgId": "sebarrima--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "serapique": {
    "name": "Rio Serapique",
    "branches": [
      {
        "courseId": "serapique",
        "name": "Rio Serapique",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "serapique--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [],
    "relations": []
  },
  "sholes": {
    "name": "Sholes",
    "branches": [
      {
        "courseId": "sholes",
        "name": "Sholes",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "sholes--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "sholes",
        "type": "sea",
        "cellKey": "103_84",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "snelo": {
    "name": "Rio Snelo",
    "branches": [
      {
        "courseId": "snelo",
        "name": "Rio Snelo",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "snelo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "snelo",
        "type": "sea",
        "cellKey": "22_33",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "spruyt": {
    "name": "Spruyt",
    "branches": [
      {
        "courseId": "spruyt",
        "name": "Spruyt",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "spruyt--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "spruyt",
        "type": "sea",
        "cellKey": "101_156",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "st-anns": {
    "name": "St Anns",
    "branches": [
      {
        "courseId": "st-anns",
        "name": "St Anns",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "st-anns--axe",
            "geometry": "axe"
          },
          {
            "id": "st-anns--surface",
            "geometry": "surface",
            "featureName": "St Anns"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "st-anns",
        "type": "sea",
        "cellKey": "66_35",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "st-marks": {
    "name": "St Marks River",
    "branches": [
      {
        "courseId": "st-marks",
        "name": "St Marks River",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "st-marks--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 10,
    "outlets": [
      {
        "courseId": "st-marks",
        "type": "sea",
        "cellKey": "17_66",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "stono": {
    "name": "Stono River",
    "branches": [
      {
        "courseId": "stono",
        "name": "Stono River",
        "branch": "main",
        "cellCount": 5,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "stono--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 5,
    "outlets": [
      {
        "courseId": "stono",
        "type": "sea",
        "cellKey": "12_87",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "subutla": {
    "name": "Subutla",
    "branches": [
      {
        "courseId": "subutla",
        "name": "Subutla",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "subutla--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "subutla",
        "type": "sea",
        "cellKey": "60_8",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "suere-ou-blewfield": {
    "name": "Suere",
    "branches": [
      {
        "courseId": "suere-ou-blewfield",
        "name": "Suere",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "suere-ou-blewfield--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "suere-ou-blewfield",
        "type": "sea",
        "cellKey": "94_71",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "suriname": {
    "name": "Suriname",
    "branches": [
      {
        "courseId": "suriname",
        "name": "Suriname",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "suriname--axe",
            "geometry": "axe"
          },
          {
            "id": "suriname--surface",
            "geometry": "surface",
            "featureName": "Suriname"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "suriname",
        "type": "sea",
        "cellKey": "106_166",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "tabasco": {
    "name": "Rio Tabasco",
    "branches": [
      {
        "courseId": "tabasco",
        "name": "Rio Tabasco",
        "branch": "main",
        "cellCount": 14,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tabasco--axe",
            "geometry": "axe"
          }
        ],
        "modernNames": [
          "Rio Grijalva"
        ]
      },
      {
        "courseId": "tabasco-b",
        "name": "Rio Tabasco",
        "branch": "b",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tabasco-b--axe",
            "geometry": "axe"
          }
        ],
        "modernNames": [
          "Rio Grijalva"
        ]
      },
      {
        "courseId": "tabasco-c",
        "name": "Rio Tabasco",
        "branch": "c",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tabasco-c--axe",
            "geometry": "axe"
          }
        ],
        "modernNames": [
          "Rio Grijalva"
        ]
      }
    ],
    "cellCount": 16,
    "outlets": [
      {
        "courseId": "tabasco",
        "type": "sea",
        "cellKey": "66_39",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "tabasco-b",
        "type": "junction",
        "targetCourseId": "tabasco",
        "source": "svg-declaration"
      },
      {
        "courseId": "tabasco-c",
        "type": "junction",
        "targetCourseId": "tabasco",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "tabasco-b",
        "sourceSvgId": "tabasco-b--axe",
        "extremite": "end",
        "targetCourseId": "tabasco",
        "targetSvgId": "tabasco--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "tabasco-c",
        "sourceSvgId": "tabasco-c--axe",
        "extremite": "end",
        "targetCourseId": "tabasco",
        "targetSvgId": "tabasco--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "talamanca": {
    "name": "Rio Talamanca",
    "branches": [
      {
        "courseId": "talamanca",
        "name": "Rio Talamanca",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "talamanca--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "talamanca",
        "type": "sea",
        "cellKey": "95_72",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "tamesi": {
    "name": "Rio Tamesí",
    "branches": [
      {
        "courseId": "tamesi",
        "name": "Rio Tamesí",
        "branch": "main",
        "cellCount": 16,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "tamesi--axe",
            "geometry": "axe"
          },
          {
            "id": "tamesi--surface",
            "geometry": "surface",
            "featureName": "Rio Tamesí"
          }
        ]
      }
    ],
    "cellCount": 16,
    "outlets": [
      {
        "courseId": "tamesi",
        "type": "sea",
        "cellKey": "44_24",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "testa": {
    "name": "Rio Testa",
    "branches": [
      {
        "courseId": "testa",
        "name": "Rio Testa",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "testa--axe",
            "geometry": "axe"
          }
        ],
        "modernNames": [
          "Rio Chiquito"
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "testa",
        "type": "sea",
        "cellKey": "93_48",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "tispe": {
    "name": "Rio Tispe",
    "branches": [
      {
        "courseId": "tispe",
        "name": "Rio Tispe",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tispe--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "tispe",
        "type": "sea",
        "cellKey": "50_23",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "tondelo": {
    "name": "Tondelo",
    "branches": [
      {
        "courseId": "tondelo",
        "name": "Tondelo",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tondelo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "tondelo",
        "type": "sea",
        "cellKey": "66_34",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "trigu": {
    "name": "Rio Trigu",
    "branches": [
      {
        "courseId": "trigu",
        "name": "Rio Trigu",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "trigu--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "trigu",
        "type": "sea",
        "cellKey": "90_69",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "tucuti": {
    "name": "Río Tucutí",
    "branches": [
      {
        "courseId": "tucuti",
        "name": "Río Tucutí",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tucuti--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "tucuti",
        "type": "sea",
        "cellKey": "108_85",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "tuira": {
    "name": "Rio Tuira",
    "branches": [
      {
        "courseId": "tuira",
        "name": "Rio Tuira",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tuira--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "tuira",
        "type": "sea",
        "cellKey": "108_85",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "tuquesa": {
    "name": "Rio Tuquesa",
    "branches": [
      {
        "courseId": "tuquesa",
        "name": "Rio Tuquesa",
        "branch": "main",
        "cellCount": 2,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "tuquesa--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 2,
    "outlets": [
      {
        "courseId": "tuquesa",
        "type": "junction",
        "targetCourseId": "santa-maria",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "tuquesa",
        "sourceSvgId": "tuquesa--axe",
        "extremite": "end",
        "targetCourseId": "santa-maria",
        "targetSvgId": null,
        "status": "declaree"
      }
    ]
  },
  "turbo": {
    "name": "Rio Turbo",
    "branches": [
      {
        "courseId": "turbo",
        "name": "Rio Turbo",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "turbo--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "turbo",
        "type": "sea",
        "cellKey": "107_90",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "uracoa": {
    "name": "Rio Uracoa",
    "branches": [
      {
        "courseId": "uracoa",
        "name": "Rio Uracoa",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "uracoa--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "uracoa",
        "type": "junction",
        "targetCourseId": "europa",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "uracoa",
        "sourceSvgId": "uracoa--axe",
        "extremite": "end",
        "targetCourseId": "europa",
        "targetSvgId": "europa--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "usumacinta": {
    "name": "Rio Usumacinta",
    "branches": [
      {
        "courseId": "usumacinta",
        "name": "Rio Usumacinta",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "usumacinta--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "usumacinta-b",
        "name": "Rio Usumacinta",
        "branch": "b",
        "cellCount": 2,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "usumacinta-b--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "usumacinta-c",
        "name": "Rio Usumacinta",
        "branch": "c",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "usumacinta-c--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 9,
    "outlets": [
      {
        "courseId": "usumacinta",
        "type": "sea",
        "cellKey": "66_40",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "usumacinta-b",
        "type": "junction",
        "targetCourseId": "tabasco",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "usumacinta-b",
        "sourceSvgId": "usumacinta-b--axe",
        "extremite": "start",
        "targetCourseId": "usumacinta",
        "targetSvgId": "usumacinta--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "usumacinta-b",
        "sourceSvgId": "usumacinta-b--axe",
        "extremite": "end",
        "targetCourseId": "tabasco",
        "targetSvgId": "tabasco--axe",
        "status": "declaree-verifiee"
      },
      {
        "type": "declared-contact",
        "sourceCourseId": "usumacinta-c",
        "sourceSvgId": "usumacinta-c--axe",
        "extremite": "start",
        "targetCourseId": "usumacinta",
        "targetSvgId": "usumacinta--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "valladolid": {
    "name": "Rio Valladolid",
    "branches": [
      {
        "courseId": "valladolid",
        "name": "Rio Valladolid",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "valladolid--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "valladolid",
        "type": "sea",
        "cellKey": "59_56",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "varacoyari": {
    "name": "Rio Varacoyari",
    "branches": [
      {
        "courseId": "varacoyari",
        "name": "Rio Varacoyari",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe",
          "surface"
        ],
        "objects": [
          {
            "id": "varacoyari--axe-amont",
            "geometry": "axe"
          },
          {
            "id": "varacoyari--axe-aval",
            "geometry": "axe"
          },
          {
            "id": "varacoyari--surface",
            "geometry": "surface",
            "featureName": "Rio Varacoyari"
          }
        ]
      }
    ],
    "cellCount": 9,
    "outlets": [
      {
        "courseId": "varacoyari",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "varacoyari",
        "sourceSvgId": "varacoyari--axe-aval",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--surface-aval",
        "status": "declaree-verifiee"
      }
    ]
  },
  "veragua": {
    "name": "Rio Veragua",
    "branches": [
      {
        "courseId": "veragua",
        "name": "Rio Veragua",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "veragua--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "veragua",
        "type": "sea",
        "cellKey": "98_74",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "vergues": {
    "name": "Rio Vergues",
    "branches": [
      {
        "courseId": "vergues",
        "name": "Rio Vergues",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "vergues--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "vergues",
        "type": "sea",
        "cellKey": "93_69",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "wando": {
    "name": "Wando River",
    "branches": [
      {
        "courseId": "wando",
        "name": "Wando River",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "wando--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "wando",
        "type": "junction",
        "targetCourseId": "charleston-harbor",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "wando",
        "sourceSvgId": "wando--axe",
        "extremite": "end",
        "targetCourseId": "charleston-harbor",
        "targetSvgId": "charleston-harbor--surface",
        "status": "declaree-verifiee"
      }
    ]
  },
  "waymy": {
    "name": "R. Waymy",
    "branches": [
      {
        "courseId": "waymy",
        "name": "R. Waymy",
        "branch": "main",
        "cellCount": 1,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "waymy--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 1,
    "outlets": [
      {
        "courseId": "waymy",
        "type": "sea",
        "cellKey": "101_156",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "xagua": {
    "name": "Rio Xagua",
    "branches": [
      {
        "courseId": "xagua",
        "name": "Rio Xagua",
        "branch": "main",
        "cellCount": 10,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "xagua--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "xagua-b",
        "name": "Rio Xagua",
        "branch": "b",
        "cellCount": 4,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "xagua-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 13,
    "outlets": [
      {
        "courseId": "xagua",
        "type": "sea",
        "cellKey": "76_56",
        "source": "ocean-a-reconcilier"
      },
      {
        "courseId": "xagua-b",
        "type": "junction",
        "targetCourseId": "xagua",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "xagua-b",
        "sourceSvgId": "xagua-b--axe",
        "extremite": "end",
        "targetCourseId": "xagua",
        "targetSvgId": "xagua--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "yare": {
    "name": "Rio Yare",
    "branches": [
      {
        "courseId": "yare",
        "name": "Rio Yare",
        "branch": "main",
        "cellCount": 22,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "yare--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 22,
    "outlets": [
      {
        "courseId": "yare",
        "type": "sea",
        "cellKey": "85_69",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "yayrepo": {
    "name": "Rio Yayrepo",
    "branches": [
      {
        "courseId": "yayrepo",
        "name": "Rio Yayrepo",
        "branch": "main",
        "cellCount": 9,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "yayrepo--axe",
            "geometry": "axe"
          }
        ]
      },
      {
        "courseId": "yayrepo-b",
        "name": "Rio Yayrepo",
        "branch": "b",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "yayrepo-b--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 11,
    "outlets": [
      {
        "courseId": "yayrepo",
        "type": "sea",
        "cellKey": "87_68",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "yellow": {
    "name": "Yellow River",
    "branches": [
      {
        "courseId": "yellow",
        "name": "Yellow River",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": true,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "yellow--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "yellow",
        "type": "sea",
        "cellKey": "15_43",
        "source": "ocean-a-reconcilier"
      }
    ],
    "relations": []
  },
  "zacatula": {
    "name": "Rio Zacatula",
    "branches": [
      {
        "courseId": "zacatula",
        "name": "Rio Zacatula",
        "branch": "main",
        "cellCount": 4,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "zacatula--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 4,
    "outlets": [
      {
        "courseId": "zacatula",
        "type": "junction",
        "targetCourseId": "atoyac",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "zacatula",
        "sourceSvgId": "zacatula--axe",
        "extremite": "end",
        "targetCourseId": "atoyac",
        "targetSvgId": "atoyac--axe",
        "status": "declaree-verifiee"
      }
    ]
  },
  "zacatula-harbor": {
    "name": "Baie de Zacatula",
    "branches": [
      {
        "courseId": "zacatula-harbor",
        "name": "Baie de Zacatula",
        "branch": "main",
        "cellCount": 3,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "sea",
          "mouthMode": "single"
        },
        "geometries": [
          "surface"
        ],
        "objects": [
          {
            "id": "zacatula-harbor--surface",
            "geometry": "surface",
            "featureName": "Baie de Zacatula"
          }
        ]
      }
    ],
    "cellCount": 3,
    "outlets": [
      {
        "courseId": "zacatula-harbor",
        "type": "sea",
        "cellKey": "63_10",
        "source": "ocean-reconcilie"
      }
    ],
    "relations": []
  },
  "zuata": {
    "name": "Rio Zuata",
    "branches": [
      {
        "courseId": "zuata",
        "name": "Rio Zuata",
        "branch": "main",
        "cellCount": 6,
        "oceanTopologyPending": false,
        "terminalPolicy": {
          "type": "junction"
        },
        "geometries": [
          "axe"
        ],
        "objects": [
          {
            "id": "zuata--axe",
            "geometry": "axe"
          }
        ]
      }
    ],
    "cellCount": 6,
    "outlets": [
      {
        "courseId": "zuata",
        "type": "junction",
        "targetCourseId": "orenoque",
        "source": "svg-declaration"
      }
    ],
    "relations": [
      {
        "type": "declared-contact",
        "sourceCourseId": "zuata",
        "sourceSvgId": "zuata--axe",
        "extremite": "end",
        "targetCourseId": "orenoque",
        "targetSvgId": "orenoque--axe-aval",
        "status": "declaree-verifiee"
      }
    ]
  }
};

if (typeof window !== 'undefined') window.FLEUVES_DATA = FLEUVES_DATA;
