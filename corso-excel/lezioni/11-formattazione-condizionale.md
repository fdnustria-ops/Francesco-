# Lezione 11 — Formattazione condizionale e convalida dati
⏱️ 30 minuti · 📂 `esercizi/11-condizionale.xlsx`

**Obiettivo:** far emergere a colpo d'occhio i dati importanti e impedire errori di inserimento.

---

## 🎯 Teoria essenziale (10 min)

### Formattazione condizionale (*Home → Formattazione condizionale*)
Colora le celle **in base al loro valore**, e si aggiorna da sola.

| Tipo | Esempio d'uso |
|---|---|
| Regole evidenziazione celle | maggiore di, minore di, testo che contiene, **valori duplicati**, date (ieri, settimana scorsa…) |
| Regole primi/ultimi | primi 10, sopra la media |
| **Barre dei dati** | mini-grafico a barre dentro la cella |
| **Scale di colori** | verde→rosso, mappe di calore |
| Set di icone | frecce ↑↗→, semafori |
| **Usa una formula** | colorare **l'intera riga**, es. `=$F2="Scaduto"` |

Per gestire/eliminare le regole: *Formattazione condizionale → Gestisci regole*.

💡 Regola con formula per l'intera riga: seleziona tutta la tabella (da riga 2), crea la regola con riferimento **misto** `$F2` (colonna bloccata, riga libera).

### Convalida dati (*Dati → Convalida dati*)
Decide **cosa si può scrivere** in una cella.
- **Elenco a discesa:** *Consenti: Elenco* → *Origine:* `Nord;Sud;Centro` oppure un intervallo `=$M$2:$M$5`.
- **Numeri interi / decimali** tra un minimo e un massimo.
- **Date** in un intervallo.
- Scheda *Messaggio di input* (suggerimento) e *Messaggio di errore* (blocco o avviso).

---

## 🛠️ Pratica guidata (15 min)

Apri `11-condizionale.xlsx`: elenco di fatture da incassare.

1. Colonna **Importo** → *Barre dei dati* blu.
2. Colonna **Giorni ritardo** → *Scale di colori* verde-giallo-rosso.
3. Colonna **Cliente** → *Regole evidenziazione → Valori duplicati*: chi compare più volte?
4. Colora di rosso chiaro **l'intera riga** delle fatture con stato "Scaduto": seleziona `A2:G41` → *Nuova regola → Utilizza una formula* → `=$G2="Scaduto"` → Formato → Riempimento rosso chiaro.
5. Colonna **Stato**: aggiungi la convalida con elenco a discesa `Pagato;Da pagare;Scaduto`. Prova a scrivere "boh": Excel lo rifiuta.
6. Colonna **Importo**: consenti solo decimali tra 0 e 100.000, con un messaggio di errore personalizzato.

---

## ✅ Verifica (5 min)

Mini-sfida: aggiungi alla colonna **Giorni ritardo** un set di icone "semaforo" e metti in **grassetto** le fatture con importo sopra la media.

<details><summary>Soluzione</summary>

- Seleziona la colonna → *Set di icone → Forme → 3 semafori*.
- Seleziona la colonna Importo → *Regole primi/ultimi → Sopra la media* → *Formato personalizzato → Grassetto*.
</details>

**Hai imparato:** evidenziazioni, barre, scale di colori, icone, regole con formula, elenchi a discesa e convalida.
