# C'è spazio per una startup di geolocalizzazione e navigazione AI dentro gli hub?

*Data dell'analisi: 8 dicembre 2026. Core business valutato: posizionamento indoor dentro grandi hub (aeroporti, stazioni, hub intermodali) e indicazione del percorso corretto tramite AI.*

**Metodo.** Ogni numero ha una fonte (in fondo). Le parti marcate **[STIMA]** sono mie elaborazioni con ipotesi dichiarate. "Non trovato" significa che la ricerca non ha dato riscontri, non che la cosa non esista.

> Nota: ho interpretato "hub logistici" come **hub di trasporto passeggeri** (aeroporti, stazioni), coerentemente con il progetto InMove. Se invece si intendono magazzini e centri logistici merci, il mercato è diverso (RTLS per asset e operatori): vedi §7.

---

## 1. Risposta breve

**Sì, c'è spazio, ed è più interessante dell'app di mobilità generalista.** Il problema è reale e misurabile, il mercato cresce, in Italia i grandi hub non offrono una vera navigazione indoor passo passo e c'è una spinta normativa (accessibilità). **Ma solo come business B2B/B2B2C** venduto ai gestori degli hub (aeroporti, FS/RFI/Grandi Stazioni, metropolitane), non come app consumer autonoma. E solo se la tecnologia evita il costo dei beacon e l'AI si collega ai dati in tempo reale (cambio gate, cambio binario, ritardi), cosa che i fornitori di mappe statiche fanno poco.

---

## 2. Il problema esiste ed è grande

| Indicatore | Dato | Fonte |
|---|---|---|
| Passeggeri aeroporti italiani 2025 | **229,7 milioni** (+5%) | ENAC |
| Fiumicino 2025 | **50,9 milioni** (22% del totale) | ENAC / ADR |
| Traffico aereo internazionale | **68%** del totale (157,2 mln): molti passeggeri non conoscono lo scalo e non parlano italiano | ENAC |
| Viaggiatori in transito nelle stazioni RFI 2025 | **1,40 miliardi** | RFI |
| Visite nelle 14 Grandi Stazioni 2025 | **810 milioni** | ItaliaOggi / Grandi Stazioni Retail |
| Milano Centrale 2025 | **~98 milioni** di transiti (oltre 260 mila al giorno) | ItaliaOggi |
| Passeggeri che hanno evitato un viaggio per lo stress previsto | **42%** (sondaggio su 7.500 passeggeri) | SITA, 2025 |
| Aeroporti che aumenteranno gli investimenti in AI nei prossimi 2 anni | **73%** | SITA Air Transport IT Insights |

### Cosa offrono oggi i grandi hub italiani (per quanto trovato)
- **Aeroporti di Roma:** mappe digitali interattive dei terminal e un'app generale con molti servizi; **non ho trovato** prove di posizionamento in tempo reale o di navigazione passo passo.
- **RFI:** un documento FS del 2016 prevedeva un'app con "guida negli spazi di stazione tramite geolocalizzazione indoor" per le persone a ridotta mobilità; **non ho trovato** conferma che sia stata rilasciata. Esistono l'app SalaBlu+ (prenotazione assistenza, dal 2019) e le schede di accessibilità delle oltre 2.000 stazioni.
- **Google Maps:** Live View indoor (realtà aumentata) esiste dal 2021 in alcuni aeroporti e centri commerciali (USA, Tokyo, Zurigo, Sydney); le nuove funzioni AI di Maps del 2026 (Gemini, "Ask Maps") sono inizialmente **solo negli USA**. Non ho trovato copertura indoor per hub italiani.
- **Apple Maps:** nessuna informazione recente sugli interni degli aeroporti.

---

## 3. Dimensione del mercato

| Fonte | 2025 | Proiezione |
|---|---|---|
| MarketsandMarkets ("indoor location", definizione stretta) | 15,0 mld $ | 50,1 mld $ al 2031 (CAGR 22,3%) |
| Mordor Intelligence | 31,3 mld $ | 136,3 mld $ al 2030 (CAGR 34,2%) |
| Grand View Research | 20,4 mld $ (2023) | 174,0 mld $ al 2030 (CAGR 37,6%) |

Anche nella stima più prudente il mercato cresce di oltre il 20% l'anno. Il segmento "trasporti/hub" è una parte di questo totale; **non ho trovato** un dato separato per aeroporti e stazioni o per l'Italia.

---

## 4. Concorrenza

| Operatore | Profilo | Dati verificati |
|---|---|---|
| **Mappedin** (Canada) | Mappe indoor per centri commerciali, aeroporti, stadi | Series B da 24,5 mln $ (annunciata apr. 2026), oltre 35 mln $ raccolti in totale; obiettivo: mappatura indoor a scala di città |
| **Pointr** (UK) | Posizionamento e mappatura AI, partner Siemens | Dichiara oltre 7 miliardi di piedi quadrati coperti (ospedali, aeroporti, centri congressi); notizia (da verificare) di acquisizione di Purple Maps nel 2026; dati sui finanziamenti contraddittori |
| **Situm** (Spagna) | Piattaforma di posizionamento e wayfinding | Clienti citati: AENA (aeroporti spagnoli), El Corte Inglés |
| **MapsPeople / MapsIndoors** (Danimarca) | Mappe indoor per uffici, aeroporti, stadi | Nessun cliente italiano trovato |
| **Navigine** | Posizionamento indoor | Oltre 1.000 installazioni dichiarate; listino: app aeroportuale con **100.000 m² a 1.000 $/mese** (sviluppo app escluso) |
| **Niantic Spatial** (USA) | Posizionamento visivo (VPS) con la fotocamera, precisione quasi centimetrica nelle aree mappate | Nata con 250 mln $; partnership con Snap; prototipo NaviNote per ciechi e ipovedenti |
| **Google** | Live View indoor, Maps con Gemini | Vedi §2 |
| **SITA** | Fornitore IT storico degli aeroporti | Citato come fornitore di wayfinding; nessun dato di prezzo trovato |

**Consolidamento:** Inpixon (che aveva comprato Jibestream, società di wayfinding) ha venduto il suo ramo di posizionamento indoor; Pointr starebbe acquisendo. È un settore in cui i piccoli vengono comprati: **l'acquisizione è un'uscita realistica** per una startup con buona tecnologia e clienti di riferimento.

**Startup italiane del settore:** **non ho trovato** startup italiane finanziate con questo core business specifico (nell'analisi precedente le startup italiane della mobilità finanziate erano su guida autonoma, robotica, sharing, scuole guida). Poca concorrenza locale diretta, ma anche nessun precedente di raccolta in Italia su questo tema.

---

## 5. Prezzi e costi: dove si gioca il margine

- **Hardware a beacon:** 10-25 $ l'uno (precisione 1-3 m); ancore UWB 200-500 $. Ma installazione, servizio e manutenzione sono stati stimati (Forrester, via Phocuswire) in circa **300 $ per beacon**. Gatwick e Schiphol hanno usato **oltre 2.000 beacon ciascuno**.
- **Progetto completo:** l'aeroporto di Orlando ha speso circa **500.000 $** tra app e beacon, più un piccolo canone annuo di hosting.
- **Prezzo del solo posizionamento:** il listino Navigine (1.000 $/mese per 100.000 m²) indica che **il posizionamento da solo tende a diventare una commodity a basso prezzo**.

**Conclusione:** il valore (e il margine) non sta nel "pallino blu sulla mappa", ma in ciò che c'è sopra:
1. **percorso giusto in base al contesto in tempo reale** (gate o binario cambiato, coda ai controlli, ascensore guasto, tempo residuo all'imbarco);
2. **accessibilità** (persone a ridotta mobilità, ipovedenti, lingue straniere);
3. **dati sui flussi** per il gestore (affollamento, tempi di percorrenza, conversione dei negozi), che sono ciò che SITA indica come nuova leva commerciale degli aeroporti.

Una tecnologia **senza beacon** (fotocamera/VPS + sensori del telefono + mappe) abbatte il costo d'installazione, che è la principale barriera d'acquisto citata dagli aeroporti.

---

## 6. Fattori favorevoli e rischi

### Favorevoli
- **European Accessibility Act:** dal 28 giugno 2025 i nuovi servizi digitali di trasporto devono essere accessibili; la Commissione chiede ai gestori di riferire sull'accessibilità delle stazioni; l'Autorità di regolazione dei trasporti cita le informazioni su ascensori fuori servizio. AgID ha pubblicato a marzo 2026 le linee guida e ha un tavolo tecnico con il settore trasporti. **Non ho trovato** un obbligo esplicito di navigazione indoor, ma la direzione è chiara.
- **Prova di efficacia per l'accessibilità:** nel test di Niantic Spatial (18 partecipanti, dato dell'azienda) i non vedenti che raggiungevano la destinazione sono passati dal 38% con il GPS standard all'**88%** con la navigazione visiva.
- **Investimenti AI degli aeroporti** in crescita (73%).
- **Riqualificazione delle grandi stazioni** (es. Milano Centrale, lavori in corso nel 2026): ogni riprogettazione è un'occasione per introdurre nuovi servizi digitali.

### Rischi
1. **Ciclo di vendita lungo:** i clienti sono pochi, grandi e spesso pubblici o regolati (gare d'appalto). Servono 12-24 mesi per chiudere contratti **[STIMA basata sulla natura dei clienti]**.
2. **Google:** se porta in Italia la navigazione indoor con AI, la versione consumer gratuita diventa difficile da battere. Difesa: essere **dentro le app ufficiali dei gestori** (SDK/white label) e avere dati operativi che Google non ha (gate, binari, ascensori, code).
3. **I gestori preferiscono la propria app** (ADR ne ha già una): quindi vendere come componente da integrare, non come app concorrente.
4. **Precisione:** in grandi spazi aperti e affollati il posizionamento è difficile; un errore di percorso costa fiducia.
5. **Privacy (GDPR):** tracciare i flussi delle persone richiede anonimizzazione e basi giuridiche chiare.
6. **Concentrazione:** pochi clienti = forte dipendenza dal singolo contratto.

---

## 7. Se per "hub logistici" si intendono magazzini e centri merci
Il mercato RTLS (localizzazione in tempo reale di merci, mezzi e operatori) è stimato in **6,7 mld $ nel 2025 → 15,7 mld $ nel 2030** (CAGR 18,6%, MarketsandMarkets), con logistica e automazione del magazzino tra i segmenti in più rapida crescita. È un mercato diverso: hardware (UWB, RFID), integrazione con WMS e carrelli, clienti industriali. Il "percorso corretto via AI" lì significa ottimizzare i percorsi di prelievo (picking) e la sicurezza. Anche qui c'è spazio, ma i concorrenti sono specialisti industriali: andrebbe fatta un'analisi a parte.

---

## 8. Modello di ricavi e previsione **[STIMA]**

Non esistono listini pubblici affidabili per contratti di wayfinding aeroportuale; i due riferimenti trovati sono gli estremi: **~12.000 $/anno** per il solo posizionamento su 100.000 m² (Navigine) e **~500.000 $** di progetto completo una tantum (Orlando).

**Modello consigliato:**
- canone di set-up (mappatura + integrazione con i sistemi informativi del gestore);
- **licenza SaaS annua per hub** (scalata per m² o per passeggeri);
- moduli aggiuntivi: accessibilità, analisi dei flussi, promozione dei negozi;
- eventuale quota sui ricavi commerciali generati (negozi, parcheggi, lounge).

**Esempio illustrativo (ipotesi mie, da validare in trattativa):** 10 hub clienti al 3°-4° anno × licenza 50.000-150.000 €/anno = **0,5-1,5 mln € di ricavi ricorrenti annui**, più i set-up. Per arrivare a ricavi di decine di milioni bisogna **uscire dall'Italia** (Europa, Medio Oriente) o vendere anche a metropolitane, ospedali e fiere, dove la stessa tecnologia funziona.

Riferimento sui volumi: con 229,7 mln di passeggeri aerei e 1,4 mld di transiti nelle stazioni, anche una piccola quota di utilizzo genera molti dati sui flussi, che sono ciò che rende difendibile il prodotto.

---

## 9. Raccomandazioni operative

1. **Posizionarsi come B2B2C:** SDK e white label da integrare nelle app di ADR, SEA, FS/RFI, Grandi Stazioni, metropolitane; l'app InMove resta la vetrina e il banco di prova.
2. **Tecnologia senza beacon** (VPS/fotocamera + sensori) per abbattere il costo d'installazione: è il principale argomento di vendita.
3. **L'AI deve usare i dati operativi in tempo reale** (gate, binari, ritardi, ascensori, code): è ciò che distingue da Mappedin/MapsPeople (mappe) e da Google (dati non operativi).
4. **Entrare dall'accessibilità:** pilota con un hub sul percorso delle persone a ridotta mobilità/ipovedenti, legato agli obblighi EAA. Budget e motivazione del cliente sono più chiari.
5. **Un pilota misurabile** in un hub medio (aeroporto regionale o grande stazione) prima di puntare a Fiumicino o Milano Centrale: misurare precisione, tempo risparmiato, uso, incremento delle vendite nei negozi.
6. **Pensare da subito all'uscita:** il settore si sta consolidando (Inpixon, Pointr); clienti di riferimento + tecnologia propria rendono la startup acquisibile.

---

## 10. Limiti
- Nessun dato trovato su: dimensione del segmento "hub di trasporto" in Italia, prezzi dei contratti SITA/Mappedin/Pointr, clienti italiani dei fornitori esteri, stato reale del progetto indoor di RFI.
- Le stime di mercato sono di società di ricerca commerciali con definizioni diverse.
- Il test NaviNote è un dato dichiarato dall'azienda su 18 persone.

---

## Fonti
- Mercato indoor: https://www.marketsandmarkets.com/blog/ICT/indoor-location-market ; https://www.mordorintelligence.com/industry-reports/indoor-positioning-and-navigation-market ; https://www.grandviewresearch.com/industry-analysis/indoor-positioning-navigation-market-report
- Mappedin: https://betakit.com/mappedin-eyes-city-wide-indoor-mapping-with-24-5-million-series-b-round/ ; https://www.mappedin.com/resources/news/mappedin-series-b/
- Pointr: https://www.siemens.com/lv-lv/products/pointr-ai-mapping-indoor-location/ ; https://pitchbook.com/profiles/company/113974-66 ; https://memoori.com/tag/indoor-positioning/?amp=1
- Situm: https://www.cbinsights.com/company/situm/customers
- Navigine prezzi: https://navigine.com/pricing/ ; https://navigine.com/industries/transportation/navigation-and-positioning-inside-airports/
- Costi beacon e progetti: https://www.phocuswire.com/Why-airports-are-slow-to-install-beacons ; https://framesixty.com/indoor-navigation-solution/ ; https://techcrunch.com/?p=1495609 ; https://www.gim-international.com/content/article/indoor-wayfinding-at-amsterdam-airport
- Inpixon: https://www.barchart.com/story/news/44925/xti-aerospace-divests-inpixon-rtls-business-to-focus-on-drone-and-uas-leadership ; https://www.geoawesomeness.com/inpixon-indoor-mapping-jibestream-acquisition/
- Niantic Spatial: https://www.geekwire.com/2026/from-pokemon-go-to-physical-ai-niantic-spatial-unveils-its-global-3d-mapping-platform/ ; https://www.nianticspatial.com/campaigns/spatial-ai-navigation-wayfinding ; https://nianticspatial.com/blog/niantic-spatial-day-one
- Google Maps: https://www.macworld.com/article/342049/google-maps-can-now-give-you-directions-inside-a-mall-or-airport.html ; https://www.macrumors.com/2026/03/12/google-maps-gemini-integration/
- ADR: https://www.adr.it/en/web/aeroporti-di-roma-en/digital-airport ; https://www.adr.it/aeroporto-digitale
- RFI: https://fsitaliane.it/content/dam/fsitaliane/Documents/impegno/stakeholder-engagement/qualità-dei-servizi/L%27innovazione%20tecnologica%20per%20una%20piena%20fruizione%20delle%20informazioni%20nella%20stazione.pdf ; https://www.fsitaliane.it/en/media/press-releases/2019/2/13/rfi-presents-the-salablu-app.html ; https://www.rfi.it/it/stazioni/pagine-stazioni/accessibilita.html ; https://www.rfi.it/it/news-e-media/comunicati-stampa-e-news/2026/8/4/on-line-i-dati-relativi-al-numero-dei-viaggiatori-nel-2025.html
- Grandi Stazioni: https://www.italiaoggi.it/marketing-e-media/marketing/grandi-stazioni-piazze-per-i-brand-igldhi0z ; https://www.italiaoggi.it/marketing-e-media/marketing/milano-centrale-un-futuro-da-destinazione-urbana-r28cb24w
- ENAC traffico 2025: https://www.enac.gov.it/news/enac-pubblica-i-dati-di-traffico-2025-5-rispetto-al-2024-per-oltre-2297-milioni-di-passeggeri-negli-aeroporti-italiani/ ; https://tg24.sky.it/economia/2026/01/20/passeggeri-aeroporti-italiani-2025-dati-enac
- SITA: https://www.sita.aero/resources/surveys-reports/passenger-it-insights-2025/ ; https://www.sita.aero/resources/surveys-reports/air-transport-it-insights-2025/
- Accessibilità (EAA): https://commission.europa.eu/news-and-media/news/eu-becomes-more-accessible-all-2025-07-31_it ; https://schiphol.nl/en/aviation-solutions/blog/european-accessibility-act-impact-on-airports ; https://www.agid.gov.it/it/notizie/european-accessibility-act-eaa-pubblicate-le-linee-guida-agid-sullaccessibilita-dei-servizi ; https://www.autorita-trasporti.it/wp-content/uploads/2026/03/Parere-n.-25_2025_signed.pdf
- RTLS logistica: https://www.marketsandmarkets.com/Market-Reports/real-time-location-system-market-1322.html
