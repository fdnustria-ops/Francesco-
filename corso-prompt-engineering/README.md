# Corso di Prompt Engineering con Claude
### Da casa, 2 sere a settimana, 8 settimane (versione rapida: 5 settimane)

> **Obiettivo finale:** usare Claude in modo professionale, ottenere risultati affidabili e ripetibili, e costruirti una **libreria personale di prompt** e un **progetto finale** da mostrare nel tuo portfolio o sul lavoro.

---

## Come funziona

| Voce | Dettaglio |
|---|---|
| **Durata** | 8 settimane × 2 sere = **16 sessioni** |
| **Sessione tipo** | 90 minuti: 20' video · 20' teoria · 40' esercizio · 10' diario |
| **Strumenti** | Account Claude (claude.ai, il piano gratuito basta per iniziare; Pro consigliato da metà corso), un quaderno o file "Diario del corso", una cartella "Libreria prompt" |
| **Sere consigliate** | Martedì e giovedì (lascia almeno un giorno tra le due sessioni) |
| **Versione rapida (1 mese abbondante)** | Fai solo le sessioni senza la sigla *(opzionale)*: 10 sessioni in 5 settimane |

### Struttura di ogni sessione
1. 🎬 **Video** (20') – guarda i video indicati
2. 📖 **Concetti chiave** (20') – rileggi gli appunti della sessione qui sotto
3. 🛠️ **Laboratorio** (40') – esercizio pratico su Claude
4. 📝 **Diario** (10') – annota: cosa ha funzionato, cosa no, il prompt migliore della serata → salvalo nella [Libreria prompt](./libreria-prompt.md)

---

## 🎬 Dove trovare i video in italiano

Ho scelto fonti **affidabili e gratuite**. Le uniche fonti davvero ufficiali (Anthropic) sono in inglese: si seguono senza problemi con i **sottotitoli tradotti in italiano**.

**Come attivare i sottotitoli in italiano su YouTube:** ⚙️ Impostazioni → Sottotitoli → *Traduzione automatica* → Italiano.

| Fonte | Lingua | Link |
|---|---|---|
| **Anthropic Academy** – corsi gratuiti ufficiali con certificato (*Claude 101*, *AI Fluency: Framework & Foundations*, *Claude Code 101*…) | EN + sottotitoli IT | https://anthropic.skilljar.com/ |
| **Documentazione ufficiale di prompt engineering** | 🇮🇹 Italiano | https://platform.claude.com/docs/it/build-with-claude/prompt-engineering/overview |
| **Blog Claude: best practice di prompt engineering** | 🇮🇹 Italiano | https://claude.com/it/blog/best-practices-for-prompt-engineering |
| **Tutorial pratici di Claude** | 🇮🇹 Italiano | https://claude.com/it/resources/tutorials |
| **Tutorial interattivo di prompt engineering di Anthropic** (notebook, per la parte avanzata) | EN | https://github.com/anthropics/prompt-eng-interactive-tutorial |
| **Video di creator italiani su YouTube** | 🇮🇹 Italiano | link di ricerca già pronti in ogni sessione |

> ⚠️ **Nota onesta:** i canali italiani cambiano spesso e non ho potuto verificare singoli video uno per uno. Per questo, in ogni sessione trovi un **link di ricerca YouTube già pronto** in italiano. Scegli un video che rispetti questi criteri:
> - pubblicato **negli ultimi 12 mesi** (filtro: *Data di caricamento → Quest'anno*);
> - **10–30 minuti**, con dimostrazioni pratiche a schermo;
> - nessuna promessa del tipo "diventa ricco con l'AI".

---

## 🗓️ Calendario

| Sett. | Sera A | Sera B |
|---|---|---|
| **1** – Fondamenta | [S1 · Come "pensa" un LLM e come funziona Claude](#s1--come-pensa-un-llm-e-come-funziona-claude) | [S2 · Il prompt chiaro e diretto](#s2--il-prompt-chiaro-e-diretto) |
| **2** – Struttura | [S3 · Contesto, ruolo e pubblico](#s3--contesto-ruolo-e-pubblico) | [S4 · Tag XML e prompt strutturati](#s4--tag-xml-e-prompt-strutturati) |
| **3** – Tecniche base | [S5 · Esempi (few-shot)](#s5--esempi-few-shot) | [S6 · Formato dell'output](#s6--formato-delloutput) |
| **4** – Ragionamento | [S7 · Far ragionare Claude passo passo](#s7--far-ragionare-claude-passo-passo) | [S8 · Ridurre errori e "allucinazioni"](#s8--ridurre-errori-e-allucinazioni) *(opzionale)* |
| **5** – Flussi di lavoro | [S9 · Catene di prompt](#s9--catene-di-prompt) | [S10 · Lavorare con documenti lunghi](#s10--lavorare-con-documenti-lunghi) |
| **6** – Claude da professionista | [S11 · Progetti, istruzioni e Skill](#s11--progetti-istruzioni-e-skill) | [S12 · Artifact, analisi dati e ricerca](#s12--artifact-analisi-dati-e-ricerca) *(opzionale)* |
| **7** – Qualità e oltre | [S13 · Valutare e migliorare i prompt](#s13--valutare-e-migliorare-i-prompt) *(opzionale)* | [S14 · Introduzione ad agenti, API e Claude Code](#s14--introduzione-ad-agenti-api-e-claude-code) *(opzionale)* |
| **8** – Progetto finale | [S15 · Progetto finale: costruzione](#s15--progetto-finale-costruzione) | [S16 · Progetto finale: test e presentazione](#s16--progetto-finale-test-e-presentazione) |

**Versione rapida (5 settimane):** S1-S2 · S3-S4 · S5-S6 · S7-S9 · S10-S11 + progetto finale ridotto (S15-S16 in un weekend).

---

# 📚 Le sessioni

## SETTIMANA 1 – Fondamenta

### S1 · Come "pensa" un LLM e come funziona Claude
**🎬 Video**
- Anthropic Academy → corso **"AI Fluency: Framework & Foundations"**, prime lezioni (sottotitoli IT)
- YouTube (IT): [cos'è un LLM spiegato semplice](https://www.youtube.com/results?search_query=come+funziona+un+large+language+model+spiegato+semplice)

**📖 Concetti chiave**
- Un LLM **prevede il testo più probabile** a partire da ciò che gli scrivi: non legge nel pensiero. **La qualità della risposta dipende dalla qualità del contesto.**
- Claude non ricorda nulla tra una chat e l'altra (salvo Progetti/memoria): ogni chat parte da zero.
- **Le 4D dell'AI Fluency:** *Delega* (cosa affidare all'AI), *Descrizione* (come chiederlo), *Discernimento* (valutare l'output), *Diligenza* (usarla in modo responsabile).
- Limiti: può sbagliare con sicurezza, può non sapere i fatti più recenti, non va usata per decisioni critiche senza verifica.

**🛠️ Laboratorio**
1. Crea un account su claude.ai e su anthropic.skilljar.com.
2. Chiedi a Claude la stessa cosa in 3 modi: *"Scrivi una email"* → *"Scrivi una email al mio capo"* → *"Scrivi una email al mio capo Marco per chiedere un giorno di ferie venerdì 20, tono cordiale ma professionale, massimo 5 righe"*. Confronta i 3 risultati.
3. Elenca 10 attività del tuo lavoro/vita: segna con ✅ quelle da delegare a Claude, ⚠️ quelle con supervisione, ❌ quelle da non delegare.

**📝 Diario:** perché la terza email è migliore? Scrivilo con parole tue.

---

### S2 · Il prompt chiaro e diretto
**🎬 Video**
- Anthropic Academy → **"Claude 101"**, lezioni introduttive
- Leggi (IT): [Best practice di prompt engineering](https://claude.com/it/blog/best-practices-for-prompt-engineering)
- YouTube (IT): [come scrivere un prompt efficace](https://www.youtube.com/results?search_query=come+scrivere+un+prompt+efficace+intelligenza+artificiale)

**📖 Concetti chiave**
- **La regola del collega brillante appena assunto:** Claude è bravissimo ma non sa nulla di te, della tua azienda, del tuo obiettivo. Spiegagli tutto come faresti con lui.
- Uno schema base in 5 parti, **C.O.F.T.E.**:
  - **C**ontesto – chi sei, situazione, perché ti serve
  - **O**biettivo – cosa vuoi ottenere esattamente
  - **F**ormato – lunghezza, struttura, stile
  - **T**ono e pubblico – a chi è destinato
  - **E**sclusioni/vincoli – cosa evitare
- Dì **cosa fare**, non solo cosa non fare. Spiega il **perché** di una regola: Claude generalizza meglio.
- Usa istruzioni numerate quando l'ordine conta.

**🛠️ Laboratorio**
Riscrivi questi 3 prompt "pigri" con lo schema C.O.F.T.E., poi confronta prima/dopo:
1. "Fammi un post LinkedIn sull'AI"
2. "Riassumi questo articolo" (incolla un articolo vero)
3. "Dammi idee per il weekend"

**📝 Diario:** salva il tuo modello C.O.F.T.E. nella Libreria prompt come **Template #1**.

---

## SETTIMANA 2 – Struttura

### S3 · Contesto, ruolo e pubblico
**🎬 Video**
- Docs (IT): sezione *"Dare a Claude un ruolo (system prompt)"* nella [guida al prompt engineering](https://platform.claude.com/docs/it/build-with-claude/prompt-engineering/overview)
- YouTube (IT): [role prompting ChatGPT Claude](https://www.youtube.com/results?search_query=role+prompting+tecnica+prompt+italiano)

**📖 Concetti chiave**
- Assegnare un **ruolo** ("Sei un consulente fiscale con 20 anni di esperienza in PMI italiane") cambia lessico, profondità e prospettiva.
- Il ruolo funziona meglio se accompagnato da **contesto concreto**: settore, vincoli, pubblico, cosa è già stato provato.
- Specifica il **pubblico**: "spiegalo a un cliente senza competenze tecniche" ≠ "spiegalo a un ingegnere".
- Più contesto rilevante = meno risposte generiche. Contesto irrilevante = rumore.

**🛠️ Laboratorio**
1. Chiedi a Claude di spiegare *"cos'è l'inflazione"* a: un bambino di 8 anni, un imprenditore, un economista. Osserva le differenze.
2. Crea il tuo **"profilo professionale"**: un testo di 10-15 righe su chi sei, il tuo lavoro, i tuoi clienti, il tuo stile di scrittura. Lo riutilizzerai in tutte le sessioni seguenti (e in S11 nei Progetti).
3. Fatti fare da Claude un'analisi di un problema reale del tuo lavoro, una volta senza profilo e una volta con profilo.

**📝 Diario:** salva il profilo professionale nella Libreria.

---

### S4 · Tag XML e prompt strutturati
**🎬 Video**
- Docs (IT): sezione *"Usare i tag XML"* nella [guida ufficiale](https://platform.claude.com/docs/it/build-with-claude/prompt-engineering/overview)
- YouTube (IT): [prompt strutturati tag XML Claude](https://www.youtube.com/results?search_query=claude+prompt+tag+xml+italiano)

**📖 Concetti chiave**
- Quando un prompt contiene istruzioni **e** materiale (documenti, dati, esempi), separali con tag:
  ```xml
  <istruzioni>Analizza il contratto e segnala le clausole rischiose.</istruzioni>
  <contratto>
  ...testo del contratto...
  </contratto>
  <formato>Tabella: clausola | rischio | suggerimento</formato>
  ```
- I nomi dei tag li scegli tu: l'importante è essere **coerenti** e richiamarli ("nel testo dentro `<contratto>`...").
- Puoi chiedere a Claude di **rispondere** dentro tag (`<analisi>`, `<risposta_finale>`) per separare ragionamento e risultato.

**🛠️ Laboratorio**
1. Prendi una email lunga ricevuta (anonimizzala!) e costruisci un prompt con tag `<email>`, `<contesto>`, `<istruzioni>` per ottenere una risposta.
2. Confronta 2 offerte (di telefonia, assicurazione, fornitori...) mettendole in `<offerta_a>` e `<offerta_b>` e chiedi una tabella comparativa.

**📝 Diario:** salva il prompt "confronto offerte" come **Template #2**.

> 🔒 **Regola di privacy del corso:** non incollare mai dati personali di terzi, password, dati sanitari o informazioni riservate aziendali senza autorizzazione. Anonimizza sempre (nomi → "Cliente A").

---

## SETTIMANA 3 – Tecniche base

### S5 · Esempi (few-shot)
**🎬 Video**
- Docs (IT): sezione *"Usare esempi (multishot prompting)"*
- YouTube (IT): [few shot prompting spiegato](https://www.youtube.com/results?search_query=few+shot+prompting+spiegato+italiano)

**📖 Concetti chiave**
- Mostrare **2-5 esempi** del risultato desiderato è spesso più efficace di mille istruzioni.
- Gli esempi devono essere **vari** (non tutti uguali) e **rappresentativi** dei casi reali, inclusi quelli difficili.
- Racchiudili in `<esempio>` ... `</esempio>`.
- Attenzione: Claude tende a copiare anche dettagli non voluti degli esempi (lunghezza, parole ricorrenti).

**🛠️ Laboratorio**
1. **Classificatore di email:** dai 4 esempi di email etichettate (Urgente / Da gestire / Informativa / Spam) e poi 6 email nuove da classificare.
2. **Il tuo stile:** incolla 3 testi scritti da te (post, email) e chiedi a Claude di scriverne un quarto su un nuovo tema "nel tuo stile". Valuta quanto ti somiglia.

**📝 Diario:** salva "classificatore" come **Template #3**.

---

### S6 · Formato dell'output
**🎬 Video**
- Docs (IT): sezioni su *controllo del formato della risposta*
- YouTube (IT): [AI per creare tabelle report presentazioni](https://www.youtube.com/results?search_query=claude+ai+creare+tabelle+report+italiano)

**📖 Concetti chiave**
- Chiedi formati espliciti: tabella, elenco puntato, JSON, email pronta da inviare, slide (titolo + 3 punti), Markdown.
- Indica **lunghezze precise** ("max 150 parole", "3 paragrafi").
- Lo **stile del tuo prompt influenza lo stile della risposta**: un prompt in prosa scorrevole produce prosa; un prompt pieno di elenchi produce elenchi.
- Per dati da riutilizzare (Excel, gestionali), chiedi CSV o JSON con campi definiti.

**🛠️ Laboratorio**
1. Trasforma lo stesso contenuto (es. "i vantaggi del lavoro da remoto") in: email, tabella, 5 slide, post LinkedIn, JSON con campi `vantaggio`, `spiegazione`, `esempio`.
2. Incolla un testo disordinato (appunti di una riunione) e ottieni un **verbale** con: decisioni, azioni (chi/cosa/entro quando), punti aperti.

**📝 Diario:** salva "verbale riunione" come **Template #4** – ti servirà spesso!

---

## SETTIMANA 4 – Ragionamento

### S7 · Far ragionare Claude passo passo
**🎬 Video**
- Docs (IT): sezioni *"Lasciare pensare Claude (chain of thought)"* e *pensiero esteso (extended thinking)*
- YouTube (IT): [chain of thought prompting](https://www.youtube.com/results?search_query=chain+of+thought+prompting+italiano)

**📖 Concetti chiave**
- Per problemi complessi (analisi, decisioni, calcoli, strategie) chiedi di **ragionare prima di rispondere**: "Prima analizza i pro e i contro dentro `<ragionamento>`, poi dai la raccomandazione in `<risposta>`".
- Su claude.ai puoi attivare il **ragionamento esteso** (extended thinking) per i compiti difficili.
- Chiedi di **considerare alternative** e di **criticare la propria risposta** ("Quali sono le 3 obiezioni più forti a questa proposta?").

**🛠️ Laboratorio**
1. Una decisione reale (es. "acquistare o noleggiare l'auto", "accettare un'offerta di lavoro"): chiedi a Claude una matrice decisionale con criteri pesati, ragionamento esplicito e raccomandazione.
2. **Avvocato del diavolo:** presenta un tuo progetto/idea e chiedi a Claude di smontarlo, poi di proporre come rafforzarlo.

**📝 Diario:** salva "matrice decisionale" come **Template #5**.

---

### S8 · Ridurre errori e "allucinazioni" *(opzionale)*
**🎬 Video**
- Docs (IT): sezione *ridurre le allucinazioni* (guardrail)
- Anthropic Academy → AI Fluency, lezioni su **Discernimento**
- YouTube (IT): [allucinazioni intelligenza artificiale come evitarle](https://www.youtube.com/results?search_query=allucinazioni+intelligenza+artificiale+come+evitarle)

**📖 Concetti chiave**
- **Dai a Claude il permesso di dire "non lo so"**: "Se l'informazione non è nel documento, scrivi 'Non presente'".
- **Ancora le risposte alle fonti:** "Per ogni affermazione cita la frase esatta del documento".
- Chiedi di **distinguere** fatti certi / stime / opinioni.
- Verifica sempre: numeri, date, nomi, riferimenti normativi, citazioni. **La responsabilità finale è tua.**

**🛠️ Laboratorio**
1. Fai domande su un documento (es. regolamento condominiale, contratto, manuale) di cui alcune risposte NON sono nel testo. Prima senza "permesso di non sapere", poi con. Confronta.
2. Crea una **checklist di verifica** personale da usare prima di consegnare qualsiasi lavoro fatto con l'AI.

**📝 Diario:** salva la checklist nella Libreria.

---

## SETTIMANA 5 – Flussi di lavoro

### S9 · Catene di prompt
**🎬 Video**
- Docs (IT): sezione *"Concatenare prompt complessi"* (prompt chaining)
- YouTube (IT): [workflow intelligenza artificiale lavoro produttività](https://www.youtube.com/results?search_query=workflow+claude+ai+produttivit%C3%A0+lavoro+italiano)

**📖 Concetti chiave**
- Un compito grande = **più passaggi piccoli**: ricerca → bozza → revisione → versione finale.
- Ogni passaggio ha un obiettivo chiaro e riceve l'output del precedente (passato dentro tag).
- **Auto-revisione:** dopo la bozza, chiedi a Claude di valutarla con criteri precisi e poi migliorarla.
- Vantaggio: puoi controllare e correggere ad ogni passaggio.

**🛠️ Laboratorio** – Catena in 4 passaggi per un **articolo/newsletter** sul tuo settore:
1. Brainstorming di 10 angolazioni → ne scegli una
2. Scaletta dettagliata → la correggi tu
3. Bozza completa
4. Revisione: "Valuta la bozza da 1 a 10 su chiarezza, originalità, utilità per il lettore; poi riscrivila correggendo i punti deboli"

**📝 Diario:** salva la catena come **Template #6** (4 prompt in sequenza).

---

### S10 · Lavorare con documenti lunghi
**🎬 Video**
- Docs (IT): suggerimenti per **contesti lunghi** (long context)
- YouTube (IT): [analizzare PDF con intelligenza artificiale](https://www.youtube.com/results?search_query=analizzare+pdf+documenti+con+claude+ai+italiano)

**📖 Concetti chiave**
- Con documenti lunghi metti **il documento in alto e la domanda in fondo**.
- Più documenti: ognuno nel suo tag con metadati (`<documento><fonte>...</fonte><contenuto>...</contenuto></documento>`).
- Chiedi prima di **estrarre le citazioni rilevanti**, poi di rispondere basandosi solo su quelle.
- Claude legge PDF, immagini, fogli di calcolo: caricali direttamente.

**🛠️ Laboratorio**
1. Carica un PDF lungo (relazione annuale, bando, manuale tecnico) ed estrai: sintesi in 10 righe, 5 punti chiave, scadenze/numeri importanti, domande aperte.
2. Carica 2-3 documenti e chiedi una sintesi comparativa con citazioni.

**📝 Diario:** salva "analisi documento" come **Template #7**.

---

## SETTIMANA 6 – Claude da professionista

### S11 · Progetti, istruzioni e Skill
**🎬 Video**
- Anthropic Academy → **Claude 101**, lezioni su *Progetti*, *istruzioni personalizzate* e *Skill*
- Tutorial (IT): https://claude.com/it/resources/tutorials
- YouTube (IT): [claude progetti projects tutorial](https://www.youtube.com/results?search_query=claude+projects+progetti+tutorial+italiano)

**📖 Concetti chiave**
- **Progetti:** spazi con istruzioni e documenti permanenti (es. "Progetto Marketing" con profilo aziendale, tono di voce, listino). Ogni chat del progetto parte già informata.
- **Istruzioni personalizzate / preferenze:** il tuo profilo professionale (S3) applicato a tutte le chat.
- **Stili:** modi di scrivere salvati (formale, sintetico, il tuo stile).
- **Skill:** pacchetti di istruzioni riutilizzabili per compiti ricorrenti.

**🛠️ Laboratorio**
1. Crea un **Progetto** per un'area del tuo lavoro: istruzioni (usa profilo + regole di stile) + 2-3 documenti di riferimento.
2. Imposta le tue **preferenze personali** in Impostazioni.
3. Prova 3 compiti nel progetto e confronta con una chat "vuota".

**📝 Diario:** salva le istruzioni di progetto nella Libreria.

---

### S12 · Artifact, analisi dati e ricerca *(opzionale)*
**🎬 Video**
- Anthropic Academy → Claude 101, lezioni su *Artifact*, *analisi* e *ricerca*
- YouTube (IT): [claude artifacts tutorial](https://www.youtube.com/results?search_query=claude+artifacts+tutorial+italiano) · [analisi dati excel con AI](https://www.youtube.com/results?search_query=analisi+dati+excel+con+claude+ai+italiano)

**📖 Concetti chiave**
- **Artifact:** Claude crea contenuti autonomi (documenti, mini-app, grafici, pagine web) visibili a fianco della chat.
- **Analisi dati:** carica un CSV/Excel e chiedi grafici, medie, tendenze. Verifica sempre i numeri su un campione.
- **Ricerca web:** per informazioni aggiornate; chiedi sempre le fonti e aprile.

**🛠️ Laboratorio**
1. Carica un file Excel (spese di casa, vendite, presenze) e chiedi: 3 grafici, 5 insight, 3 azioni consigliate.
2. Fatti creare un artifact utile: una checklist interattiva, un calcolatore (es. preventivi), una mini-dashboard.

---

## SETTIMANA 7 – Qualità e oltre

### S13 · Valutare e migliorare i prompt *(opzionale)*
**🎬 Video**
- Docs (IT): strumenti di **miglioramento dei prompt** (prompt improver / generatore di prompt nella Console)
- Riferimento (EN): corso *Prompt evaluations* in https://github.com/anthropics/courses

**📖 Concetti chiave**
- Un prompt professionale si **testa**: prepara 5-10 input di prova (inclusi casi difficili) e valuta gli output con criteri fissi.
- **Rubrica di valutazione** (da 1 a 5): accuratezza, completezza, formato, tono, utilità.
- **Meta-prompting:** chiedi a Claude di migliorare il tuo prompt: "Ecco il mio prompt `<prompt>...</prompt>`. Ecco un output insoddisfacente `<output>...</output>`. Cosa cambieresti e perché? Riscrivilo."
- Cambia **una variabile alla volta** e annota i risultati.

**🛠️ Laboratorio**
Prendi il tuo Template più usato, crea 6 casi di test, valutalo con la rubrica, fallo migliorare a Claude, ri-testalo. Annota il punteggio prima/dopo.

---

### S14 · Introduzione ad agenti, API e Claude Code *(opzionale)*
**🎬 Video**
- Anthropic Academy → **Claude Code 101** e **Claude Platform 101** (anteprime, sottotitoli IT)
- YouTube (IT): [agenti AI spiegati](https://www.youtube.com/results?search_query=agenti+AI+spiegati+semplice+italiano) · [claude code tutorial](https://www.youtube.com/results?search_query=claude+code+tutorial+italiano)

**📖 Concetti chiave**
- **Agente:** l'AI che non solo risponde, ma **esegue compiti** in più passaggi usando strumenti (navigare, leggere file, scrivere codice, usare app collegate).
- **Connettori:** collegano Claude a Gmail, Google Drive, calendario, ecc.
- **API:** per integrare Claude in software e automazioni (il *system prompt* è il "prompt permanente" di un'applicazione).
- **Claude Code:** Claude che lavora direttamente su file e progetti.
- Il prompt engineering resta fondamentale: un agente con istruzioni vaghe sbaglia in grande.

**🛠️ Laboratorio**
1. Attiva un connettore (es. Google Drive o Gmail) e chiedi un compito multi-passaggio (es. "trova i documenti di ottobre sul progetto X e preparami un riassunto").
2. Scrivi un **system prompt** completo per un ipotetico assistente clienti della tua azienda: ruolo, conoscenze, tono, cosa fare/non fare, quando passare la palla a un umano.

---

## SETTIMANA 8 – Progetto finale

### S15 · Progetto finale: costruzione
Scegli **uno** dei progetti (o proponine uno tuo) e segui la [traccia del progetto finale](./progetto-finale.md):

1. **Assistente professionale personale** – un Progetto Claude completo per un'area del tuo lavoro, con istruzioni, documenti, 5 template collaudati.
2. **Kit di produttività** – 8-10 prompt testati per i tuoi compiti più frequenti (email, verbali, report, analisi), con rubrica e risultati dei test.
3. **Flusso automatizzato** – una catena di prompt (o un agente con connettori) che risolve un problema reale end-to-end.

### S16 · Progetto finale: test e presentazione
- Testa il progetto su almeno **5 casi reali**, misura il **tempo risparmiato** rispetto a prima.
- Prepara una **presentazione di 5 slide** (falla impostare da Claude!): problema → soluzione → prompt chiave → risultati → prossimi passi.
- Ottieni il **certificato** di almeno un corso Anthropic Academy (AI Fluency o Claude 101) da aggiungere al CV/LinkedIn.

---

## ✅ Al termine del corso saprai
- Scrivere prompt chiari, strutturati e ripetibili (C.O.F.T.E., tag XML, esempi, formati)
- Far ragionare Claude su problemi complessi e ridurre gli errori
- Costruire flussi di lavoro a più passaggi e lavorare con documenti lunghi
- Usare Progetti, Skill, Artifact, analisi dati, ricerca e connettori
- Testare e migliorare i prompt con metodo
- Avere una **libreria personale** di 10+ template e un **progetto concreto** da mostrare

## 📂 File del corso
- [README.md](./README.md) – questo programma
- [libreria-prompt.md](./libreria-prompt.md) – la tua libreria di template, già avviata
- [progetto-finale.md](./progetto-finale.md) – traccia e griglia di valutazione del progetto finale
- [diario-del-corso.md](./diario-del-corso.md) – modello per il diario delle sessioni
