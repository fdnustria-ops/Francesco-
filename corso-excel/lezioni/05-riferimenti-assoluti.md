# Lezione 05 — Riferimenti relativi e assoluti (il simbolo $)
⏱️ 30 minuti · 📂 `esercizi/05-riferimenti.xlsx`

**Obiettivo:** capire perché a volte una formula copiata "si rompe" e come bloccare una cella con `$`.

---

## 🎯 Teoria essenziale (10 min)

### Relativo (default)
`=B2*C2` copiata una riga sotto diventa `=B3*C3`. È quello che vogliamo quasi sempre.

### Il problema
Hai un tasso di cambio in `F1` e vuoi convertire la colonna B: in `C2` scrivi `=B2*F1`. Copiando giù diventa `=B3*F2`, `=B4*F3`… ma F2 e F3 sono vuote → risultati a zero. ❌

### La soluzione: riferimento assoluto
`=B2*$F$1` → il `$` "blocca" colonna e riga. Copiando, `$F$1` resta sempre `$F$1`. ✅

### Il tasto magico: F4
Mentre scrivi o modifichi la formula, metti il cursore su `F1` e premi **F4** più volte:

| Pressione | Riferimento | Cosa è bloccato |
|---|---|---|
| 1ª | `$F$1` | colonna e riga |
| 2ª | `F$1` | solo la riga |
| 3ª | `$F1` | solo la colonna |
| 4ª | `F1` | niente (relativo) |

I riferimenti **misti** (`F$1`, `$F1`) servono quando copi una formula sia in orizzontale sia in verticale, come in una tavola pitagorica.

### Alternativa elegante: i nomi
Seleziona `F1`, scrivi `Cambio` nella **Casella Nome** e premi Invio. Ora puoi scrivere `=B2*Cambio`: è assoluto per natura e più leggibile.

---

## 🛠️ Pratica guidata (15 min)

Apri `05-riferimenti.xlsx`.

**Parte A — Conversione valuta**
1. In `C2` scrivi `=B2*F1` e copia giù: osserva gli zeri.
2. Correggi `C2` in `=B2*$F$1` (usa F4) e ricopia giù. Ora funziona.
3. Cambia il tasso in `F1`: tutta la colonna si aggiorna.

**Parte B — Percentuale sul totale**
4. In `B10` c'è il totale. In `D2` calcola la quota della prima riga sul totale: `=B2/$B$10`. Formatta come percentuale e copia giù.

**Parte C — Tavola pitagorica** (area `H2:Q11`)
5. In `I3` scrivi `=$H3*I$2` e copia su tutto il quadrato. Ogni cella moltiplica il numero della sua riga per quello della sua colonna.

---

## ✅ Verifica (5 min)

Mini-sfida: assegna il nome `IVA` alla cella con il 22% e, nella colonna E, calcola l'IVA degli importi in euro con `=C2*IVA`.

<details><summary>Soluzione</summary>

Seleziona la cella dell'aliquota → Casella Nome → `IVA` → Invio. In `E2`: `=C2*IVA`, poi riempi giù.
</details>

**Hai imparato:** riferimenti relativi, assoluti e misti, tasto F4, nomi di cella.
