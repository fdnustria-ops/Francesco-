# Lezione 10 — Cercare dati: CERCA.VERT e CERCA.X
⏱️ 30 minuti · 📂 `esercizi/10-cerca.xlsx` · soluzione in `esercizi/10-cerca-SOLUZIONE.xlsx`

**Obiettivo:** recuperare automaticamente un'informazione da un'altra tabella (es. il prezzo partendo dal codice prodotto).

---

## 🎯 Teoria essenziale (10 min)

### CERCA.VERT (VLOOKUP) — il classico
```
=CERCA.VERT(valore_cercato; tabella; numero_colonna; FALSO)
```
- cerca il valore nella **prima colonna** della tabella
- restituisce il dato della colonna indicata (1 = prima, 2 = seconda…)
- `FALSO` = corrispondenza **esatta** (mettilo quasi sempre!)

Esempio: `=CERCA.VERT(A2;Listino!$A$2:$C$20;3;FALSO)` → cerca il codice di A2 nel listino e restituisce la 3ª colonna (il prezzo).

Limiti: il valore cercato deve stare nella **prima** colonna; se inserisci colonne nella tabella, il numero di colonna va aggiornato a mano.

### CERCA.X (XLOOKUP) — il moderno (Excel 365/2021)
```
=CERCA.X(valore_cercato; colonna_dove_cercare; colonna_da_restituire; [se_non_trovato])
```
Esempio: `=CERCA.X(A2;Listino!A:A;Listino!C:C;"Non trovato")`
- cerca in qualsiasi colonna e restituisce da qualsiasi colonna (anche a sinistra)
- corrispondenza esatta di default
- gestisce il "non trovato" senza SE.ERRORE

### Alternativa compatibile con tutte le versioni: INDICE + CONFRONTA
```
=INDICE(Listino!C:C; CONFRONTA(A2;Listino!A:A;0))
```

### Ricerca per fasce (approssimata)
Per scaglioni (sconti, voti, aliquote) con la prima colonna in ordine crescente:
`=CERCA.VERT(B2;Scaglioni!$A$2:$B$6;2;VERO)` → trova la fascia in cui cade il valore.

### Errore #N/D
Significa "non trovato". Cause tipiche: spazi in più, numeri salvati come testo, `VERO` invece di `FALSO`, intervallo senza `$` che "scivola" quando copi.

---

## 🛠️ Pratica guidata (15 min)

Apri `10-cerca.xlsx`: un foglio **Ordini** (codice prodotto, quantità) e un foglio **Listino** (codice, descrizione, categoria, prezzo).

1. In **Ordini**, `C2`: descrizione del prodotto con CERCA.VERT:
   `=CERCA.VERT(A2;Listino!$A$2:$D$16;2;FALSO)`. Riempi giù.
2. In `D2`: il prezzo (4ª colonna). Riempi.
3. In `E2`: totale riga `=B2*D2`.
4. Un ordine contiene un codice inesistente (`#N/D`). Rendilo leggibile: `=SE.ERRORE(CERCA.VERT(...);"Codice errato")`.
5. Se hai Excel 365: in `F2` ottieni la categoria con `=CERCA.X(A2;Listino!A:A;Listino!C:C;"—")`.
6. Foglio **Scaglioni**: in `Ordini!G2` trova lo sconto in base al totale riga con CERCA.VERT approssimato (`VERO`).

---

## ✅ Verifica (5 min)

Mini-sfida: nel foglio **Ricerca**, scrivi un codice in `B1` e fai comparire in `B2`, `B3`, `B4` descrizione, categoria e prezzo.

<details><summary>Soluzione</summary>

- `B2`: `=CERCA.VERT(B1;Listino!$A$2:$D$16;2;FALSO)`
- `B3`: stessa formula con colonna `3`
- `B4`: stessa formula con colonna `4`
</details>

**Hai imparato:** CERCA.VERT esatto e approssimato, CERCA.X, INDICE+CONFRONTA, gestione di #N/D.
