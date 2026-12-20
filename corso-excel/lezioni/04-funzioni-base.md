# Lezione 04 — Funzioni base: SOMMA, MEDIA, MIN, MAX, CONTA
⏱️ 30 minuti · 📂 `esercizi/04-funzioni-base.xlsx`

**Obiettivo:** usare le funzioni per calcolare totali e statistiche su interi intervalli.

---

## 🎯 Teoria essenziale (10 min)

### Cos'è una funzione
Una formula "pronta" con un nome: `=NOME(argomenti)`. Gli argomenti si separano con `;`.
Un **intervallo** si scrive con i due punti: `B2:B20` = tutte le celle da B2 a B20.

### Le sei funzioni che userai ogni giorno
| Italiano | Inglese | Cosa fa | Esempio |
|---|---|---|---|
| `SOMMA` | SUM | somma | `=SOMMA(B2:B20)` |
| `MEDIA` | AVERAGE | media aritmetica | `=MEDIA(B2:B20)` |
| `MIN` / `MAX` | MIN / MAX | valore minimo / massimo | `=MAX(B2:B20)` |
| `CONTA.NUMERI` | COUNT | conta le celle con numeri | `=CONTA.NUMERI(B2:B20)` |
| `CONTA.VALORI` | COUNTA | conta le celle non vuote | `=CONTA.VALORI(A2:A20)` |
| `ARROTONDA` | ROUND | arrotonda a n decimali | `=ARROTONDA(B2;2)` |

### Tre modi per inserire una funzione
1. **Somma automatica Σ** (scheda *Home*, a destra): seleziona la cella sotto una colonna di numeri e cliccala. Il menu a tendina accanto offre anche Media, Max, Min, Conteggio.
2. **Digitarla:** scrivi `=SOM` e Excel suggerisce; premi **Tab** per accettare.
3. **Inserisci funzione (fx)** accanto alla barra della formula: una procedura guidata.

### La barra di stato
Seleziona alcune celle numeriche e guarda **in basso a destra**: Excel mostra già Media, Conteggio e Somma, senza scrivere formule. Clic destro sulla barra per aggiungere Min e Max.

---

## 🛠️ Pratica guidata (15 min)

Apri `04-funzioni-base.xlsx`: sono i voti/punteggi mensili di un gruppo di venditori.

1. Seleziona `B2:B13` e leggi la somma nella barra di stato.
2. In `B15` (riga *Totale*) usa la **Somma automatica Σ**. Copia la formula a destra fino a `E15`.
3. In `B16` scrivi `=MEDIA(B2:B13)`, in `B17` `=MAX(B2:B13)`, in `B18` `=MIN(B2:B13)`. Copia a destra.
4. In `B19` conta quanti mesi hanno un dato: `=CONTA.NUMERI(B2:B13)` (nota: un mese è vuoto!).
5. Arrotonda la media: modifica `B16` in `=ARROTONDA(MEDIA(B2:B13);0)`. È la tua prima **funzione annidata**.

---

## ✅ Verifica (5 min)

Mini-sfida: in `G2` calcola il **totale annuo di tutti i venditori insieme** con una sola formula. In `G3` calcola la differenza tra il mese migliore e il peggiore di Anna (colonna B).

<details><summary>Soluzione</summary>

- `G2`: `=SOMMA(B2:E13)`
- `G3`: `=MAX(B2:B13)-MIN(B2:B13)`
</details>

**Hai imparato:** sintassi delle funzioni, intervalli, Somma automatica, barra di stato, funzioni annidate.
