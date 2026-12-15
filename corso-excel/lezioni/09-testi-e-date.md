# Lezione 09 — Testi e date
⏱️ 30 minuti · 📂 `esercizi/09-testi-date.xlsx`

**Obiettivo:** pulire e combinare testi, calcolare scadenze e differenze tra date.

---

## 🎯 Teoria essenziale (10 min)

### Funzioni di testo
| Italiano | Inglese | Esempio | Risultato |
|---|---|---|---|
| `&` / `CONCAT` | CONCAT | `=A2&" "&B2` | `Mario Rossi` |
| `MAIUSC` / `MINUSC` | UPPER / LOWER | `=MAIUSC("roma")` | `ROMA` |
| `MAIUSC.INIZ` | PROPER | `=MAIUSC.INIZ("mario ROSSI")` | `Mario Rossi` |
| `ANNULLA.SPAZI` | TRIM | `=ANNULLA.SPAZI("  ciao   mondo ")` | `ciao mondo` |
| `SINISTRA` / `DESTRA` | LEFT / RIGHT | `=SINISTRA("IT-0042";2)` | `IT` |
| `STRINGA.ESTRAI` | MID | `=STRINGA.ESTRAI("IT-0042";4;4)` | `0042` |
| `LUNGHEZZA` | LEN | `=LUNGHEZZA("Excel")` | `5` |
| `TESTO` | TEXT | `=TESTO(A2;"mmmm aaaa")` | `dicembre 2026` |

💡 **Riempimento rapido (Ctrl+E):** scrivi a mano il risultato desiderato nella prima riga (es. solo il nome), vai alla cella sotto e premi **Ctrl+E**: Excel indovina lo schema e completa tutto.

💡 **Testo in colonne:** *Dati → Testo in colonne* divide "Rossi;Mario;Roma" in tre colonne.

### Le date sono numeri
Per Excel il 1/1/1900 = 1, e ogni giorno vale +1. Per questo puoi sottrarre due date e ottenere i giorni di differenza: `=B2-A2`.

| Italiano | Inglese | Cosa fa |
|---|---|---|
| `OGGI()` | TODAY | data di oggi (si aggiorna) |
| `ANNO` `MESE` `GIORNO` | YEAR MONTH DAY | estrae le parti di una data |
| `DATA(a;m;g)` | DATE | costruisce una data |
| `DATA.MESE(data;n)` | EDATE | stessa data n mesi dopo |
| `FINE.MESE(data;0)` | EOMONTH | ultimo giorno del mese |
| `GIORNI.LAVORATIVI.TOT(inizio;fine)` | NETWORKDAYS | giorni lavorativi tra due date |
| `DATA.DIFF(inizio;fine;"Y")` | DATEDIF | anni compiuti ("M" mesi, "D" giorni) |

👉 **Ctrl+;** inserisce la data di oggi come valore fisso.

---

## 🛠️ Pratica guidata (15 min)

Apri `09-testi-date.xlsx`: anagrafica clienti "sporca" e contratti.

1. In `D2` unisci nome e cognome puliti: `=MAIUSC.INIZ(ANNULLA.SPAZI(A2))&" "&MAIUSC.INIZ(ANNULLA.SPAZI(B2))`.
2. In `E2` estrai la sigla della provincia (le prime 2 lettere del codice cliente in C): `=SINISTRA(C2;2)`.
3. Prova il **Ctrl+E**: in `F2` scrivi a mano l'iniziale del nome seguita dal cognome (es. `M. Rossi`), poi in `F3` premi Ctrl+E.
4. In `I2` calcola l'**età** del cliente da data di nascita (G): `=DATA.DIFF(G2;OGGI();"Y")`.
5. In `J2` calcola la **scadenza** del contratto: 12 mesi dopo la data di firma (H): `=DATA.MESE(H2;12)`. Formatta come data.
6. In `K2` i **giorni mancanti** alla scadenza: `=J2-OGGI()`. Formatta come numero.

---

## ✅ Verifica (5 min)

Mini-sfida: in `L2` mostra il mese di scadenza per esteso, tipo `dicembre 2027`.

<details><summary>Soluzione</summary>

`=TESTO(J2;"mmmm aaaa")` (in Excel inglese `"mmmm yyyy"`).
</details>

**Hai imparato:** pulizia e unione di testi, estrazione di parti, Ctrl+E, calcoli con le date.
