# Lezione 12 — Grafici efficaci
⏱️ 30 minuti · 📂 `esercizi/12-grafici.xlsx`

**Obiettivo:** scegliere il grafico giusto e renderlo chiaro in pochi passaggi.

---

## 🎯 Teoria essenziale (10 min)

### Quale grafico per quale domanda
| Domanda | Grafico |
|---|---|
| Come cambia nel tempo? | **Linee** |
| Chi è più grande? (confronto tra categorie) | **Colonne** (o **Barre** orizzontali se i nomi sono lunghi) |
| Come è composto il totale? | **Colonne in pila** · torta solo se ≤ 4–5 fette |
| C'è relazione tra due numeri? | **Dispersione (XY)** |
| Due misure diverse insieme (es. € e %) | **Combinato** con asse secondario |

### Creare un grafico
1. Seleziona i dati **con le intestazioni**.
2. *Inserisci → Grafici consigliati* (oppure **Alt+F1** per un grafico istantaneo).
3. Con il grafico selezionato compaiono le schede *Progettazione grafico* e *Formato*, e i tre pulsanti a lato: **+** (elementi), **pennello** (stili), **imbuto** (filtri).

### Regole per un grafico pulito
- Un titolo che **dice il messaggio**: "Le vendite crescono del 18% in estate" è meglio di "Vendite".
- Togli ciò che non serve: griglie pesanti, legenda se c'è una sola serie, effetti 3D.
- Etichette dati solo dove aiutano.
- Un colore di evidenza per il dato importante, grigio per il resto.
- Asse verticale da zero per le colonne.

### Sparkline
*Inserisci → Sparkline → Linee*: mini-grafici dentro una cella, ottimi accanto a una tabella.

---

## 🛠️ Pratica guidata (15 min)

Apri `12-grafici.xlsx`: vendite mensili per tre linee di prodotto e un margine %.

1. Seleziona `A1:B13` (Mese + Running) → *Inserisci → Linee*. Dai un titolo-messaggio.
2. Seleziona `A1:D13` → *Colonne raggruppate*. Poi *Progettazione → Cambia tipo → Colonne in pila*: quale funziona meglio per vedere il totale?
3. Grafico **combinato**: seleziona `A1:A13` e `E1:F13` (tieni premuto **Ctrl** per selezioni separate) → *Inserisci → Grafico combinato* → Totale a colonne, Margine % a linea su **asse secondario**.
4. Pulisci uno dei grafici: rimuovi la griglia, aggiungi le etichette dati all'ultimo punto, scegli un colore unico.
5. Seleziona `B15:D15` → *Inserisci → Sparkline → Linee* → intervallo dati `B2:D13`: ottieni un mini-grafico sotto ogni prodotto.

---

## ✅ Verifica (5 min)

Mini-sfida: crea un grafico a **barre orizzontali** con il totale annuo per prodotto (foglio **Riepilogo**), ordinato dal più grande al più piccolo.

<details><summary>Soluzione</summary>

Ordina prima i dati del riepilogo in modo **crescente** (le barre di Excel disegnano la prima riga in basso), poi seleziona nomi e totali → *Inserisci → Barre raggruppate*. In alternativa: *Formato asse verticale → Categorie in ordine inverso*.
</details>

**Hai imparato:** scelta del grafico, creazione, pulizia, grafici combinati, sparkline.
