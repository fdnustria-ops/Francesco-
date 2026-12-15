# Lezione 13 — Tabelle pivot
⏱️ 30 minuti · 📂 `esercizi/13-pivot.xlsx`

**Obiettivo:** riassumere centinaia di righe in un report in meno di un minuto, senza scrivere formule.

---

## 🎯 Teoria essenziale (10 min)

### Cos'è una pivot
Uno strumento che **raggruppa e totalizza** i dati trascinando i campi in quattro aree:

| Area | Cosa ci metti | Esempio |
|---|---|---|
| **Righe** | le categorie da elencare in verticale | Regione |
| **Colonne** | categorie da elencare in orizzontale | Categoria |
| **Valori** | i numeri da calcolare | Somma di Totale |
| **Filtri** | un filtro su tutto il report | Anno |

### Creare una pivot
1. Clicca dentro i dati (meglio se sono una Tabella, lezione 06).
2. *Inserisci → Tabella pivot → Nuovo foglio di lavoro → OK*.
3. Nel pannello a destra trascina i campi nelle aree.

### Operazioni utili
- **Cambiare calcolo:** clic sul campo in Valori → *Impostazioni campo valore* → Somma, Conteggio, Media, Max…
- **Mostra valori come:** *% del totale complessivo*, *% del totale colonna*… (stessa finestra).
- **Formato numeri:** in *Impostazioni campo valore → Formato numero* (così resta anche dopo l'aggiornamento).
- **Raggruppare le date:** Excel raggruppa in automatico per Anni/Trimestri/Mesi; clic destro su una data → *Raggruppa* per cambiare.
- **Ordinare:** clic destro su un valore → *Ordina dal più grande*.
- **Aggiornare:** se cambiano i dati di origine, clic destro sulla pivot → **Aggiorna** (o *Dati → Aggiorna tutto*). Non si aggiorna da sola!
- **Dettaglio:** doppio clic su un numero della pivot → si apre un nuovo foglio con le righe che lo compongono.
- **Filtri dei dati e Sequenze temporali:** *Analizza tabella pivot → Inserisci filtro dei dati / Inserisci sequenza temporale*.
- **Grafico pivot:** *Analizza → Grafico pivot*.

---

## 🛠️ Pratica guidata (15 min)

Apri `13-pivot.xlsx`: 300 vendite di un anno.

1. Crea una pivot su un nuovo foglio.
2. **Regione** in Righe, **Totale** in Valori → totale per regione. Formatta in €.
3. Aggiungi **Categoria** in Colonne → incrocio regione × categoria.
4. Togli Categoria e metti **Data** in Righe sotto Regione: Excel crea Trimestri/Mesi. Comprimi e espandi con i pulsanti **+ / –**.
5. Trascina **Totale** una seconda volta in Valori e impostalo come *% del totale complessivo*.
6. Aggiungi un **filtro dei dati** su Venditore e una **sequenza temporale** sulla Data.
7. Fai doppio clic su un valore: guarda il foglio di dettaglio, poi eliminalo.

---

## ✅ Verifica (5 min)

Mini-sfida: crea una nuova pivot che mostri, per ogni **Venditore**, il **numero** di vendite e lo **scontrino medio** (media del Totale), ordinata dal venditore con più vendite.

<details><summary>Soluzione</summary>

Righe: Venditore. Valori: Totale → *Conteggio*; Totale (di nuovo) → *Media*. Clic destro su un valore della colonna Conteggio → *Ordina → Dal più grande al più piccolo*.
</details>

**Hai imparato:** aree della pivot, calcoli e percentuali, raggruppamento date, aggiornamento, slicer e sequenze temporali.
