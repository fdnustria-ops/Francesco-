# 📚 La mia libreria di prompt

> Qui salvi i prompt migliori del corso. Le parti tra `[parentesi quadre]` vanno sostituite ogni volta.
> Per ogni template annota: **quando usarlo**, **punteggio** (1-5) e **ultima revisione**.

---

## Template #1 – Schema C.O.F.T.E. (S2)
**Quando usarlo:** qualsiasi richiesta nuova.
```
CONTESTO: Sono [ruolo] presso [azienda/settore]. [Situazione e perché mi serve].
OBIETTIVO: [Cosa voglio ottenere esattamente].
FORMATO: [Tipo di testo, lunghezza, struttura].
TONO E PUBBLICO: [A chi è destinato, registro].
VINCOLI: [Cosa evitare, cosa includere obbligatoriamente].
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Template #2 – Confronto tra opzioni (S4)
```xml
<contesto>Devo scegliere tra queste opzioni per [scopo]. Le mie priorità sono: [priorità in ordine].</contesto>

<opzione_a>
[testo/dati opzione A]
</opzione_a>

<opzione_b>
[testo/dati opzione B]
</opzione_b>

<istruzioni>
1. Crea una tabella comparativa sui criteri: [criteri].
2. Segnala costi nascosti, clausole o rischi.
3. Se un'informazione manca, scrivi "Non indicato" invece di supporre.
4. Concludi con una raccomandazione motivata in base alle mie priorità.
</istruzioni>
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Template #3 – Classificatore con esempi (S5)
```xml
<istruzioni>Classifica ogni email in una delle categorie: Urgente, Da gestire, Informativa, Spam.
Rispondi con una tabella: n. | oggetto | categoria | motivo (max 10 parole).</istruzioni>

<esempi>
<esempio><email>[email 1]</email><categoria>Urgente</categoria></esempio>
<esempio><email>[email 2]</email><categoria>Da gestire</categoria></esempio>
<esempio><email>[email 3]</email><categoria>Informativa</categoria></esempio>
<esempio><email>[email 4]</email><categoria>Spam</categoria></esempio>
</esempi>

<email_da_classificare>
[email nuove, numerate]
</email_da_classificare>
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Template #4 – Verbale di riunione (S6)
```xml
<appunti>
[incolla appunti o trascrizione]
</appunti>

Trasforma gli appunti in un verbale con queste sezioni:
1. **Dati**: data, partecipanti, argomento (se presenti negli appunti)
2. **Sintesi** in massimo 5 righe
3. **Decisioni prese** (elenco)
4. **Azioni**: tabella con Chi | Cosa | Entro quando
5. **Punti aperti** da discutere

Non inventare nomi o scadenze: se mancano scrivi "da definire".
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Template #5 – Matrice decisionale (S7)
```xml
<decisione>[descrivi la scelta da fare]</decisione>
<opzioni>[opzione 1], [opzione 2], [opzione 3]</opzioni>
<contesto>[budget, tempi, vincoli, priorità personali]</contesto>

Prima ragiona dentro <ragionamento>:
- individua 5-7 criteri rilevanti e assegna un peso (totale 100%)
- valuta ogni opzione da 1 a 10 per criterio
- considera rischi e cosa potrebbe andare storto
Poi, dentro <risposta>: tabella con punteggi pesati, raccomandazione, e le 3 obiezioni più forti alla raccomandazione.
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Template #6 – Catena per un articolo (S9)
**Prompt 1 – Idee**
```
Sono [ruolo] e scrivo per [pubblico]. Proponi 10 angolazioni originali su [tema], ognuna con titolo e 1 riga di spiegazione. Evita le idee più banali.
```
**Prompt 2 – Scaletta**
```
Sviluppa l'angolazione n. [X] in una scaletta dettagliata: introduzione con aggancio, 3-5 sezioni con punti chiave ed esempi, conclusione con invito all'azione.
```
**Prompt 3 – Bozza**
```
Scrivi l'articolo completo seguendo la scaletta <scaletta>[scaletta corretta]</scaletta>. Lunghezza: [N] parole. Tono: [tono].
```
**Prompt 4 – Revisione**
```
Valuta la bozza da 1 a 10 su: chiarezza, originalità, utilità per il lettore, scorrevolezza. Indica i 3 punti più deboli. Poi riscrivila correggendoli.
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Template #7 – Analisi di un documento lungo (S10)
```xml
<documento>
[documento o PDF caricato]
</documento>

Domanda/obiettivo: [es. capire se posso partecipare al bando e cosa serve].

1. Estrai prima, dentro <citazioni>, le frasi del documento rilevanti per l'obiettivo.
2. Poi, basandoti solo su quelle citazioni, fornisci:
   - sintesi in 10 righe
   - 5 punti chiave
   - scadenze, importi e numeri importanti (tabella)
   - domande aperte o punti ambigui
Se qualcosa non è nel documento, dillo esplicitamente.
```
Punteggio: __ / 5 · Ultima revisione: ____

---

## Meta-prompt – Migliora il mio prompt (S13)
```xml
<prompt_attuale>
[il tuo prompt]
</prompt_attuale>

<output_ottenuto>
[un output che non ti soddisfa]
</output_ottenuto>

<cosa_volevo>
[descrivi il risultato ideale]
</cosa_volevo>

Analizza perché il prompt non ha prodotto il risultato desiderato, elenca le modifiche che faresti e spiega il motivo di ciascuna. Poi scrivi la versione migliorata completa.
```

---

## Il mio profilo professionale (S3)
```
[10-15 righe: chi sei, cosa fai, settore, clienti, obiettivi, stile di scrittura preferito, cose da evitare]
```

## La mia checklist di verifica (S8)
- [ ] Numeri, date e importi controllati sulla fonte
- [ ] Nomi propri e riferimenti (leggi, norme, prodotti) verificati
- [ ] Nessun dato riservato o personale incluso per errore
- [ ] Il tono è adatto al destinatario
- [ ] Ho riletto tutto prima di inviare/consegnare
- [ ] [aggiungi i tuoi controlli]

---

## Altri template (aggiungi qui i tuoi)
| # | Nome | Quando usarlo | Punteggio |
|---|---|---|---|
| 8 | | | |
| 9 | | | |
| 10 | | | |
