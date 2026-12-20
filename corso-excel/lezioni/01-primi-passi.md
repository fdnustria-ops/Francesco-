# Lezione 01 — Primi passi: interfaccia, celle e salvataggio
⏱️ 30 minuti · 📂 `esercizi/01-primi-passi.xlsx`

**Obiettivo:** muoverti con sicurezza dentro un foglio Excel, inserire e correggere dati, salvare il lavoro.

---

## 🎯 Teoria essenziale (10 min)

### Le parti della finestra
- **Barra multifunzione (Ribbon):** le schede in alto (*Home*, *Inserisci*, *Formule*, *Dati*…). Ognuna raggruppa comandi simili.
- **Casella Nome:** in alto a sinistra, mostra l'indirizzo della cella selezionata (es. `B3`).
- **Barra della formula:** mostra il *vero* contenuto della cella (la formula, non il risultato).
- **Griglia:** colonne con lettere (A, B, C…), righe con numeri (1, 2, 3…). L'incrocio è una **cella**: `C5` = colonna C, riga 5.
- **Fogli:** le linguette in basso. Un file (*cartella di lavoro*) può contenere molti fogli.

### Inserire e modificare
| Azione | Come |
|---|---|
| Scrivere in una cella | Selezionala e digita, poi **Invio** (va giù) o **Tab** (va a destra) |
| Modificare senza cancellare | **F2** oppure doppio clic |
| Annullare scrittura in corso | **Esc** |
| Cancellare il contenuto | **Canc** |
| Annullare / ripetere | **Ctrl+Z** / **Ctrl+Y** |

### Tre tipi di dati
1. **Numeri** → si allineano a **destra**
2. **Testo** → si allinea a **sinistra**
3. **Date** → sono numeri travestiti (a destra). Scrivile come `15/12/2026`.

> 💡 Se un numero finisce a sinistra, Excel lo sta trattando come testo e non potrai farci calcoli.

### Muoversi velocemente
- **Ctrl + frecce:** salta alla fine del blocco di dati
- **Ctrl + Home:** torna in `A1`
- **Ctrl + Maiusc + frecce:** seleziona fino alla fine dei dati
- **Ctrl + Pag↓ / Pag↑:** passa al foglio successivo/precedente

### Salvare
- **Ctrl+S** salva. Il formato standard è `.xlsx`.
- Con OneDrive attivo, il *salvataggio automatico* (in alto a sinistra) salva a ogni modifica.

---

## 🛠️ Pratica guidata (15 min)

Apri `01-primi-passi.xlsx`, foglio **Esercizio**.

1. Clicca su `A1` e guarda la Casella Nome. Poi premi **Ctrl + ↓**: dove arrivi? (all'ultima riga della lista)
2. Nella riga vuota sotto la lista aggiungi una nuova spesa: `Cinema` · `Svago` · `15/12/2026` · `18`. Usa **Tab** per spostarti tra le celle e **Invio** alla fine.
3. Correggi la cella con "Supermercto" (errore di battitura): selezionala, premi **F2**, sistemala, **Invio**.
4. Allarga la colonna A: fai **doppio clic** sul bordo tra le intestazioni **A** e **B** (si adatta al contenuto).
5. Rinomina il foglio: doppio clic sulla linguetta → scrivi `Spese dicembre`.
6. Aggiungi un nuovo foglio con il **+** in basso e chiamalo `Note`.
7. Salva con **Ctrl+S**.

---

## ✅ Verifica (5 min)

Mini-sfida: nella colonna D della lista c'è un importo allineato a **sinistra**. Trovalo e capisci perché (suggerimento: guarda nella barra della formula). Correggilo.

<details><summary>Soluzione</summary>

Il valore `'45` contiene un apostrofo iniziale (o uno spazio), quindi è testo. Riscrivilo come `45` e tornerà a destra.
</details>

**Hai imparato:** struttura della finestra, celle, tipi di dati, scorciatoie di movimento, salvataggio.
