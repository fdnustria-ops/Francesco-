# Lezione 03 — Le prime formule e il riempimento automatico
⏱️ 30 minuti · 📂 `esercizi/03-prime-formule.xlsx`

**Obiettivo:** scrivere formule con le quattro operazioni e replicarle su centinaia di righe in un secondo.

---

## 🎯 Teoria essenziale (10 min)

### Regola d'oro: tutto inizia con `=`
```
=5+3          → 8
=A2*B2        → moltiplica il contenuto di A2 per B2
=(A2+B2)/2    → media di due celle
```
Usa **riferimenti a celle** (`A2`) invece di scrivere i numeri: se il dato cambia, il risultato si aggiorna da solo.

### Operatori
| Simbolo | Operazione |
|---|---|
| `+` `-` | somma, sottrazione |
| `*` `/` | moltiplicazione, divisione |
| `^` | potenza (`=2^3` → 8) |
| `&` | unisce testi (`=A2&" "&B2`) |

Ordine di calcolo come in matematica: prima parentesi, poi potenze, poi `*` `/`, poi `+` `-`.

### Il quadratino di riempimento
Il piccolo quadrato in basso a destra della cella selezionata:
- **trascinalo** per copiare la formula sulle righe sotto;
- **doppio clic** per riempire automaticamente fino alla fine dei dati accanto.

Quando copi `=B2*C2` una riga sotto, diventa `=B3*C3`: i riferimenti **si spostano** insieme alla formula (lo approfondiamo nella lezione 05).

Il riempimento funziona anche con serie: scrivi `gennaio` e trascina → febbraio, marzo… Scrivi `1` e `2`, selezionali entrambi e trascina → 3, 4, 5…

### Errori comuni
| Errore | Significato |
|---|---|
| `#DIV/0!` | divisione per zero (cella vuota al denominatore) |
| `#VALORE!` | stai facendo calcoli con del testo |
| `#NOME?` | nome di funzione scritto male |
| `#####` | la colonna è troppo stretta (non è un vero errore) |

👉 *Formule → Mostra formule* fa vedere le formule al posto dei risultati (scorciatoia **Ctrl+`** sulle tastiere inglesi).

---

## 🛠️ Pratica guidata (15 min)

Apri `03-prime-formule.xlsx`, foglio **Esercizio** (un preventivo).

1. In `D2` scrivi `=B2*C2` (Quantità × Prezzo) e premi Invio.
2. Fai **doppio clic** sul quadratino di riempimento di `D2`: la formula scende fino all'ultima riga.
3. In `E2` calcola l'IVA al 22%: `=D2*0,22`. Riempi verso il basso.
4. In `F2` calcola il totale con IVA: `=D2+E2`. Riempi.
5. Nella colonna H scrivi `Lun` in `H2` e trascina fino a `H8`: Excel completa la settimana.
6. Clicca *Formule → Mostra formule* per vedere le formule, poi di nuovo per tornare ai risultati.

---

## ✅ Verifica (5 min)

Mini-sfida: in colonna G calcola il **prezzo unitario con IVA** (Prezzo × 1,22) usando un'unica formula, e riempi.

<details><summary>Soluzione</summary>

`G2`: `=C2*1,22` (oppure `=F2/B2`), poi doppio clic sul quadratino.
</details>

**Hai imparato:** formule, operatori, riempimento automatico, serie, errori più comuni.
