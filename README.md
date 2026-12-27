# GeHop – temi della Sfida del giorno

Ogni mattina un'attività programmata di Claude legge le notizie e salva qui il tema della sfida del giorno dopo, in `temi/AAAA-MM-GG.json`.
Il sito https://engeoy.netlify.app lo legge da qui. Un tema scelto a mano dalla Redazione del gioco ha sempre la precedenza.

## Campi comuni

- `g`: gioco classico (2 nominare, 3 riconoscere le bandiere, 4 mettere le bandiere sulla mappa). Con `fmt`: 3 per `sagoma`, 2 per gli altri formati.
- `fmt`: formato nuovo (vedi sotto). Nei temi classici non c'è.
- `ids`: elenco dei paesi (codici ISO a tre lettere), oppure `k` (criterio) con `b` (paese di riferimento) quando serve.
- `t`: titolo (max 60 caratteri).
- `d`: cosa trovare o fare (max 110 caratteri).
- `fonte`: riga sulla notizia, solo se il tema è legato a una notizia.
- `info`: spiegazione che si legge prima di giocare (max 450 caratteri), senza svelare le risposte.
- `chicche`: 3 o 4 curiosità che si leggono dopo la partita (max 220 caratteri ciascuna).
- `quien`: chi ha scelto il tema (`claude`).
- `hecho`: momento della creazione, in millisecondi.
- `motivo`: nota per la redazione, con le fonti.

`t`, `d`, `fonte`, `info` e `chicche` sono in sei lingue: `es`, `it`, `en`, `fr`, `pt`, `de`.

## Formati nuovi (`fmt`)

| `fmt` | Gioco | Campi |
|---|---|---|
| `sagoma` | riconoscere i paesi dalla sagoma | `ids` oppure `k`+`b` |
| `piumeno` | Più o meno: catena di paesi | `m`, `ids` (4-12, nell'ordine della catena) |
| `daab` | Da A a B passando per i confini | `a`, `b`, `ids` (un percorso più breve, di riserva) |
| `indizi` | 5 indizi per ogni paese | `ids` (3-5) |
| `ordina` | mettere in ordine dal valore più alto al più basso | `m`, `ids` (4-8) |
| `intruso` | trovare l'intruso | `ids` (6-150) oppure `k`+`b` |
| `pezzi` | bandiera a pezzi | `ids` (3-10) |

Valori di `m`: `pob` popolazione, `sup` superficie, `dens` densità, `conf` paesi confinanti, `pil` PIL pro capite, `vita` aspettativa di vita, `eta` età media, `alto` punto più alto, `costa` km di costa, `med` medaglie olimpiche.
