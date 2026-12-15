# Lezione 14 — Progetto finale: una mini-dashboard
⏱️ 30 minuti · 📂 `esercizi/14-progetto-finale.xlsx`

**Obiettivo:** mettere insieme tutto quello che hai imparato in un unico foglio di riepilogo interattivo.

---

## 🎯 Il brief (5 min)

Sei il responsabile di un negozio online. Il foglio **Dati** contiene gli ordini dell'anno. Il tuo capo vuole un foglio **Dashboard** che risponda a colpo d'occhio a queste domande:

1. Quanto abbiamo fatturato in totale? Quanti ordini? Qual è lo scontrino medio?
2. Come va l'andamento mese per mese?
3. Quale categoria e quale regione rendono di più?
4. Posso filtrare tutto per regione con un clic?

---

## 🛠️ Costruzione (20 min)

**Passo 1 — Prepara i dati (3 min)** · *lezioni 06, 09*
- Trasforma i dati in Tabella (**Ctrl+T**) e chiamala `Ordini`.
- Aggiungi la colonna `Totale` = `[@Quantità]*[@Prezzo]`.
- Aggiungi la colonna `Mese` = `=TESTO([@Data];"mm-mmm")` (così i mesi si ordinano bene).

**Passo 2 — I numeri chiave (KPI) (5 min)** · *lezioni 04, 08*
Nel foglio **Dashboard**:
- `B4` Fatturato: `=SOMMA(Ordini[Totale])`
- `D4` N. ordini: `=CONTA.VALORI(Ordini[ID])`
- `F4` Scontrino medio: `=B4/D4`
- `H4` Fatturato categoria scelta: metti un **elenco a discesa** in `H3` (lezione 11) con le categorie, e in `H4` `=SOMMA.SE(Ordini[Categoria];H3;Ordini[Totale])`.

Formatta le celle KPI grandi (carattere 20, grassetto, formato €).

**Passo 3 — Pivot e grafici (8 min)** · *lezioni 12, 13*
- Pivot 1: Mese in Righe, Totale in Valori → **Grafico pivot a linee** "Andamento mensile".
- Pivot 2: Categoria in Righe, Totale in Valori, ordinata decrescente → **barre orizzontali**.
- Pivot 3: Regione in Righe, Totale in Valori → **colonne**.
- Sposta i grafici nel foglio Dashboard (clic destro sul grafico → *Sposta grafico*).

**Passo 4 — Interattività (4 min)**
- Seleziona una pivot → *Inserisci filtro dei dati → Regione*.
- Clic destro sul filtro → *Connessioni report* → spunta tutte e tre le pivot. Ora un clic filtra tutti i grafici insieme!

---

## ✅ Rifinitura e verifica (5 min)

- Nascondi la griglia: *Visualizza → togli la spunta a Griglia*.
- Allinea i grafici (tieni premuto **Alt** mentre li trascini: si agganciano alle celle).
- Togli i pulsanti dei campi dai grafici pivot (*Analizza grafico pivot → Pulsanti campo*).
- Cambia un dato nel foglio Dati → *Dati → Aggiorna tutto* → verifica che la dashboard si aggiorni.

<details><summary>Confronta</summary>

Il foglio **Soluzione** contiene i valori KPI attesi per controllare i tuoi risultati.
</details>

---

## 🎓 Complimenti!

Hai completato il corso. Per continuare:
- **Power Query** (*Dati → Recupera dati*): importare e pulire dati in modo automatico e ripetibile.
- **Funzioni dinamiche** (Excel 365): `FILTRO`, `ORDINA`, `UNICI`, `SEQUENZA`.
- **Scorciatoie da tastiera**: rileggi la [scheda riassuntiva](../scheda-riassuntiva.md) e prova a usare il mouse il meno possibile per una settimana.
