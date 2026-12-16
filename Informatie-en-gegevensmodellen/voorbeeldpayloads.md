# Voorbeeldpayloads

De waarden in deze voorbeelden zijn **indicatief**: ze illustreren de vorm en de samenhang, niet de inhoud van een bestaande opleiding.

## Voorbeeld onderwijsspecificatie

Leerroute 1, waarden indicatief. De `studielast` telt bottom-up op binnen onderdeel-van: de kerntaken 2000 plus 1200 plus 880 is 4080, plus de keuzeruimte van 720 komt op 4800 onder Regulier BOL. Programma-varianten tellen niet op. De inhoud hangt hier onder één doelgroep (Regulier BOL); de andere varianten zijn leeg gelaten. De voorwaarde vooraf van Wiskunde 1 voor Ruimtelijk inzicht komt uit de uitwerking van de keuzedeel-regels.

```json
{
  "leeruitkomsten": [
    {
      "id": "c5b64fe5-f7bf-490c-acaf-7af1bd24f980",
      "versie": "0.1.0",
      "naam": "Apothekersassistent (kwalificatiedossier 23450)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kwalificatiedossier",
        "code": "23450"
      },
      "indicatieveOmvang": [
        {
          "waarde": 4800,
          "eenheid": "SBU"
        },
        {
          "waarde": 171,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "diploma",
      "nlqfNiveau": 4
    },
    {
      "id": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "versie": "0.1.0",
      "naam": "Apothekersassistent (kwalificatie 27141)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kwalificatie",
        "code": "27141"
      },
      "indicatieveOmvang": [
        {
          "waarde": 4800,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "c5b64fe5-f7bf-490c-acaf-7af1bd24f980"
    },
    {
      "id": "12301838-92d4-4040-aea2-050bb131ceb7",
      "versie": "0.1.0",
      "naam": "Biedt farmaceutische patiëntenzorg",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "B1-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 2000,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4"
    },
    {
      "id": "bedb4c31-b818-491c-8227-9b32146a3363",
      "versie": "0.1.0",
      "naam": "Voert logistieke taken uit in de apotheek",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "B1-K2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 1200,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4"
    },
    {
      "id": "8b085118-ff81-4639-9152-ed2e447db2db",
      "versie": "0.1.0",
      "naam": "Werkt mee aan kwaliteit en deskundigheid",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "B1-K3"
      },
      "indicatieveOmvang": [
        {
          "waarde": 880,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4"
    },
    {
      "id": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "versie": "0.1.0",
      "naam": "Neemt de zorg-/adviesvraag in behandeling",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 600,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "omschrijving": "De beginnend beroepsbeoefenaar neemt de zorg-/adviesvraag in behandeling en staat de patiënt en/of naastbetrokkenen te woord, stelt gerichte vragen, verzamelt en controleert patiëntinformatie en brengt de situatie in kaart, en kiest op basis hiervan een vervolgstap.",
      "resultaat": "De zorg-/adviesvraag is in behandeling genomen.",
      "gedrag": [
        "is geduldig en empathisch",
        "maakt een realistische inschatting van de situatie",
        "legt logische verbanden",
        "past de communicatie aan op doel en doelgroep",
        "communiceert duidelijk en begrijpelijk",
        "gaat discreet om met vertrouwelijke informatie",
        "werkt volgens richtlijnen en protocollen"
      ]
    },
    {
      "id": "0ffa279f-c595-49d7-b033-c91f66d18bb1",
      "versie": "0.1.0",
      "naam": "Voert medicatiebewaking uit",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 500,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7"
    },
    {
      "id": "9d6a5081-9356-4058-8ac0-a4df8f8c60bd",
      "versie": "0.1.0",
      "naam": "Verstrekt (zelfzorg)medicijnen en/of hulpmiddelen",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W3"
      },
      "indicatieveOmvang": [
        {
          "waarde": 500,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7"
    },
    {
      "id": "71f42c36-dcfb-42ec-b492-8ed665639eda",
      "versie": "0.1.0",
      "naam": "Geeft informatie en advies over medicijngebruik, gezondheid en leefstijl",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K1-W4"
      },
      "indicatieveOmvang": [
        {
          "waarde": 400,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7"
    },
    {
      "id": "1d5f3f8e-76d1-4bf1-bcf2-986a4a2fe7fd",
      "versie": "0.1.0",
      "naam": "Maakt medicijnen klaar voor gebruik en/of aflevering",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K2-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 700,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363"
    },
    {
      "id": "772c792b-f5ec-425f-9dd7-87d8fad4d2db",
      "versie": "0.1.0",
      "naam": "Houdt de voorraad bij",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K2-W2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 500,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363"
    },
    {
      "id": "d929b0df-9119-4b89-ada3-342ab6b9f937",
      "versie": "0.1.0",
      "naam": "Draagt bij aan sociaal veilige werkomgeving",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K3-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 280,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db"
    },
    {
      "id": "5cb6ce9c-82cc-4143-86bd-9f375b2901bc",
      "versie": "0.1.0",
      "naam": "Evalueert de werkzaamheden en ontwikkelt zichzelf als professional",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K3-W2"
      },
      "indicatieveOmvang": [
        {
          "waarde": 300,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db"
    },
    {
      "id": "ac69e604-6192-4eaf-b786-ed2668dc0faf",
      "versie": "0.1.0",
      "naam": "Stemt de farmaceutische zorgverlening af",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "B1-K3-W3"
      },
      "indicatieveOmvang": [
        {
          "waarde": 300,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db"
    },
    {
      "id": "4dca5ee6-ea76-4cc2-ac34-bbd466d7b6d3",
      "versie": "0.1.0",
      "naam": "Keuzedeel Ondernemerschap",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "keuzedeel",
        "code": "K0072"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        },
        {
          "waarde": 8.6,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "mbo-certificaat"
    },
    {
      "id": "235745ac-bf0f-4a94-b966-aa4ebbfcdabb",
      "versie": "0.1.0",
      "naam": "Zet een onderneming op in de zorg (indicatief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "K0072-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "4dca5ee6-ea76-4cc2-ac34-bbd466d7b6d3"
    },
    {
      "id": "bfcef8b4-49e6-4ba4-87a5-36389838969b",
      "versie": "0.1.0",
      "naam": "Stelt een ondernemingsplan op (indicatief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "K0072-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "235745ac-bf0f-4a94-b966-aa4ebbfcdabb"
    },
    {
      "id": "a12bbc9c-ce75-41df-837b-489f46df500d",
      "versie": "0.1.0",
      "naam": "Keuzedeel Ruimtelijk inzicht (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "keuzedeel",
        "code": "K0000-ri"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        },
        {
          "waarde": 8.6,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "mbo-certificaat"
    },
    {
      "id": "3f9dea35-395d-4a4b-8474-64f0d45d19dd",
      "versie": "0.1.0",
      "naam": "Past ruimtelijk inzicht toe (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "K0000-ri-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "a12bbc9c-ce75-41df-837b-489f46df500d"
    },
    {
      "id": "92476363-cd8e-4b3c-aeea-b70add98786f",
      "versie": "0.1.0",
      "naam": "Interpreteert ruimtelijke figuren (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "K0000-ri-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "3f9dea35-395d-4a4b-8474-64f0d45d19dd"
    },
    {
      "id": "0d83e73a-e0d8-47de-8b83-983d2b8226e8",
      "versie": "0.1.0",
      "naam": "Keuzedeel Wiskunde 1 (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "keuzedeel",
        "code": "K0000-w1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        },
        {
          "waarde": 8.6,
          "eenheid": "EC"
        }
      ],
      "bovenliggendLeeruitkomstId": null,
      "waardedocument": "mbo-certificaat"
    },
    {
      "id": "c980007d-93db-40c9-bd8e-405293f1b20f",
      "versie": "0.1.0",
      "naam": "Beheerst basale wiskunde (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "kerntaak",
        "code": "K0000-w1-K1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "0d83e73a-e0d8-47de-8b83-983d2b8226e8"
    },
    {
      "id": "d44a185e-1348-4ed7-92a4-f0cb898dd85b",
      "versie": "0.1.0",
      "naam": "Rekent met verhoudingen en formules (illustratief)",
      "bron": {
        "standaard": "sbb-kwalificatiekader",
        "type": "werkproces",
        "code": "K0000-w1-K1-W1"
      },
      "indicatieveOmvang": [
        {
          "waarde": 240,
          "eenheid": "SBU"
        }
      ],
      "bovenliggendLeeruitkomstId": "c980007d-93db-40c9-bd8e-405293f1b20f"
    }
  ],
  "onderwijsspecificaties": [
    {
      "id": "79736830-1c5c-470f-b2c2-005029c96733",
      "specificatieType": "opleidingsspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "c5b64fe5-f7bf-490c-acaf-7af1bd24f980",
      "naam": "Apothekersassistent",
      "omschrijving": "Opleiding tot apothekersassistent. Domein Zorg en welzijn.",
      "curriculumtype": "nominaal",
      "status": "concept",
      "geldigVanaf": "2026-08-01",
      "geldigTot": null,
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      },
      "manifest": [
        {
          "specificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
          "versie": "0.1.0",
          "relatie": "variant"
        },
        {
          "specificatieId": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
          "versie": "0.1.0",
          "relatie": "variant"
        }
      ]
    },
    {
      "id": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Apothekersassistent, leerweg BOL",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "leerweg",
      "leerweg": "BOL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Apothekersassistent, leerweg BBL",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "leerweg",
      "leerweg": "BBL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Regulier BOL",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "regulier",
      "leerweg": "BOL",
      "curriculumtype": "nominaal",
      "cohort": "2026",
      "startdatum": "2026-09-01",
      "geldigVanaf": "2026-09-01",
      "geldigTot": null,
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      },
      "manifest": [
        {
          "specificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        }
      ]
    },
    {
      "id": "82de8b94-8a43-4ccf-8114-043f8f9bc2f8",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Zijstroom/LLO BOL (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "zijinstromer",
      "leerweg": "BOL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "685dc983-1597-46d5-9935-001d7e3715ca",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "5ef37812-ae0f-4232-904f-451b9928e45e",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Hybride BOL (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "hybride",
      "leerweg": "BOL",
      "curriculumtype": "hybride",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "23d18a33-dafc-47e7-a60e-84cd31d27613",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "Regulier BBL (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "regulier",
      "leerweg": "BBL",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "c295478c-c1c1-4647-9550-dc728aff1a7c",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "93f3c239-5baa-4d96-a56f-728c09d7fefe",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "naam": "BBL Ziekenhuis 12 (illustratief)",
      "programmatype": "diplomaprogramma",
      "programmaLaag": "doelgroep",
      "doelgroep": "organisatiespecifiek",
      "organisatie": {
        "naam": "Ziekenhuis 12"
      },
      "leerweg": "BBL",
      "toelichting": "BBL-variant, 4 dagen werken en 1 dag school.",
      "status": "concept",
      "studielast": {
        "waarde": 4800,
        "eenheid": "SBU"
      }
    },
    {
      "id": "402c2342-d897-4df4-a667-7fc5bd930944",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "naam": "Biedt farmaceutische patiëntenzorg",
      "studielast": {
        "waarde": 2000,
        "eenheid": "SBU"
      }
    },
    {
      "id": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363",
      "naam": "Voert logistieke taken uit in de apotheek",
      "studielast": {
        "waarde": 1200,
        "eenheid": "SBU"
      }
    },
    {
      "id": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db",
      "naam": "Werkt mee aan kwaliteit en deskundigheid",
      "studielast": {
        "waarde": 880,
        "eenheid": "SBU"
      }
    },
    {
      "id": "327c8263-3516-4b5a-8d57-c16241ec008d",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "naam": "Neemt de zorg-/adviesvraag in behandeling",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 600,
        "eenheid": "SBU"
      }
    },
    {
      "id": "29522e42-fb32-46d2-a504-0869831f941f",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "0ffa279f-c595-49d7-b033-c91f66d18bb1",
      "naam": "Voert medicatiebewaking uit",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 500,
        "eenheid": "SBU"
      }
    },
    {
      "id": "db4ae6c8-7dda-45ef-953e-a4e8bfc557f8",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "9d6a5081-9356-4058-8ac0-a4df8f8c60bd",
      "naam": "Verstrekt (zelfzorg)medicijnen en/of hulpmiddelen",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 500,
        "eenheid": "SBU"
      }
    },
    {
      "id": "2a4e31d4-2b27-401f-a28c-f152b0d502db",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "71f42c36-dcfb-42ec-b492-8ed665639eda",
      "naam": "Geeft informatie en advies over medicijngebruik, gezondheid en leefstijl",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 400,
        "eenheid": "SBU"
      }
    },
    {
      "id": "c36d635f-7b1c-4459-a035-adfca96768da",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "leeruitkomstId": "1d5f3f8e-76d1-4bf1-bcf2-986a4a2fe7fd",
      "naam": "Maakt medicijnen klaar voor gebruik en/of aflevering",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 700,
        "eenheid": "SBU"
      }
    },
    {
      "id": "c5262133-0873-44a7-9b54-d15004c9d940",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "leeruitkomstId": "772c792b-f5ec-425f-9dd7-87d8fad4d2db",
      "naam": "Houdt de voorraad bij",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 500,
        "eenheid": "SBU"
      }
    },
    {
      "id": "f956bad0-f49c-4b5c-a040-c084229b23e0",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "leeruitkomstId": "d929b0df-9119-4b89-ada3-342ab6b9f937",
      "naam": "Draagt bij aan sociaal veilige werkomgeving",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 280,
        "eenheid": "SBU"
      }
    },
    {
      "id": "6d5b468e-ceac-47df-b221-d09dce4cce3c",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "leeruitkomstId": "5cb6ce9c-82cc-4143-86bd-9f375b2901bc",
      "naam": "Evalueert de werkzaamheden en ontwikkelt zichzelf als professional",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 300,
        "eenheid": "SBU"
      }
    },
    {
      "id": "90245c2e-2f2d-4d58-b770-24427e717f97",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "leeruitkomstId": "ac69e604-6192-4eaf-b786-ed2668dc0faf",
      "naam": "Stemt de farmaceutische zorgverlening af",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 300,
        "eenheid": "SBU"
      }
    },
    {
      "id": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "specificatieType": "keuzedeelruimtespecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "naam": "Keuzedeelruimte",
      "omschrijving": "Ruimte binnen de kwalificatie die met keuzedelen wordt ingevuld.",
      "studielast": {
        "waarde": 720,
        "eenheid": "SBU"
      },
      "regelsetVerwijzingen": [
        "e4037953-17d6-40a4-9e59-92ec1f9c19a8"
      ],
      "manifest": [
        {
          "specificatieId": "6a5ec549-da21-4034-b0cd-a709731de2eb",
          "versie": "0.1.0",
          "relatie": "referentie"
        },
        {
          "specificatieId": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
          "versie": "0.1.0",
          "relatie": "referentie"
        },
        {
          "specificatieId": "65342d39-7716-4d33-a5cd-a255cc1a2feb",
          "versie": "0.1.0",
          "relatie": "referentie"
        }
      ]
    },
    {
      "id": "6a5ec549-da21-4034-b0cd-a709731de2eb",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "4dca5ee6-ea76-4cc2-ac34-bbd466d7b6d3",
      "naam": "Keuzedeel Ondernemerschap",
      "programmatype": "keuzedeelprogramma",
      "keuzedeelKlasse": "algemeen-verbredend",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "7d4d9a10-bb71-4d05-9b30-0b79d7144be1",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "6a5ec549-da21-4034-b0cd-a709731de2eb",
      "leeruitkomstId": "235745ac-bf0f-4a94-b966-aa4ebbfcdabb",
      "naam": "Zet een onderneming op in de zorg (indicatief)",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "b4ec6046-fae8-442e-91df-163c5e9e72f2",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "7d4d9a10-bb71-4d05-9b30-0b79d7144be1",
      "leeruitkomstId": "bfcef8b4-49e6-4ba4-87a5-36389838969b",
      "naam": "Stelt een ondernemingsplan op (indicatief)",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "a12bbc9c-ce75-41df-837b-489f46df500d",
      "naam": "Keuzedeel Ruimtelijk inzicht (illustratief)",
      "programmatype": "keuzedeelprogramma",
      "keuzedeelKlasse": "beroepsspecifiek-verdiepend",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "20f1099a-949f-40b8-b893-1aa5bfea3f4c",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
      "leeruitkomstId": "3f9dea35-395d-4a4b-8474-64f0d45d19dd",
      "naam": "Past ruimtelijk inzicht toe (illustratief)",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "9e74eb44-1155-4882-8eb4-24e58a9146b2",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "20f1099a-949f-40b8-b893-1aa5bfea3f4c",
      "leeruitkomstId": "92476363-cd8e-4b3c-aeea-b70add98786f",
      "naam": "Interpreteert ruimtelijke figuren (illustratief)",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "65342d39-7716-4d33-a5cd-a255cc1a2feb",
      "specificatieType": "opleidingsprogrammaspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "leeruitkomstId": "0d83e73a-e0d8-47de-8b83-983d2b8226e8",
      "naam": "Keuzedeel Wiskunde 1 (illustratief)",
      "programmatype": "keuzedeelprogramma",
      "keuzedeelKlasse": "beroepsspecifiek-verdiepend",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "729972d9-b83a-418f-91ec-10db1ecb56da",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "65342d39-7716-4d33-a5cd-a255cc1a2feb",
      "leeruitkomstId": "c980007d-93db-40c9-bd8e-405293f1b20f",
      "naam": "Beheerst basale wiskunde (illustratief)",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    },
    {
      "id": "6952e0af-eca5-422e-aa6a-69cfd38f97c9",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "729972d9-b83a-418f-91ec-10db1ecb56da",
      "leeruitkomstId": "d44a185e-1348-4ed7-92a4-f0cb898dd85b",
      "naam": "Rekent met verhoudingen en formules (illustratief)",
      "tijdsverdeling": "BOT",
      "studielast": {
        "waarde": 240,
        "eenheid": "SBU"
      }
    }
  ],
  "regelsets": [
    {
      "id": "e4037953-17d6-40a4-9e59-92ec1f9c19a8",
      "versie": "0.1.0",
      "naam": "Kiesbare keuzedelen voor Apothekersassistent (LR1)",
      "omschrijving": "Bepaalt welke keuzedelen in de keuzedeelruimte kiesbaar zijn. Deelname-voorwaarden zijn uitgedrukt in behaalde leeruitkomsten ([ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md)). De regelstructuur wordt in een aparte uitwerking behandeld; onderstaande regels zijn indicatief.",
      "vanToepassingOp": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "regels": [
        {
          "type": "kiesbaar",
          "bereik": "alle keuzedelen met keuzedeelKlasse algemeen-verbredend"
        },
        {
          "type": "kiesbaar",
          "keuzedeel": "ecf4a1ce-8fe4-4ed2-82d4-6c743862094e",
          "voorwaardeVooraf": [
            {
              "vereisteLeeruitkomstId": "0d83e73a-e0d8-47de-8b83-983d2b8226e8",
              "status": "behaald"
            }
          ]
        }
      ]
    }
  ]
}
```

De voorwaarde vooraf (Ruimtelijk inzicht vereist Wiskunde 1) staat in de regelset, niet in de specificatie, en is uitgedrukt in de **behaalde leeruitkomst** (`vereisteLeeruitkomstId`), niet in een afgeronde specificatie. Zo blijft de regel los van het item en toetst hij op wat er werkelijk behaald is ([ADR 0022](../Referentiemateriaal/adr/0022-resultaatbegrippen-conform-rosa-koi.md)).

De drie keuzedeelprogramma's staan als **losse roots**: ze hangen bewust niet onder een opleiding, want een keuzedeel is herbruikbaar over opleidingen heen. Ze zijn alleen bereikbaar via de regelset waarnaar de `keuzedeelruimtespecificatie` verwijst. Dat is precies de N-op-M-relatie die in de platte JSON onzichtbaar blijft.

De leeruitkomstboom volgt de opbouw van het kwalificatiekader: dossier, kwalificatie, kerntaken, werkprocessen. De keuzedeel-leeruitkomsten vormen eigen roots, om dezelfde reden als hierboven.

De bottom-up-optelling sluit alleen **binnen** de kwalificatiekader-tak. Op kwalificatieniveau staat 4800 SBU terwijl de drie kerntaken optellen tot 4080; het verschil is de keuzedeelruimte van 720 SBU, die per ontwerp geen eigen leeruitkomst heeft omdat pas bij de keuze duidelijk wordt welke leeruitkomsten erin vallen.

## Voorbeeld onderwijsaanbod

Leerroute 1. De `specificatieVerwijzing`-uuid's komen uit de [voorbeeld onderwijsspecificatie](#voorbeeld-onderwijsspecificatie).

```json
{
  "aanbodInstanties": [
    {
      "id": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "aanbodType": "opleidingsaanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": null,
      "specificatieVerwijzing": { "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733", "versie": "0.1.0" },
      "naam": "Apothekersassistent, cohort 2026",
      "status": "gepland",
      "knelpunten": [],
      "cohort": "2026",
      "periode": { "start": "2026-09-01", "eind": "2029-07-15" },
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f"
    },
    {
      "id": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "aanbodType": "opleidingsprogramma-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "specificatieVerwijzing": { "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7", "versie": "0.1.0" },
      "naam": "Regulier BOL, cohort 2026",
      "status": "gepland",
      "minAantalStudenten": 18,
      "maxAantalStudenten": 120,
      "periode": { "start": "2026-09-01", "eind": "2029-07-15" },
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f"
    },
    {
      "id": "04af26e6-96be-480a-8413-87a128164681",
      "aanbodType": "onderwijseenheid-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "specificatieVerwijzing": { "specificatieId": "402c2342-d897-4df4-a667-7fc5bd930944", "versie": "0.1.0" },
      "naam": "Biedt farmaceutische patiëntenzorg, leerjaar 1-2",
      "status": "gepland",
      "periode": { "start": "2026-09-01", "eind": "2028-07-15" },
      "locatieId": "59807057-a6f1-473b-9084-114644557a68"
    },
    {
      "id": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "aanbodType": "leergelegenheid",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "04af26e6-96be-480a-8413-87a128164681",
      "specificatieVerwijzing": { "specificatieId": "327c8263-3516-4b5a-8d57-c16241ec008d", "versie": "0.1.0" },
      "naam": "Neemt de zorg-/adviesvraag in behandeling, periode 1",
      "status": "gepland",
      "periode": { "start": "2026-09-01", "eind": "2026-11-13" },
      "locatieId": "cfe4ae31-d8d1-40f8-9d62-eda917fefbd3",
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f",
      "groepen": [
        { "id": "13cc9125-6f0d-4faf-b483-9f0e4102790e", "naam": "APO26-1A", "capaciteit": 30 },
        { "id": "93937bfe-4e4a-4f6a-9d5b-2754613aa2df", "naam": "APO26-1B", "capaciteit": 30 }
      ]
    },
    {
      "id": "d18dd9d1-24f2-43c0-b6aa-0090953ac965",
      "aanbodType": "onderwijseenheid-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "specificatieVerwijzing": { "specificatieId": "20f1099a-949f-40b8-b893-1aa5bfea3f4c", "versie": "0.1.0" },
      "naam": "Keuzedeel Ruimtelijk inzicht, periode 3, Utrecht",
      "status": "gepland",
      "periode": { "start": "2027-02-01", "eind": "2027-04-16" },
      "locatieId": "59807057-a6f1-473b-9084-114644557a68",
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f",
      "groepen": [
        { "id": "9c6dac69-845a-49d8-b3a5-f7a07cfbee5a", "naam": "KD-RI-27-P3-UTR", "capaciteit": 25 }
      ]
    }
  ],
  "locaties": [
    {
      "id": "6293d6a9-51b4-4983-b652-11d784a32aa9",
      "locatieType": "campus",
      "naam": "Campus Utrecht Zorg",
      "valtBinnenLocatieId": null,
      "adres": { "straat": "Zorglaan", "huisnummer": "1", "postcode": "3500 AA", "plaats": "Utrecht", "land": "NL" },
      "geolocatie": { "breedtegraad": 52.0907, "lengtegraad": 5.1214 }
    },
    {
      "id": "59807057-a6f1-473b-9084-114644557a68",
      "locatieType": "vestiging",
      "naam": "Hoofdlocatie Utrecht",
      "valtBinnenLocatieId": "6293d6a9-51b4-4983-b652-11d784a32aa9",
      "codes": [ { "codeType": "vestigingscode", "code": "UTR-01" } ]
    },
    {
      "id": "cfe4ae31-d8d1-40f8-9d62-eda917fefbd3",
      "locatieType": "ruimte",
      "naam": "Praktijklokaal farmacie 2.14",
      "valtBinnenLocatieId": "59807057-a6f1-473b-9084-114644557a68",
      "verdieping": "2",
      "vleugel": "B"
    },
    {
      "id": "7ea1af8f-fbac-4fac-891b-8cb7d85af376",
      "locatieType": "virtueel",
      "naam": "Online leeromgeving",
      "valtBinnenLocatieId": null,
      "url": "https://leren.instelling.nl"
    }
  ],
  "organisatieEenheden": [
    {
      "id": "2f1bd932-e862-4b27-9dec-cc1245c1c1c2",
      "eenheidType": "instelling",
      "naam": "ROC Voorbeeld",
      "bovenliggendeEenheidId": null
    },
    {
      "id": "2b76d57f-ab53-4e37-b40a-80d15bc77bc5",
      "eenheidType": "sector",
      "naam": "Sector Zorg en Welzijn",
      "bovenliggendeEenheidId": "2f1bd932-e862-4b27-9dec-cc1245c1c1c2"
    },
    {
      "id": "d9561371-5ece-482d-a675-a076e63f980f",
      "eenheidType": "onderwijsteam",
      "naam": "Onderwijsteam Farmacie",
      "bovenliggendeEenheidId": "2b76d57f-ab53-4e37-b40a-80d15bc77bc5",
      "professionalIds": ["a821c012-0ed7-4a40-9866-bfac43749342", "51842a28-426b-4edb-b028-1ef7298c4fa2"]
    }
  ]
}
```

Loopt de planning vast, dan bestaat de instantie wel maar draagt die status en knelpunten. Zie het faalpad in de [Planning niet gelukt melden](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/opleidingsaanbod-aanmaken.md#planning-niet-gelukt-melden):

```json
{
  "aanbodInstanties": [
    {
      "id": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "aanbodType": "opleidingsaanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": null,
      "specificatieVerwijzing": { "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733", "versie": "0.1.0" },
      "naam": "Apothekersassistent, cohort 2026",
      "status": "nietRealiseerbaar",
      "knelpunten": [
        { "code": "expertiseTekort", "omschrijving": "Geen docent beschikbaar met expertiseprofiel farmaceutische zorg voor 4 parallelle groepen.", "betrokkenSpecificatieIds": ["402c2342-d897-4df4-a667-7fc5bd930944"] }
      ]
    }
  ]
}
```

## Voorbeeld resultaatstructuur en examenplan

```json
{
  "onderwijsspecificaties": [
    {
      "id": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "specificatieType": "examenplanspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "geldtVoor": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "leeruitkomst": { "type": "kwalificatie", "code": "27141" },
      "naam": "Examenplan Apothekersassistent",
      "omschrijving": "Summatieve resultaatstructuur voor de kwalificatie 27141, leerweg BOL, doelgroep regulier.",
      "aggregatie": "allenVoldoende",
      "resultaatmodel": { "schaal": "voldoende-onvoldoende" },
      "status": "concept",
      "geldigVanaf": "2026-09-01",
      "geldigTot": null,
      "manifest": [
        { "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7", "versie": "0.1.0", "relatie": "referentie" },
        { "specificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "aa15c5d9-133e-4976-9154-d2f6f9e7ad7c", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "3c248e38-504c-4505-b0b8-d860d7b14919", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "df0d3e50-c7c3-416e-b694-12fe5791eb7c", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K1" },
      "beoordeelt": "402c2342-d897-4df4-a667-7fc5bd930944",
      "naam": "Resultaat kerntaak B1-K1, biedt farmaceutische patientenzorg",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept",
      "manifest": [
        { "specificatieId": "941f180d-b0af-4933-a580-6ab654dfadda", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "b5dcc33e-681f-4c7e-ab9a-f65c745c855c", "versie": "0.1.0", "relatie": "onderdeel" },
        { "specificatieId": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "aa15c5d9-133e-4976-9154-d2f6f9e7ad7c",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K2" },
      "beoordeelt": "aa0a8af1-d383-4981-8a0f-6ec2ba4e6283",
      "naam": "Resultaat kerntaak B1-K2, voert logistieke taken uit in de apotheek",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept",
      "manifest": [
        { "specificatieId": "a1215600-e8c2-4fda-b3a5-be6adb433b71", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "3c248e38-504c-4505-b0b8-d860d7b14919",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K3" },
      "beoordeelt": "f686a286-d555-4eda-bd22-001c5b60e4dc",
      "naam": "Resultaat kerntaak B1-K3, werkt mee aan kwaliteit en deskundigheid",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept",
      "manifest": [
        { "specificatieId": "7fb3ffd3-621f-4d21-aec2-a1a2e58b7449", "versie": "0.1.0", "relatie": "onderdeel" }
      ]
    },
    {
      "id": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "beoordeelt": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "naam": "Resultaat keuzedelen",
      "omschrijving": "Welke keuzedeelresultaten meetellen staat in de ruleset, niet in deze specificatie.",
      "weging": 1,
      "aggregatie": "minimaalAantal",
      "resultaatmodel": { "schaal": "voldoende-onvoldoende" },
      "verplicht": true,
      "status": "concept",
      "regelsetVerwijzingen": ["132f165a-973c-41c2-98df-e58d4ca6d7eb"]
    },
    {
      "id": "941f180d-b0af-4933-a580-6ab654dfadda",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K1" },
      "naam": "Proeve van bekwaamheid farmaceutische patientenzorg",
      "aard": "summatief",
      "toetsvorm": "proeveVanBekwaamheid",
      "weging": 2,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    },
    {
      "id": "b5dcc33e-681f-4c7e-ab9a-f65c745c855c",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "0ffa279f-c595-49d7-b033-c91f66d18bb1",
      "leeruitkomst": { "type": "werkproces", "code": "B1-K1-W2" },
      "naam": "Kennistoets medicatiebewaking",
      "aard": "summatief",
      "toetsvorm": "kennistoets",
      "weging": 1,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    },
    {
      "id": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "leeruitkomst": { "type": "werkproces", "code": "B1-K1-W1" },
      "naam": "Formatieve voortgangstoets zorg- en adviesvraag",
      "aard": "formatief",
      "toetsvorm": "criteriumgesprek",
      "weging": 0,
      "resultaatmodel": { "schaal": "voldoende-onvoldoende" },
      "verplicht": false,
      "status": "concept"
    },
    {
      "id": "a1215600-e8c2-4fda-b3a5-be6adb433b71",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "aa15c5d9-133e-4976-9154-d2f6f9e7ad7c",
      "leeruitkomstId": "bedb4c31-b818-491c-8227-9b32146a3363",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K2" },
      "naam": "Praktijkopdracht logistiek in de apotheek",
      "aard": "summatief",
      "toetsvorm": "praktijkopdracht",
      "weging": 1,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    },
    {
      "id": "7fb3ffd3-621f-4d21-aec2-a1a2e58b7449",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "3c248e38-504c-4505-b0b8-d860d7b14919",
      "leeruitkomstId": "8b085118-ff81-4639-9152-ed2e447db2db",
      "leeruitkomst": { "type": "kerntaak", "code": "B1-K3" },
      "naam": "Portfolio professioneel handelen en samenwerken",
      "aard": "summatief",
      "toetsvorm": "portfolio",
      "weging": 1,
      "resultaatmodel": { "schaal": "cijfer-1-10", "cesuur": 5.5, "decimalen": 1 },
      "verplicht": true,
      "status": "concept"
    }
  ],
  "regelsets": [
    {
      "id": "132f165a-973c-41c2-98df-e58d4ca6d7eb",
      "versie": "0.1.0",
      "naam": "Meetellende keuzedeelresultaten Apothekersassistent",
      "omschrijving": "Bepaalt welke keuzedeelresultaten meetellen voor het diploma. De regelstructuur wordt in een aparte uitwerking behandeld; onderstaande regels zijn indicatief.",
      "vanToepassingOp": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
      "regels": [
        { "type": "minimaleStudielast", "waarde": 720, "eenheid": "SBU", "bron": "fb5be5ae-faa0-4b4b-8085-474fce9aae08" },
        { "type": "resultaatEis", "bereik": "elk gekozen keuzedeel", "eis": "voldoende" }
      ]
    }
  ]
}
```

**Hoe de weging doorwerkt.** Binnen kerntaak B1-K1 telt de proeve twee keer zo zwaar als de kennistoets (weging 2 tegen 1); de formatieve toets telt niet mee (weging 0). Het gewogen gemiddelde levert een cijfer met cesuur 5.5. Op examenplanniveau geldt `allenVoldoende`: alle vier de resultaateenheden moeten voldoende zijn voor het diploma.

De resultaateenheid Keuzedelen heeft geen toetsonderdelen onder zich: welke keuzedeelresultaten meetellen bepaalt de regelset, niet de structuur. Dat is het mechanisme waarmee een examenplan keuzes kan verwerken die nog niet bestonden toen het werd vastgesteld.

## Voorbeeld innameuitkomst

De onderwijscatalogus heeft een levering in [Specificatie ter vaststelling aanbieden](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/specificatie-ter-vaststelling-aanbieden.md) aangenomen, rekent de studielast na en keurt af: de onderdelen van een onderwijseenheid tellen niet op naar de eenheid. De specificatie-id's komen uit de [voorbeeld onderwijsspecificatie](#voorbeeld-onderwijsspecificatie). De `locatie` is een JSON Pointer in de aangeleverde lading. Schema [intake-outcome.json](schemas/intake-outcome.json); een bevinding volgt [intake-finding.json](schemas/intake-finding.json).

```json
{
  "leveringId": "d6d15731-fb31-4627-b51f-090a1e01be7b",
  "status": "afgekeurd",
  "specificatieVerwijzing": {
    "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
    "versie": "0.1.0"
  },
  "bevindingen": [
    {
      "code": "studielastTeltNietOp",
      "omschrijving": "De onderdelen van Blok B1-K1 tellen op naar 600 SBU, terwijl de eenheid 2000 SBU draagt.",
      "locatie": "/onderwijsspecificaties/3/studielast",
      "betrokkenSpecificatieIds": [
        "402c2342-d897-4df4-a667-7fc5bd930944",
        "327c8263-3516-4b5a-8d57-c16241ec008d"
      ],
      "verwachteWaarde": "2000 SBU",
      "aangetroffenWaarde": "600 SBU"
    }
  ],
  "eventId": "e432bfdb-b64f-4f0c-b56c-4b1a87ba2a7d"
}
```

Bij `gelukt` vervallen de bevindingen en draagt `specificatieVerwijzing` de identiteit en de versie die de catalogus heeft toegekend.

## Voorbeeld innameafkeuring

Dezelfde aanlevering, nu gehouden bij de poort: een leeruitkomst waarnaar de lading verwijst, staat niet in de lading en niet bij de catalogus. Er ontstaat geen levering, dus ook geen leverings-id. Schema [intake-rejection.json](schemas/intake-rejection.json).

```json
{
  "specificatieVerwijzing": {
    "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
    "versie": "0.1.0"
  },
  "bevindingen": [
    {
      "code": "leeruitkomstOnbekend",
      "omschrijving": "De leeruitkomst op kerntaakniveau ontbreekt in leeruitkomsten en bij de catalogus.",
      "locatie": "/onderwijsspecificaties/3/leeruitkomstId",
      "betrokkenSpecificatieIds": [
        "402c2342-d897-4df4-a667-7fc5bd930944"
      ],
      "aangetroffenWaarde": "12301838-92d4-4040-aea2-050bb131ceb7"
    }
  ]
}
```

## Voorbeeld onderwijsontwerp

De uitvoeringskenmerken die de onderwijscatalogus in [Onderwijsontwerp ophalen](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/onderwijsontwerp-ophalen.md) bij de curriculum-ontwerptool ophaalt, op een onderwijseenheid en een leeronderdeel uit de [voorbeeld onderwijsspecificatie](#voorbeeld-onderwijsspecificatie). De payload valideert tegen [education-specification.json](schemas/education-specification.json) en tegen de overlay [education-design.json](schemas/education-design.json). Het ontwerp verhoogt de versie van de specificaties van `0.1.0` naar `0.2.0`: de identiteit blijft, de kenmerken komen erbij. Een leeronderdeel verwijst naar een ruimtetype, een expertiseprofiel en een leermiddelgroep, die naast de specificaties staan.

```json
{
  "onderwijsspecificaties": [
    {
      "id": "402c2342-d897-4df4-a667-7fc5bd930944",
      "specificatieType": "onderwijseenheidspecificatie",
      "versie": "0.2.0",
      "bovenliggendSpecificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "naam": "Blok B1-K1",
      "studielast": {
        "waarde": 2000,
        "eenheid": "SBU"
      },
      "onderwijsvorm": "simulatie",
      "onderwijslocatieType": "skillslab",
      "expertiseprofielIds": [
        "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef"
      ],
      "toelichting": "Simulatie in de leerapotheek, theorie ondersteunend"
    },
    {
      "id": "327c8263-3516-4b5a-8d57-c16241ec008d",
      "specificatieType": "leeronderdeelspecificatie",
      "versie": "0.2.0",
      "bovenliggendSpecificatieId": "402c2342-d897-4df4-a667-7fc5bd930944",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "naam": "Baliegesprekken 101",
      "studielast": {
        "waarde": 600,
        "eenheid": "SBU"
      },
      "tijdsverdelingen": [
        {
          "tijdsverdeling": "BOT",
          "omvang": {
            "waarde": 300,
            "eenheid": "SBU"
          }
        },
        {
          "tijdsverdeling": "OOT",
          "omvang": {
            "waarde": 300,
            "eenheid": "SBU"
          }
        }
      ],
      "onderwijsvorm": "simulatie",
      "onderwijslocatieType": "skillslab",
      "expertiseprofielIds": [
        "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef"
      ],
      "leermiddelgroepIds": [
        "7f220267-c1ec-4052-bfc0-fe6517f6f820"
      ],
      "toelichting": "Balie-simulatie in het skillslab, theorie ondersteunend"
    }
  ],
  "onderwijslocatieTypen": [
    {
      "code": "skillslab",
      "naam": "Skillslab met baliesimulatie",
      "capaciteit": 24,
      "kenmerken": [
        "balie-opstelling",
        "receptenlijnsysteem"
      ],
      "locatieIds": [
        "59807057-a6f1-473b-9084-114644557a68"
      ]
    }
  ],
  "expertiseprofielen": [
    {
      "id": "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef",
      "naam": "Apothekersassistent-docent met baliepraktijk",
      "rol": "docent",
      "organisatieEenheidId": "d9561371-5ece-482d-a675-a076e63f980f",
      "competenties": [
        {
          "type": "vaardigheid",
          "naam": "Didactische en communicatieve vaardigheden",
          "kader": "competentnl",
          "niveau": "laag 2"
        },
        {
          "type": "kennis",
          "naam": "Farmacie",
          "kader": "isced-f",
          "code": "0916"
        }
      ]
    }
  ],
  "leermiddelgroepen": [
    {
      "id": "7f220267-c1ec-4052-bfc0-fe6517f6f820",
      "versie": "0.1.0",
      "naam": "Leermiddelen voor de baliesimulatie",
      "doel": "onderwijs",
      "leermiddelen": [
        "apotheekbalie-opstelling",
        "receptenlijnsysteem",
        "oefenmedicatie"
      ]
    }
  ]
}
```

## Voorbeeld verzoek tot aanbod

De planopgave voor een cohort, met de verwachte instroom erbij. Het verzoek draagt een eigen id, zodat de catalogus haar aanvraag kan terugvinden. Schema [offering-request.json](schemas/offering-request.json).

```json
{
  "verzoekId": "7ec74caa-0b5a-4de7-bf69-04415a02f214",
  "specificatieVerwijzing": {
    "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
    "versie": "0.1.0"
  },
  "naam": "Planopgave Apothekersassistent, cohort 2026",
  "cohort": "2026",
  "aanvraagmoment": "2025-04-01",
  "verwachteInstroom": 48
}
```

## Voorbeeld aanmeldbaar aanbod

Wat de onderwijscatalogus in [Inschrijfbaar aanbod ontsluiten](../Koppelvlakspecificaties/onderwijsaanbod/Koppelingen/inschrijfbaar-aanbod-ontsluiten.md) levert: het opleidingsaanbod en het opleidingsprogramma-aanbod uit het [voorbeeld onderwijsaanbod](#voorbeeld-onderwijsaanbod), met het aanmeldvenster, de capaciteit en de herkomst in het kwalificatiekader. Groepen, knelpunten en de lagen onder het opleidingsprogramma-aanbod blijven bij de catalogus. Schema [offering-open-for-application.json](schemas/offering-open-for-application.json).

```json
{
  "aanbodInstanties": [
    {
      "id": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "aanbodType": "opleidingsaanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": null,
      "specificatieVerwijzing": {
        "specificatieId": "79736830-1c5c-470f-b2c2-005029c96733",
        "versie": "0.1.0"
      },
      "naam": "Apothekersassistent 2026",
      "status": "aanmeldbaar",
      "cohort": "2026",
      "periode": {
        "start": "2026-09-01",
        "eind": "2029-07-15"
      },
      "uitersteInschrijfdatum": "2026-08-01",
      "maxAantalStudenten": 48,
      "bron": [
        {
          "standaard": "sbb-kwalificatiekader",
          "type": "kwalificatiedossier",
          "code": "23450"
        },
        {
          "standaard": "sbb-kwalificatiekader",
          "type": "kwalificatie",
          "code": "27141"
        }
      ]
    },
    {
      "id": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "aanbodType": "opleidingsprogramma-aanbod",
      "versie": "0.1.0",
      "bovenliggendAanbodId": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "specificatieVerwijzing": {
        "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
        "versie": "0.1.0"
      },
      "naam": "Regulier BOL 2026",
      "status": "aanmeldbaar",
      "cohort": "2026",
      "periode": {
        "start": "2026-09-01",
        "eind": "2029-07-15"
      },
      "aanmeldvenster": {
        "start": "2025-10-01",
        "eind": "2026-08-01"
      },
      "minAantalStudenten": 24,
      "maxAantalStudenten": 48,
      "locatieId": "59807057-a6f1-473b-9084-114644557a68",
      "uitvoerendTeamId": "d9561371-5ece-482d-a675-a076e63f980f"
    }
  ],
  "locaties": [
    {
      "id": "59807057-a6f1-473b-9084-114644557a68",
      "locatieType": "vestiging",
      "naam": "Hoofdlocatie Utrecht",
      "valtBinnenLocatieId": null,
      "codes": [
        {
          "codeType": "vestigingscode",
          "code": "UTR-01"
        }
      ]
    }
  ],
  "organisatieEenheden": [
    {
      "id": "6132ece6-d75e-4e80-81ce-91ab7448794d",
      "eenheidType": "instelling",
      "naam": "ROC Leren Zonder Drempels",
      "bovenliggendeEenheidId": null
    },
    {
      "id": "d9561371-5ece-482d-a675-a076e63f980f",
      "eenheidType": "onderwijsteam",
      "naam": "Onderwijsteam Farmacie",
      "bovenliggendeEenheidId": "6132ece6-d75e-4e80-81ce-91ab7448794d"
    }
  ]
}
```

## Voorbeeld aanbod-status-gewijzigd

De melding die aan het ophalen voorafgaat: het opleidingsprogramma-aanbod gaat van `gepland` naar `aanmeldbaar`. Schema [offering-status-changed.json](schemas/offering-status-changed.json).

```json
{
  "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "versie": "0.1.0",
  "aanbodType": "opleidingsprogramma-aanbod",
  "specificatieVerwijzing": {
    "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
    "versie": "0.1.0"
  },
  "oudeStatus": "gepland",
  "nieuweStatus": "aanmeldbaar",
  "cohort": "2026"
}
```

## Voorbeeld onderwijsaanbod-delta

Het aanmeldvenster van het opleidingsprogramma-aanbod sluit eerder, en het aanbod krijgt versie `0.2.0`. De paden wijzen in het [aanmeldbare aanbod](#voorbeeld-aanmeldbaar-aanbod). Schema [education-offering-delta.json](schemas/education-offering-delta.json).

```json
[
  {
    "op": "replace",
    "path": "/aanbodInstanties/1/aanmeldvenster/eind",
    "value": "2026-06-01"
  },
  {
    "op": "replace",
    "path": "/aanbodInstanties/1/versie",
    "value": "0.2.0"
  }
]
```

## Voorbeeld inrichtingsstatus

Het studentinformatiesysteem meldt dat het de inrichting op het aanmeldbare aanbod niet kon maken, met de reden erbij. Schema [arrangement-status.json](schemas/arrangement-status.json).

```json
{
  "status": "nietIngericht",
  "aanbodVerwijzing": {
    "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
    "versie": "0.1.0"
  },
  "specificatieVerwijzing": {
    "specificatieId": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
    "versie": "0.1.0"
  },
  "reden": "De resultaatstructuur achter specificatie 7ae25c1e staat bij de kernregistratie nog niet ingericht"
}
```

## Voorbeeld verwerkingsstatus van aanbod

Een afnemer van het aanmeldbare aanbod keurt het aanbod af, met de reden erbij. Schema [offering-processing-status.json](schemas/offering-processing-status.json).

```json
{
  "status": "afgekeurd",
  "aanbodVerwijzing": {
    "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
    "versie": "0.1.0"
  },
  "reden": "De vestigingscode UTR-01 staat niet bij deze instelling in het Register Instellingen en Opleidingen"
}
```

## Voorbeeld aanmelding

De voorziening voor centraal aanmelden levert de aanmelding van Jochem aan bij de kernregistratie, op het opleidingsprogramma-aanbod Regulier BOL 2026 uit het [voorbeeld aanmeldbaar aanbod](#voorbeeld-aanmeldbaar-aanbod). Het id en de toestand `aangemeld` kent de kernregistratie bij aanname toe, dus die ontbreken hier. Schema [application.json](schemas/application.json).

```json
{
  "externeAanmeldingId": "CA-2026-0041872",
  "aangemeldOp": "2026-04-14T09:21:00Z",
  "persoon": {
    "persoonsidentificatie": "b1f0c7d2-5a84-4e3b-9f61-2c7d8e45a013",
    "voornaam": "Jochem",
    "achternaam": "de Vries",
    "geboortedatum": "2009-02-11"
  },
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "opleidingsprogrammaAanbodVersie": "0.1.0"
}
```

## Voorbeeld verbintenissen

Wat de kernregistratie het studentkeuzesysteem en de leeromgeving laat ophalen nadat de aanmelding een inschrijving is geworden: Jochem als student, met zijn bekostigde verbintenissen op het opleidingsaanbod en het opleidingsprogramma-aanbod, beide `ingeschreven`. De verbintenissen staan plat met een verwijzing naar hun bovenliggende verbintenis, en die op het programma noemt de groep uit het [voorbeeld plaatsingsgroepen](#voorbeeld-plaatsingsgroepen). Schema [offering-association.json](schemas/offering-association.json).

```json
{
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "opleidingsprogrammaAanbodVersie": "0.1.0",
  "studenten": [
    {
      "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
      "persoonsidentificatie": "b1f0c7d2-5a84-4e3b-9f61-2c7d8e45a013",
      "voornaam": "Jochem",
      "achternaam": "de Vries"
    }
  ],
  "verbintenissen": [
    {
      "verbintenisId": "e2c58f74-1d93-4b06-a7e5-8c4d9b31f206",
      "verbintenisType": "opleiding-aanbod-verbintenis",
      "bovenliggendVerbintenisId": null,
      "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
      "aanbodId": "7aa6609f-1d1b-471a-a0f8-beae490d31b5",
      "toestand": "ingeschreven",
      "toestandGewijzigdOp": "2026-06-08T14:02:00Z"
    },
    {
      "verbintenisId": "f9b4d1a8-6e27-4c35-9d80-5a2e7f84c139",
      "verbintenisType": "opleidingsprogramma-aanbod-verbintenis",
      "bovenliggendVerbintenisId": "e2c58f74-1d93-4b06-a7e5-8c4d9b31f206",
      "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
      "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "toestand": "ingeschreven",
      "toestandGewijzigdOp": "2026-06-08T14:02:00Z",
      "plaatsingsgroepIds": [
        "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748"
      ]
    }
  ]
}
```

## Voorbeeld verbintenistoestand-gewijzigd

De melding dat Jochems verbintenis op het opleidingsprogramma-aanbod van `aangemeld` naar `ingeschreven` ging, waarna de afnemer de [verbintenissen](#voorbeeld-verbintenissen) ophaalt. In deze voorbeelden draagt elke melding hetzelfde `eventId`, zodat een toets op idempotentie dezelfde aflevering kan herhalen. Schema [offering-association-changed.json](schemas/offering-association-changed.json).

```json
{
  "eventId": "9f3c2e81-4d7a-4b56-8e30-1c6f5b29d407",
  "verbintenisId": "f9b4d1a8-6e27-4c35-9d80-5a2e7f84c139",
  "verbintenisType": "opleidingsprogramma-aanbod-verbintenis",
  "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "oudeToestand": "aangemeld",
  "nieuweToestand": "ingeschreven",
  "gewijzigdOp": "2026-06-08T14:02:00Z"
}
```

## Voorbeeld plaatsingsgroepen

Wat de kernregistratie het planningssysteem laat ophalen: de plaatsingsgroep APO26-1A op het opleidingsprogramma-aanbod, met dertig geplaatste studenten. Van de dertig leden noemt het voorbeeld alleen Jochem, met de verbintenis waarop hij is geplaatst. Schema [placement-group-collection.json](schemas/placement-group-collection.json); een groep volgt [placement-group.json](schemas/placement-group.json).

```json
{
  "plaatsingsgroepen": [
    {
      "id": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "naam": "APO26-1A",
      "aanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
      "aanbodVersie": "0.1.0",
      "aantalLeden": 30,
      "leden": [
        {
          "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
          "verbintenisId": "f9b4d1a8-6e27-4c35-9d80-5a2e7f84c139",
          "geplaatstOp": "2026-06-08"
        }
      ]
    }
  ]
}
```

## Voorbeeld plaatsingsgroep-gewijzigd

De melding dat Jochem aan APO26-1A is toegevoegd, met de omvang van de groep daarna, zodat het planningssysteem op de aantallen kan besluiten zonder de groep op te halen. Schema [placement-group-changed.json](schemas/placement-group-changed.json).

```json
{
  "eventId": "9f3c2e81-4d7a-4b56-8e30-1c6f5b29d407",
  "plaatsingsgroepId": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
  "wijziging": "studentToegevoegd",
  "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
  "gewijzigdOp": "2026-06-08T14:05:00Z",
  "aantalLeden": 30
}
```

## Voorbeeld roosteropdracht

Het planningssysteem levert een leergelegenheid van periode 1 aan bij het roostersysteem, met het lokaaltype en het expertiseprofiel uit het [voorbeeld onderwijsontwerp](#voorbeeld-onderwijsontwerp), het aantal lessen en hun duur, en de twee plaatsingsgroepen die haar afnemen. De groepen staan naast de leergelegenheid en mogen nog leeg zijn. Schema [scheduling-request.json](schemas/scheduling-request.json).

```json
{
  "verzoekId": "da0a666e-04d4-4da4-811b-c22064cf28a1",
  "aanvraagmoment": "2026-06-15T10:00:00Z",
  "periode": {
    "start": "2026-09-01",
    "eind": "2026-11-06"
  },
  "leergelegenheden": [
    {
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "naam": "Baliegesprekken 101, periode 1",
      "onderwijseenheidAanbodId": "04af26e6-96be-480a-8413-87a128164681",
      "onderwijslocatieTypeCode": "skillslab",
      "expertiseOfFunctieprofielId": "8e1dcda7-ef4e-45d0-931a-e47c3c77ddef",
      "aantalLesgelegenheden": 8,
      "lesduur": 120,
      "groepIds": [
        "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
        "ca26d662-48fc-463d-b9d1-b1957ec3d102"
      ],
      "groepssoort": "plaatsingsgroep"
    }
  ],
  "plaatsingsgroepen": [
    {
      "id": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "naam": "APO26-1A",
      "capaciteit": 24
    },
    {
      "id": "ca26d662-48fc-463d-b9d1-b1957ec3d102",
      "naam": "APO26-1B",
      "capaciteit": 24
    }
  ]
}
```

## Voorbeeld roosteruitkomst

Wat het roostersysteem op de [roosteropdracht](#voorbeeld-roosteropdracht) terugmeldt: de leergelegenheid staat op `geroosterd`, met de eerste les van de reeks in Simulatieruimte 2.14 en de docent met personeelsnummer 4711. Het lokaaltype uit de opdracht is hier een lokaal geworden. Schema [scheduling-result.json](schemas/scheduling-result.json).

```json
{
  "verzoekId": "da0a666e-04d4-4da4-811b-c22064cf28a1",
  "toestand": "geroosterd",
  "geroosterdOp": "2026-07-02T14:30:00Z",
  "leergelegenheden": [
    {
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "status": "geroosterd"
    }
  ],
  "lesgelegenheden": [
    {
      "lesgelegenheidId": "2b47d9e6-5c81-4f03-a95d-8e16b7c43052",
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "groepId": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "groepssoort": "plaatsingsgroep",
      "aanvangstijdstip": "2026-09-01T09:00:00+02:00",
      "eindtijdstip": "2026-09-01T11:00:00+02:00",
      "onderwijslocatieId": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "medewerkerIds": [
        "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04"
      ]
    }
  ],
  "locaties": [
    {
      "id": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "locatieType": "ruimte",
      "naam": "Simulatieruimte 2.14"
    }
  ],
  "medewerkers": [
    {
      "medewerkerId": "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04",
      "personeelsnummer": "4711"
    }
  ]
}
```

## Voorbeeld rooster

Het vastgestelde rooster van periode 1 dat het studentkeuzesysteem bij het roostersysteem ophaalt, met de sleutel op het opleidingsprogramma-aanbod in plaats van op de roosteropdracht. Het draagt dezelfde les als de [roosteruitkomst](#voorbeeld-roosteruitkomst), met de naam en het onderwijseenheid-aanbod waaronder de student haar terugziet. Schema [timetable.json](schemas/timetable.json).

```json
{
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "opleidingsprogrammaAanbodVersie": "0.1.0",
  "periode": {
    "start": "2026-09-01",
    "eind": "2026-11-06"
  },
  "vastgesteldOp": "2026-07-03T14:05:00Z",
  "leergelegenheden": [
    {
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "onderwijseenheidAanbodId": "04af26e6-96be-480a-8413-87a128164681",
      "naam": "Baliegesprekken 101, periode 1",
      "status": "geroosterd"
    }
  ],
  "lesgelegenheden": [
    {
      "lesgelegenheidId": "2b47d9e6-5c81-4f03-a95d-8e16b7c43052",
      "leergelegenheidId": "04070a96-01e0-4958-9f7e-69b429c72eec",
      "groepId": "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748",
      "groepssoort": "plaatsingsgroep",
      "aanvangstijdstip": "2026-09-01T09:00:00+02:00",
      "eindtijdstip": "2026-09-01T11:00:00+02:00",
      "onderwijslocatieId": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "medewerkerIds": [
        "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04"
      ]
    }
  ],
  "locaties": [
    {
      "id": "3c9e1a85-6d72-4b18-8a40-9f25d8e61347",
      "locatieType": "ruimte",
      "naam": "Simulatieruimte 2.14",
      "verdieping": "2"
    }
  ],
  "medewerkers": [
    {
      "medewerkerId": "4a2d7f63-1b95-4e80-9c37-5d81a6f29e04",
      "personeelsnummer": "4711"
    }
  ]
}
```

## Voorbeeld geroosterde verbintenis

De verbintenis die bij het roosteren ontstaat: Jochem op de les uit het [voorbeeld rooster](#voorbeeld-rooster), op het niveau `lesgelegenheid` en in de toestand `geroosterd`, onder zijn verbintenis op de leergelegenheid. Hij volgt de les met zijn plaatsingsgroep, dus is de verbintenis niet tijdelijk. Schema [scheduled-enrolment.json](schemas/scheduled-enrolment.json).

```json
{
  "verbintenisId": "7e94a26d-8c13-4f57-b021-3d75e8c4196a",
  "niveau": "lesgelegenheid",
  "bovenliggendVerbintenisId": "084ebac2-6ca8-44fc-b3f9-efca5b7bd1bd",
  "toestand": "geroosterd",
  "toestandGewijzigdOp": "2026-07-03T14:05:00Z",
  "studentId": "c4a2e918-7b36-4d50-8e29-1f6b3a97d824",
  "aanbodId": "2b47d9e6-5c81-4f03-a95d-8e16b7c43052",
  "plaatsingsgroepIds": [
    "a3d9e6c5-2f18-4970-8b43-6d1c5e92a748"
  ],
  "tijdelijk": false
}
```

## Voorbeeld rooster-vastgesteld

De melding dat het rooster van periode 1 vaststaat, met de plek waar het studentkeuzesysteem het ophaalt. Met `eventType` `verbintenis-geroosterd` meldt dezelfde vorm dat de verbintenissen op het rooster klaarstaan. Schema [schedule-notification.json](schemas/schedule-notification.json).

```json
{
  "eventId": "9f3c2e81-4d7a-4b56-8e30-1c6f5b29d407",
  "eventType": "rooster-vastgesteld",
  "opgetredenOp": "2026-07-03T14:05:12Z",
  "opleidingsprogrammaAanbodId": "8c494250-b67a-4666-a762-6f9ec1e70aff",
  "periode": {
    "start": "2026-09-01",
    "eind": "2026-11-06"
  },
  "bronUrl": "https://rooster.instelling.nl/geroosterd-aanbod?programmaAanbodId=8c494250-b67a-4666-a762-6f9ec1e70aff&periode=2026-09-01"
}
```

## Voorbeeld resultaatstructuur met beoordelingsschalen

De resultaatstructuur die de onderwijscatalogus het studentvolgsysteem laat ophalen, met per resultaateenheid en per toetsonderdeel de schaal waarop het resultaat wordt gegeven. Zonder die schaal kan het studentvolgsysteem een resultaat niet tegen een grens leggen. Schema [result-structure.json](schemas/result-structure.json), met de overlay [assessment-scale.json](schemas/assessment-scale.json).

```json
{
  "onderwijsspecificaties": [
    {
      "id": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "specificatieType": "examenplanspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": null,
      "geldtVoor": "7ae25c1e-ee27-43a2-a001-761ee39ea5c7",
      "leeruitkomstId": "b84dc98b-6c5f-4ee8-bdfb-40b2639ca5a4",
      "leeruitkomst": {
        "type": "kwalificatie",
        "code": "27141"
      },
      "naam": "Resultaatstructuur Apothekersassistent",
      "omschrijving": "Alle kerntaken voldoende, de keuzedeelruimte gevuld en afgerond, en het basisdeel behaald.",
      "aggregatie": "allenVoldoende",
      "resultaatmodel": {
        "schaal": "voldoende-onvoldoende"
      },
      "status": "vastgesteld",
      "geldigVanaf": "2026-09-01",
      "geldigTot": null,
      "manifest": [
        {
          "specificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        }
      ]
    },
    {
      "id": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": {
        "type": "kerntaak",
        "code": "B1-K1"
      },
      "beoordeelt": "402c2342-d897-4df4-a667-7fc5bd930944",
      "naam": "Resultaat kerntaak B1-K1",
      "weging": 1,
      "aggregatie": "gewogenGemiddelde",
      "resultaatmodel": {
        "schaal": "cijfer-1-10",
        "cesuur": 5.5,
        "decimalen": 1
      },
      "verplicht": true,
      "status": "vastgesteld",
      "manifest": [
        {
          "specificatieId": "941f180d-b0af-4933-a580-6ab654dfadda",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "6061f30c-e8fd-44b8-a553-e3078c07dc75",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        },
        {
          "specificatieId": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea",
          "versie": "0.1.0",
          "relatie": "onderdeel"
        }
      ],
      "schaal": {
        "schaalsoort": "voldoendeOnvoldoende",
        "voldoendegrens": "voldoende"
      }
    },
    {
      "id": "941f180d-b0af-4933-a580-6ab654dfadda",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "12301838-92d4-4040-aea2-050bb131ceb7",
      "leeruitkomst": {
        "type": "kerntaak",
        "code": "B1-K1"
      },
      "naam": "Proeve van bekwaamheid B1-K1",
      "aard": "summatief",
      "toetsvorm": "proeveVanBekwaamheid",
      "weging": 2,
      "resultaatmodel": {
        "schaal": "cijfer-1-10",
        "cesuur": 5.5,
        "decimalen": 1
      },
      "verplicht": true,
      "status": "vastgesteld",
      "schaal": {
        "schaalsoort": "cijfer",
        "voldoendegrens": "5.5",
        "ondergrens": "1.0",
        "bovengrens": "10.0"
      }
    },
    {
      "id": "6061f30c-e8fd-44b8-a553-e3078c07dc75",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "leeruitkomst": {
        "type": "werkproces",
        "code": "B1-K1-W1"
      },
      "naam": "Praktijktoets baliegesprek (OSCE)",
      "aard": "summatief",
      "toetsvorm": "praktijkopdracht",
      "weging": 1,
      "resultaatmodel": {
        "schaal": "cijfer-1-10",
        "cesuur": 5.5,
        "decimalen": 1
      },
      "verplicht": true,
      "status": "vastgesteld",
      "schaal": {
        "schaalsoort": "cijfer",
        "voldoendegrens": "5.5",
        "ondergrens": "1.0",
        "bovengrens": "10.0"
      }
    },
    {
      "id": "f004ba43-1e0b-4b8f-a677-0644ce29f4ea",
      "specificatieType": "toetsonderdeelspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "0512c773-9c1b-42c4-ae0d-9af8554f2462",
      "leeruitkomstId": "78f25d62-9fd4-45c4-aa04-3d22f59213f5",
      "leeruitkomst": {
        "type": "werkproces",
        "code": "B1-K1-W1"
      },
      "naam": "Formatieve voortgang baliegesprek",
      "aard": "formatief",
      "toetsvorm": "criteriumgesprek",
      "weging": 0,
      "resultaatmodel": {
        "schaal": "voldoende-onvoldoende"
      },
      "verplicht": false,
      "status": "concept",
      "schaal": {
        "schaalsoort": "cijfer",
        "voldoendegrens": "5.5",
        "ondergrens": "1.0",
        "bovengrens": "10.0"
      }
    },
    {
      "id": "df0d3e50-c7c3-416e-b694-12fe5791eb7c",
      "specificatieType": "resultaateenheidspecificatie",
      "versie": "0.1.0",
      "bovenliggendSpecificatieId": "08b4656d-27ec-4175-8c1b-1f1d51780785",
      "beoordeelt": "fb5be5ae-faa0-4b4b-8085-474fce9aae08",
      "naam": "Resultaat keuzedelen",
      "omschrijving": "Welke keuzedeelresultaten meetellen staat in de regelset.",
      "weging": 1,
      "aggregatie": "minimaalAantal",
      "resultaatmodel": {
        "schaal": "voldoende-onvoldoende"
      },
      "verplicht": true,
      "status": "vastgesteld",
      "schaal": {
        "schaalsoort": "voldoendeOnvoldoende",
        "voldoendegrens": "voldoende"
      }
    }
  ]
}
```
