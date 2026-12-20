# Lezione 02 — Formattare i dati: numeri, valute, date
⏱️ 30 minuti · 📂 `esercizi/02-formattazione.xlsx`

**Obiettivo:** rendere un foglio leggibile e professionale senza cambiare i valori.

---

## 🎯 Teoria essenziale (10 min)

### Formato ≠ valore
Il **formato** cambia solo *come vedi* il numero, non il numero stesso. Se in una cella c'è `0,2` e la formatti come percentuale vedrai `20%`, ma il valore resta `0,2`.

### I formati più utili (scheda *Home → Numeri*)
| Formato | Esempio | Quando usarlo |
|---|---|---|
| Numero (2 decimali, separatore migliaia) | `1.250,00` | Quantità, misure |
| Valuta / Contabilità | `€ 1.250,00` | Importi |
| Percentuale | `25%` | Rapporti, sconti |
| Data breve / estesa | `15/12/2026` · `martedì 15 dicembre 2026` | Date |

👉 Scorciatoia universale: **Ctrl+1** apre *Formato celle* con tutte le opzioni.

### Aspetto
- **Grassetto / corsivo:** Ctrl+G / Ctrl+I (in alcune versioni italiane il grassetto è Ctrl+N), oppure i pulsanti **G** e *C* della scheda Home
- **Bordi, riempimento, colore carattere:** gruppo *Carattere*
- **Allineamento e "Testo a capo":** gruppo *Allineamento*
- **Unisci e allinea al centro:** comodo per i titoli, ma evitalo dentro le tabelle di dati (crea problemi a ordinamento e filtri). Alternativa migliore: *Ctrl+1 → Allineamento → Orizzontale: Centra nelle colonne*.
- **Copia formato (pennello 🖌️):** copia l'aspetto di una cella su altre. Doppio clic sul pennello per applicarlo più volte.

### Bloccare i riquadri
*Visualizza → Blocca riquadri → Blocca riga superiore*: l'intestazione resta visibile mentre scorri.

---

## 🛠️ Pratica guidata (15 min)

Apri `02-formattazione.xlsx`, foglio **Esercizio** (un elenco ordini "grezzo").

1. Seleziona la riga di intestazione → **grassetto**, riempimento blu scuro, testo bianco.
2. Colonna **Data** → formato *Data breve*.
3. Colonne **Prezzo** e **Totale** → formato *Valuta (€)*.
4. Colonna **Sconto** → *Percentuale* senza decimali. Nota: `0,1` diventa `10%`.
5. Colonna **Quantità** → *Numero* con 0 decimali e separatore delle migliaia.
6. Seleziona tutta la tabella → *Bordi → Tutti i bordi*.
7. Adatta tutte le colonne: seleziona le colonne A:G e fai doppio clic su un bordo tra due intestazioni.
8. Blocca la riga superiore e scorri giù per verificare.

---

## ✅ Verifica (5 min)

Mini-sfida: fai in modo che la colonna Data mostri il **giorno della settimana per esteso** (es. `lunedì 07/12/2026`).

<details><summary>Soluzione</summary>

**Ctrl+1 → Numero → Personalizzato** e scrivi il codice `gggg gg/mm/aaaa`. (In Excel inglese sarebbe `dddd dd/mm/yyyy`.)
</details>

**Hai imparato:** differenza formato/valore, formati numerici, Ctrl+1, bordi, pennello, blocca riquadri.
