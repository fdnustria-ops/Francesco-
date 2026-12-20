# Scheda riassuntiva — Funzioni e scorciatoie

## Funzioni (italiano → inglese)

| Categoria | Italiano | Inglese | Esempio |
|---|---|---|---|
| Base | `SOMMA` | SUM | `=SOMMA(B2:B20)` |
| | `MEDIA` | AVERAGE | `=MEDIA(B2:B20)` |
| | `MIN` / `MAX` | MIN / MAX | `=MAX(B2:B20)` |
| | `CONTA.NUMERI` | COUNT | `=CONTA.NUMERI(B2:B20)` |
| | `CONTA.VALORI` | COUNTA | `=CONTA.VALORI(A2:A20)` |
| | `ARROTONDA` | ROUND | `=ARROTONDA(B2;2)` |
| Logica | `SE` | IF | `=SE(B2>10;"Sì";"No")` |
| | `E` / `O` | AND / OR | `=E(B2>10;C2="Nord")` |
| | `PIÙ.SE` | IFS | `=PIÙ.SE(B2>90;"A";B2>60;"B";VERO;"C")` |
| | `SE.ERRORE` | IFERROR | `=SE.ERRORE(A2/B2;0)` |
| Criteri | `CONTA.SE` | COUNTIF | `=CONTA.SE(C:C;"Nord")` |
| | `SOMMA.SE` | SUMIF | `=SOMMA.SE(C:C;"Nord";H:H)` |
| | `MEDIA.SE` | AVERAGEIF | `=MEDIA.SE(C:C;"Nord";H:H)` |
| | `SOMMA.PIÙ.SE` | SUMIFS | `=SOMMA.PIÙ.SE(H:H;C:C;"Nord";D:D;"Running")` |
| | `CONTA.PIÙ.SE` | COUNTIFS | `=CONTA.PIÙ.SE(C:C;"Nord";H:H;">500")` |
| Ricerca | `CERCA.VERT` | VLOOKUP | `=CERCA.VERT(A2;Listino!A:D;4;FALSO)` |
| | `CERCA.X` | XLOOKUP | `=CERCA.X(A2;Listino!A:A;Listino!D:D;"—")` |
| | `INDICE` + `CONFRONTA` | INDEX + MATCH | `=INDICE(D:D;CONFRONTA(A2;A:A;0))` |
| Testo | `&` / `CONCAT` | CONCAT | `=A2&" "&B2` |
| | `SINISTRA` / `DESTRA` | LEFT / RIGHT | `=SINISTRA(A2;3)` |
| | `STRINGA.ESTRAI` | MID | `=STRINGA.ESTRAI(A2;4;2)` |
| | `LUNGHEZZA` | LEN | `=LUNGHEZZA(A2)` |
| | `MAIUSC` / `MINUSC` / `MAIUSC.INIZ` | UPPER / LOWER / PROPER | `=MAIUSC.INIZ(A2)` |
| | `ANNULLA.SPAZI` | TRIM | `=ANNULLA.SPAZI(A2)` |
| | `TESTO` | TEXT | `=TESTO(A2;"gg/mm/aaaa")` |
| Date | `OGGI` / `ADESSO` | TODAY / NOW | `=OGGI()` |
| | `ANNO` / `MESE` / `GIORNO` | YEAR / MONTH / DAY | `=ANNO(A2)` |
| | `DATA` | DATE | `=DATA(2026;12;31)` |
| | `DATA.MESE` | EDATE | `=DATA.MESE(A2;12)` |
| | `FINE.MESE` | EOMONTH | `=FINE.MESE(A2;0)` |
| | `DATA.DIFF` | DATEDIF | `=DATA.DIFF(A2;OGGI();"Y")` |
| | `GIORNI.LAVORATIVI.TOT` | NETWORKDAYS | `=GIORNI.LAVORATIVI.TOT(A2;B2)` |

## Scorciatoie da tastiera (Windows · Excel italiano)

| Scorciatoia | Azione |
|---|---|
| **Ctrl+S** | Salva |
| **Ctrl+Z / Ctrl+Y** | Annulla / Ripeti |
| **Ctrl+C / Ctrl+X / Ctrl+V** | Copia / Taglia / Incolla |
| **Ctrl+Alt+V** | Incolla speciale (es. solo valori) |
| **F2** | Modifica cella |
| **F4** | Alterna `$` nei riferimenti (durante la modifica) / ripete l'ultima azione |
| **Ctrl+1** | Formato celle |
| **Ctrl+G / Ctrl+I** | Grassetto / Corsivo (in alcune versioni il grassetto è Ctrl+N) |
| **Ctrl+T** | Crea Tabella |
| **Ctrl+E** | Riempimento rapido |
| **Ctrl+;** | Data di oggi |
| **Ctrl+frecce** | Salta alla fine dei dati |
| **Ctrl+Maiusc+frecce** | Seleziona fino alla fine dei dati |
| **Ctrl+Home** | Vai in A1 |
| **Ctrl+Pag↑ / Pag↓** | Foglio precedente / successivo |
| **Ctrl+spazio / Maiusc+spazio** | Seleziona colonna / riga |
| **Ctrl++ / Ctrl+-** | Inserisci / elimina righe o colonne |
| **Ctrl+Maiusc+L** | Attiva/disattiva i filtri |
| **Alt+F1** | Grafico istantaneo |
| **Alt+Invio** | A capo dentro la cella |
| *Formule → Mostra formule* | Mostra le formule al posto dei risultati (scorciatoia Ctrl+\` su tastiera inglese) |

> Su Mac: usa **Cmd** al posto di **Ctrl** nella maggior parte dei casi; F4 diventa **Cmd+T**.
