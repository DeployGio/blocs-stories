# Regole del canale Story blox (Gio, 21-22/12/2026)

Cosa fa il canale: racconta in ~40 s la storia di UN personaggio "figo" di film, Marvel o anime, nel suo mondo.
Stile copiato dai video di riferimento di Gio (TikTok OraSentiQua, "Perché è orribile essere ..."): grafica, transizioni,
movimenti di camera, luci, tono drammatico e ritmo. I personaggi e i luoghi sono fatti da noi.
Come si fa (attrezzi, codice, procedura): skill `personaggi-toon` del motore 3D (`DeployGio/Motore-3D`), esempio Itachi01.

## Qualità minima
- Il livello minimo è Venom v4 (pubblicato 22/12). Ogni video nuovo deve essere almeno così e migliorare qualcosa.

## Racconto
- Frase d'apertura SEMPRE DIVERSA: non ripetere "Perché è orribile essere X"; sinonimi o frasi nuove (vedi `registro.md`).
- Apertura d'azione: il primo stacco anticipa la scena più forte (al ralenti), o ripete una scena, o un flashback.
- Ogni frase si VEDE con un'azione (pose, oggetti, scritte, inserti). Chiusura: "Che personaggio vuoi dopo? Scrivilo nei commenti."
- Un solo mondo per video, quello del personaggio. Niente personaggi o oggetti di altri mondi.

## Grafica
- Personaggi 2D disegnati dentro un mondo 3D: slanciati, senza collo, dettagliati, riconoscibili. Colori e ombre dalle luci della scena.
- Grafica "lucida": colori vivi, bagliori morbidi, riflesso e bordo di luce sui personaggi.
- Ambientazioni DETTAGLIATE e fatte con calma: il luogo deve sembrare il mondo del personaggio, con le cose tipiche
  che si riconoscono subito (mai lampioni o strisce pedonali in un mondo che non li ha). Mai sfondi neri vuoti.
- Luce da cinema adatta alla scena (raggi, bagliori, braci, lampi, grana, seppia per i ricordi). Flash mai accecanti.

## Regia (skill `regia-video`)
- Stacco ogni ~1,2 s sulle parole. Ogni stacco parte più largo o più stretto e scivola al piano finale.
- A ogni stacco i personaggi entrano in diagonale con un piccolo colpo elastico: LEGGERO, mai esagerato.
- In alcune scene (circa 4 su 10, a caso) la camera gira piano attorno ai personaggi, che restano rivolti alla camera.
- Ralenti nei momenti forti, prospettive (effetto vertigine, grandangolo dal basso, grandangolo vicino per i poteri).

## Audio
- Voce narrante con pronuncia chiara (nomi stranieri accentati giusti), tono un filo preoccupato ma non esagerato.
- Musica di sottofondo ORIGINALE nello stile del mondo del personaggio (Naruto = strumenti giapponesi). Niente brani con copyright.
  Eccezione decisa da Gio: Venom con "In this town".
- Effetti sonori adatti e messi bene (libreria `suoni/` del motore + suoni a tema), suspense con silenzi prima dei colpi forti.
- Voce sempre sopra musica ed effetti; mix a -14 LUFS.

## Pubblicazione
- Niente automatico: si fa un video solo quando Gio lo chiede, prima come PROVA, e si pubblica solo col suo sì.
- Copertina: la manda Gio. YouTube + TikTok via `da-caricare/carica.json` (solo TikTok: `da-caricare/tiktok.json`).

- **Copertina SEMPRE** (Gio 22/12): ogni video pubblicato, su YouTube e su TikTok, esce con la sua copertina (fotogramma forte + titolo). In carica.json/tiktok.json il campo "copertina" è obbligatorio.
- **TikTok: massimo 5 hashtag** (Gio 23/12): contando anche quelli nel titolo. `clipping/tiktok.py` toglie #shorts (serve solo a YouTube) e taglia da solo a 5.
- **Scena del nome del protagonista** (Gio 23/12): grafica iconica del suo anime (One Piece = manifesto WANTED, Jujutsu = talismani), con ombre attorno e nome curato. Catalogo nel motore: `src/personaggi/presenta.tsx`.
- **Animali veri** (Gio 23/12): un personaggio animale deve sembrare l'animale (muso, zoccoli, pelo, quattro zampe quando serve), non una persona travestita. Libreria `src/personaggi/animali.ts` + `animale` in carta.ts; i personaggi si riusano e quelli che mancano si creano.
