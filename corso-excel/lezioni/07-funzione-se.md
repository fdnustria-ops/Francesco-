# Lezione 07 — Decidere con SE, E, O
⏱️ 30 minuti · 📂 `esercizi/07-funzione-se.xlsx`

**Obiettivo:** far "ragionare" Excel: mostrare un risultato diverso a seconda di una condizione.

---

## 🎯 Teoria essenziale (10 min)

### La funzione SE (IF)
```
=SE(condizione; valore_se_vero; valore_se_falso)
```
Esempio: `=SE(B2>=18;"Promosso";"Bocciato")`

Operatori di confronto: `=` `<>` (diverso) `>` `<` `>=` `<=`.
I testi vanno sempre tra **virgolette**: `"Sì"`. I numeri no.

### Più condizioni insieme
| Funzione | Vera quando… | Esempio |
|---|---|---|
| `E` (AND) | **tutte** le condizioni sono vere | `=E(B2>=18;C2="Sì")` |
| `O` (OR) | **almeno una** è vera | `=O(D2="Roma";D2="Milano")` |

Si combinano con SE: `=SE(E(B2>1000;C2="Nord");"Bonus";"")`

### Più di due esiti
**SE annidati:**
```
=SE(B2>=90;"A";SE(B2>=75;"B";SE(B2>=60;"C";"D")))
```
**PIÙ.SE (IFS)** — più leggibile (Excel 2019+):
```
=PIÙ.SE(B2>=90;"A";B2>=75;"B";B2>=60;"C";VERO;"D")
```
(L'ultimo `VERO` fa da "altrimenti".)

### Gestire gli errori: SE.ERRORE (IFERROR)
`=SE.ERRORE(B2/C2;0)` → se la divisione dà errore mostra 0.

---

## 🛠️ Pratica guidata (15 min)

Apri `07-funzione-se.xlsx`: elenco di dipendenti con vendite annuali, anni di anzianità e reparto.

1. **Obiettivo raggiunto?** In `F2`: `=SE(C2>=50000;"Sì";"No")`. Riempi.
2. **Bonus:** in `G2`, se l'obiettivo è raggiunto bonus del 5% delle vendite, altrimenti 0: `=SE(C2>=50000;C2*5%;0)`.
3. **Premio fedeltà:** in `H2`, "Premio" se vendite ≥ 40.000 **e** anzianità ≥ 5 anni: `=SE(E(C2>=40000;D2>=5);"Premio";"")`.
4. **Fascia:** in `I2` classifica le vendite: ≥ 70.000 "Top", ≥ 50.000 "Buono", ≥ 30.000 "Medio", altrimenti "Basso". Usa SE annidati o PIÙ.SE.
5. **Media mensile sicura:** in `J2`: `=SE.ERRORE(C2/E2;"n.d.")` (alcuni hanno 0 mesi lavorati).

---

## ✅ Verifica (5 min)

Mini-sfida: in `K2` scrivi "Trasferta" se il reparto (colonna B) è **Vendite** oppure **Assistenza**, altrimenti "Sede".

<details><summary>Soluzione</summary>

`=SE(O(B2="Vendite";B2="Assistenza");"Trasferta";"Sede")`
</details>

**Hai imparato:** SE, operatori di confronto, E, O, SE annidati, PIÙ.SE, SE.ERRORE.
