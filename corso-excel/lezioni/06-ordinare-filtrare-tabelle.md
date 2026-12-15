# Lezione 06 — Ordinare, filtrare e usare le Tabelle
⏱️ 30 minuti · 📂 `esercizi/06-tabelle.xlsx`

**Obiettivo:** trasformare un elenco in una **Tabella** Excel e trovare in pochi clic le informazioni che cerchi.

---

## 🎯 Teoria essenziale (10 min)

### Come deve essere un elenco "sano"
- Una sola riga di intestazione, con nomi unici
- Nessuna riga o colonna completamente vuota in mezzo
- Un tipo di dato per colonna (solo date, solo numeri…)
- Niente celle unite

### Le Tabelle (Ctrl+T)
Clicca dentro l'elenco e premi **Ctrl+T** (o *Inserisci → Tabella*). Ottieni:
- righe a bande colorate e **filtri automatici** sulle intestazioni;
- la tabella **si espande da sola** quando aggiungi righe;
- le formule si copiano automaticamente su tutta la colonna;
- la **riga Totale** (*Progettazione tabella → Riga totale*) con menu per somma, media, conteggio…;
- formule leggibili: `=[@Quantità]*[@Prezzo]` invece di `=D2*E2`.

Dai sempre un nome alla tabella (*Progettazione tabella → Nome tabella*, es. `Vendite`).

### Ordinare
- Ordine semplice: freccia del filtro → *Ordina dalla A alla Z* / *dal più grande al più piccolo*.
- Ordine su più livelli: *Dati → Ordina* → *Aggiungi livello* (es. prima per Regione, poi per Importo decrescente).

### Filtrare
- Freccia del filtro → spunta i valori da mostrare.
- *Filtri per numeri* (maggiore di, primi 10…), *Filtri per date* (questo mese, trimestre…), *Filtri per testo* (contiene…).
- Per togliere tutti i filtri: *Dati → Cancella*.
- **Filtro dei dati (slicer):** *Progettazione tabella → Inserisci filtro dei dati*: pulsanti cliccabili, molto comodi.

> 💡 Con un filtro attivo, la **SUBTOTALE** della riga Totale somma solo le righe visibili: perfetto per analisi veloci.

---

## 🛠️ Pratica guidata (15 min)

Apri `06-tabelle.xlsx`: 120 vendite di un negozio di articoli sportivi.

1. Clicca in una cella dei dati e premi **Ctrl+T** → OK. Rinomina la tabella in `Vendite`.
2. Aggiungi una colonna: in `H1` scrivi `Totale`. In `H2` scrivi `=` e clicca su `E2`, poi `*` e clicca su `F2`. Excel scrive `=[@Quantità]*[@Prezzo]` e riempie tutta la colonna da solo.
3. Attiva la **Riga totale** e imposta *Somma* sotto la colonna Totale.
4. Ordina per **Totale** dal più grande al più piccolo: qual è la vendita più alta?
5. Filtra solo la regione **Nord**: guarda come cambia la riga totale.
6. Aggiungi un **filtro dei dati** per *Categoria* e prova a cliccare sui pulsanti.
7. Ordinamento a due livelli: *Dati → Ordina* → Regione (A→Z), poi Totale (decrescente).

---

## ✅ Verifica (5 min)

Mini-sfida: quanto ha incassato in totale **Laura** con la categoria **Running** a **marzo**?

<details><summary>Soluzione</summary>

Filtra Venditore = Laura, Categoria = Running, Data → *Filtri per date → Tutte le date nel periodo → Marzo*. Leggi la riga totale. (Il valore esatto è nel foglio *Soluzione*.)
</details>

**Hai imparato:** Tabelle, riferimenti strutturati, riga totale, ordinamento multi-livello, filtri e slicer.
