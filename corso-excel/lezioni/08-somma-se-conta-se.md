# Lezione 08 — Contare e sommare con criteri: CONTA.SE, SOMMA.SE
⏱️ 30 minuti · 📂 `esercizi/08-somma-se.xlsx`

**Obiettivo:** rispondere a domande come *"Quanto ha venduto il Nord?"* o *"Quanti ordini sopra 500 €?"* con una formula.

---

## 🎯 Teoria essenziale (10 min)

### Un criterio
| Funzione | Sintassi |
|---|---|
| `CONTA.SE` (COUNTIF) | `=CONTA.SE(dove_cercare; criterio)` |
| `SOMMA.SE` (SUMIF) | `=SOMMA.SE(dove_cercare; criterio; cosa_sommare)` |
| `MEDIA.SE` (AVERAGEIF) | `=MEDIA.SE(dove_cercare; criterio; di_cosa_fare_la_media)` |

Esempi:
```
=CONTA.SE(C2:C121;"Nord")                 → quante vendite al Nord
=SOMMA.SE(C2:C121;"Nord";H2:H121)         → totale venduto al Nord
=CONTA.SE(H2:H121;">500")                 → quante vendite sopra 500
```

### Più criteri: le versioni .PIÙ.SE
⚠️ Attenzione: qui **l'intervallo da sommare va per primo**.
```
=SOMMA.PIÙ.SE(cosa_sommare; intervallo1; criterio1; intervallo2; criterio2; ...)
=CONTA.PIÙ.SE(intervallo1; criterio1; intervallo2; criterio2; ...)
```
Esempio: `=SOMMA.PIÙ.SE(H:H;C:C;"Nord";D:D;"Running")`

### Criteri furbi
| Criterio | Significato |
|---|---|
| `"Nord"` | uguale a Nord (maiuscole/minuscole indifferenti) |
| `">500"` | maggiore di 500 |
| `"<>Nord"` | diverso da Nord |
| `"*bici*"` | contiene "bici" (`*` = qualsiasi testo) |
| `">"&K1` | maggiore del valore scritto in K1 |
| `K2` | uguale al contenuto di K2 (il trucco per i riepiloghi!) |

---

## 🛠️ Pratica guidata (15 min)

Apri `08-somma-se.xlsx`. Foglio **Esercizio**: tabella vendite a sinistra, riepilogo da compilare a destra.

1. In `L2` (accanto a "Nord" in K2): `=CONTA.SE($C$2:$C$121;K2)`. Copia giù per le altre regioni. Nota i `$`!
2. In `M2`: `=SOMMA.SE($C$2:$C$121;K2;$H$2:$H$121)`. Copia giù.
3. In `N2`: la media per regione con `MEDIA.SE`.
4. Sotto, in `L9`: quante vendite superano i 500 €? `=CONTA.SE(H2:H121;">500")`.
5. In `L10`: totale della categoria **Running** nella regione **Sud**, con `SOMMA.PIÙ.SE`.

---

## ✅ Verifica (5 min)

Mini-sfida: in `L11` calcola quante vendite ha fatto **Marco** con quantità **maggiore o uguale a 3**.

<details><summary>Soluzione</summary>

`=CONTA.PIÙ.SE(B2:B121;"Marco";E2:E121;">=3")`
</details>

**Hai imparato:** CONTA.SE, SOMMA.SE, MEDIA.SE, versioni con più criteri, caratteri jolly e criteri dinamici.
