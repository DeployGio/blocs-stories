# Prompt: come si fa un video Story Channel (ex Story blox, qualità minima)

Gio 24/12/2026. Il canale ora si chiama "Story Channel" (Gio 24/12 17:31). Questo testo si legge PRIMA di ogni video. Riunisce tutte le regole scelte con Gio dal 21/12 in poi.
Il livello minimo è: Gojo prova 4, Chopper prova 4 con la voce nuova, Naruto prova 2, Robin prova 2 e Kurapika prova 2.
**REGOLA Gio 24/12 17:29: ogni volta che un video migliora, questo prompt si AGGIORNA subito (la base + le cose nuove), così il video dopo parte da lì.**
Ogni video nuovo deve essere almeno così, con ZERO errori, e aggiungere qualcosa di nuovo.

---

## 0. Il compito, detto come un prompt

> Fai un video verticale 9:16 di 1:00-1:10 che racconta la storia di UN personaggio (anime, film o Marvel) nel SUO mondo.
> Personaggi 2D disegnati a pezzi dentro un mondo 3D dettagliato, stile "sembra 2D ma è 3D", lucido e colorato.
> Ogni frase della voce si VEDE: il personaggio fa l'azione che la voce dice.
> Si apre con la sua MOSSA SPECIALE fatta al massimo, si chiude con "Che personaggio vuoi dopo? Scrivilo nei commenti."
> Si controlla ogni scena in foto prima del render e si manda a Gio come PROVA. Si pubblica solo col suo sì.

---

## 1. Prima di iniziare
1. Leggere: questo file, `regole/story-blox.md`, `regole/registro.md` (frasi d'apertura e personaggi già usati), la memoria del progetto.
2. Codice nel motore 3D (`DeployGio/Motore-3D`, ramo della PR 5): partire dal video migliore più vicino (One Piece = Robin01, Naruto = Naruto02, poteri = Gojo01).
3. Ogni video ha la sua cartella `src/personaggi/<nome>/` con `cast.ts` (personaggi), `luoghi.ts` (mondo), `<Nome>01.tsx` (scene) e `scripts/sfx_<nome>01.py` (effetti e mix).

## 2. Copione (60-70 s di voce)
- **Frase d'apertura diversa ogni volta**: mai "Perché è orribile essere X" ripetuta. Controllare `registro.md`.
- La storia vera del personaggio, in ordine, con i momenti famosi che i fan riconoscono (la frase tipica, la mossa, il trauma, l'amico, la vittoria).
- Frasi corte e chiare, una cosa per frase: così ogni frase diventa una scena.
- Ultima frase di solito: "Che personaggio vuoi dopo? Scrivilo nei commenti." Eccezione SOLO per il video di Eren (Gio 24/12: "solo per questo video"), da NON ripetere nei prossimi salvo che Gio lo richieda: il finale speciale "Se ti piacciono queste storie, iscriviti per non perderti le prossime, metti un like, e scrivi nei commenti il tuo personaggio preferito!" con il tasto ISCRIVITI, il like e la casella dei commenti animati a schermo.
- Se il personaggio ha una frase famosa, va detta e scritta grande a schermo (es. Asta "la mia magia è non arrendermi mai!").

- **Le parti più importanti della storia** (REGOLA Gio 24/12 21:07, per tutti i video): nel copione ci vanno SEMPRE i momenti chiave e i colpi di scena veri del personaggio, nessuno saltato. Il finale lungo e dettagliato col plot twist vale invece solo per Eren.

## 3. Voce
- Narratore R (Diego) con vibrato leggero e tono un po' preoccupato. Voce più lenta (RL) quando Gio la chiede.
- **Pronuncia**: ogni nome straniero e ogni parola sdrucciola va in `scripts/pronuncia.json` (spàrano, crédono, chiamàvano, Ucìha...). edge-tts sbaglia gli accenti delle sdrucciole: controllarle SEMPRE.
- Sottotitoli: una parola alla volta, scritti giusti (maiuscole dopo il punto, ! e ? tenuti).

## 4. Personaggi (fatti APPOSTA)
- Ogni personaggio fatto apposta per il video, con le SUE caratteristiche: capelli, colori, vestiti, oggetti, segni sul viso. Niente capelli o pezzi riusati da altri personaggi.
- Slanciati, senza collo, facce disegnate espressive, contorno nero, ombre a due toni (cel) e bordo di luce.
- Colori GIUSTI come nell'anime (Saul ha barba e capelli ARANCIONI). Se Gio manda una foto, si copiano i dettagli.
- Animali che sembrano animali (muso, zampe, pelo), mai persone travestite.
- Movimenti propri per ognuno (Robin incrocia le braccia, Saul ride sobbalzando, Aokiji mani in tasca).
- Vesti lunghe sempre con le scarpe che si vedono.

## 5. Mondo (dettagliato)
- Il luogo deve SEMBRARE il mondo del personaggio, con le cose tipiche che si riconoscono subito. Mai lampioni o strade di un altro mondo.
- Cielo, montagne lontane, file di case, alberi, pavimenti con texture, oggetti tipici, luci. Mai sfondi vuoti.
- Navi e edifici famosi fatti BENE e dettagliati, che sembrino 3D (es. la Going Merry nuova: parapetto a colonnine, sartie, vela gonfia col Jolly Roger, cannoni, botti, corde).
- Un colore per scena (tono), luce da cinema adatta: raggi, braci, lampi, seppia per i ricordi.

## 6. Scene e regia
- **Apertura d'azione** = la MOSSA SPECIALE del protagonista fatta il meglio possibile (regola Gio 24/12): tanti dettagli, ralenti, impatto, scritta col nome della mossa (es. Robin: braccia che spuntano dai corpi e dal pavimento, poi "CLUTCH!").
- **Ogni frase si vede**: quando la voce dice cosa fa un personaggio, si vede IL PERSONAGGIO che lo fa (non un oggetto simbolico).
- **Poteri disegnati bene**: se un potere fa spuntare qualcosa, si vede da dove spunta (mani di Robin = anche le braccia che escono dalla superficie).
- Stacco ogni 1,2-1,5 s sulle parole; ogni stacco parte più largo o più stretto e scivola al piano finale.
- Entrata in diagonale LEGGERA a ogni stacco. Camera che gira attorno in circa 4 scene su 10. Ralenti e vertigo nei momenti forti.
- **Presentazioni** (REGOLA Gio 24/12 18:52): NON per forza un riquadro/tessera. La presentazione del protagonista deve richiamare il SUO anime nel modo che gli sta meglio (un oggetto, un effetto, una scena tipica, un simbolo che si forma...); dopo WANTED, licenza e fascicolo basta riquadri uguali. Prima regola storica: il protagonista con la grafica del suo anime (One Piece = WANTED, Jujutsu = talismani, Naruto = coprifronte, Hunter x Hunter = licenza, Attack on Titan = fascicolo del Corpo di Ricerca con le Ali della Libertà e il sigillo di ceralacca, stile "ali"). La grafica è RICCA come un oggetto vero (Gio 24/12 sulla licenza di Kurapika): disegni sottili d'oro tipo banconota, doppia cornice con angoli decorati, foto incorniciata, riflesso che passa, scintille quando si ferma, scritte e numeri ben leggibili. La foto dentro NON troppo zoomata: mezzo busto con un po' di sfondo dietro, mai solo la faccia tagliata. I personaggi secondari NON si presentano più (REGOLA Gio 25/12 17:44, supera "generico" e "lieve"): si presenta SOLO il protagonista.
- Effetti 2D anime dove servono (aure dietro il personaggio, sfere, colpo da anime in bianco e nero, petali, scintille).
- **Giganti e cose enormi** (Eren 24/12): si scalano a metri veri con gig() di Eren01 (fuori da interi() e dal controllo "sotto terra"), camera bassa e LONTANA; in verticale il campo è stretto, quindi i giganti vanno vicini tra loro (x ±7 a 50 m). Chi sta dietro un muro alto si vede solo con la camera lontana (sennò il muro copre la testa). Vapore = vapore(), fulmine della trasformazione = fulmine() (Eren01.tsx); volo coi cavi = Cavo + sbuffi di gas.
- **Presentazione "senza riquadro" fatta bene** (Rufy 25/12): un oggetto del personaggio che entra in scena e lo presenta (il cappello di paglia che cade e si posa in testa), la bandiera della ciurma che si apre dietro, il nome con le lettere che si muovono come il suo potere (RUFY di gomma che rimbalza) e la taglia che sale fino alla cifra vera. Ogni protagonista nuovo ha la sua idea così, mai copiata da un altro video.
- **Trasformazioni a tappe** (Rufy 25/12): se il personaggio ha forme diverse (Gear 2, Gear 5...) ognuna con il suo modello (colore pelle, capelli, vestiti, occhi), il suo effetto (vapore rosa, nuvole bianche attorno alle spalle, MAI davanti alla faccia) e il suo suono.
- **Camera e cose lontane**: il punto guardato dalla camera va vicino ai personaggi (non sul palazzo in fondo), sennò quando la camera si allarga per farli stare interi scappa lontanissimo e metà schermo diventa pavimento vuoto.
- Aure LEGGERE (forza ~0,2) + luce colorata: un'aura forte su un personaggio in piedi sembra un mantello o una gonna. Luce rossa sugli occhi debole (sennò brucia tutta la faccia).

## 7. Inquadrature (zero errori)
- Personaggi SEMPRE interi dalla testa ai piedi. Primi piani solo VOLUTI (faccia, occhi, oggetto importante).
- Piedi mai dentro il pavimento (personaggi alzati di 0,06; i giganti un po' di più).
- Nessuno coperto da un altro personaggio o da un oggetto. Niente personaggi accavallati.
- Oggetti in mano nei primi piani: vicino alla faccia.
- Chi "crolla in ginocchio" visto di fronte sembra in piedi: abbassarlo con le gambe che spariscono sotto il bordo, busto inclinato in avanti, camera un po' di lato.
- Scritte e presentazioni mai sopra le facce.

## 8. Audio
- Musica: "In this town" circa -8 dB sotto la voce (o la canzone che manda Gio). Voce sempre sopra.
- Effetti a tema per ogni azione (libreria `suoni/` + suoni sintetici), silenzio prima dei colpi forti.
- Suoni veri dei personaggi quando Gio li manda (es. la risata di Saul, 2-3 s quando lo si vede ridere).
- Mix finale a -14 LUFS. Si possono fare più versioni audio senza rifare il render.

## 9. Controlli obbligatori
1. Typecheck senza errori.
2. **Foto di OGNI scena in 3 momenti** (8%, 50%, 92%) con i log CONTROLLO (teste tagliate, piedi fuori o sotto terra, coperti). Guardare tutti i fogli e correggere, poi rifare le foto delle scene corrette.
3. Render (sul PC di Gio o, se è spento, nel cloud con `render_locale.mjs`: pezzi da 150 fotogrammi, si può rifare un solo pezzo per cambiare una scena), poi `ripara_fotogrammi.py` e i due rilevatori di fotogrammi rotti. Guardare ogni fotogramma segnalato.
4. Ascoltare/misurare il mix (voce chiara, musica udibile, niente buchi).

## 10. Consegna e pubblicazione
- Mandare a Gio come PROVA (anche versione senza musica se serve), aggiornare `registro.md` e la memoria.
- Pubblicare SOLO col sì di Gio, SEMPRE con copertina (quella di Gio), su YouTube e TikTok.
- TikTok massimo 5 hashtag. Se si ripubblica, togliere il vecchio TikTok con `annulla.json` così non esce due volte.

## 11. Video speciale "da 1 milione" (Gio 25/12, primo: Rufy02)
- Da ora si può postare UN video al giorno su Story Channel, ma fatto benissimo. Durata circa 1:30.
- Facce e corpi che SOMIGLIANO al personaggio (tutti, anche secondari ed evoluzioni): in carta.ts il campo `op` (DisegnoOP)
  dà a ognuno occhi propri (tondi, grandi, stretti, assonnati, severi, felini), naso, bocca (ghigno, sorrisetto, smorfia, labbrone),
  sopracciglia, forma del mento, segni (cicatrice, ustione, rughe, lentiggini) e proporzioni (testa, gambe, spalle).
  Esempio: src/personaggi/rufy2/cast.ts. Le trasformazioni (Gear 4 ecc.) cambiano anche la sagoma (più largo, più alto).
- Storia in proporzione: ogni tappa importante e ogni evoluzione del personaggio ha la sua scena, con i personaggi chiave presentati.
- Strati 2D davanti e dietro (petali, foglie, braci, spruzzi, pioggia, cenere, luci): PICCOLI, vicini solo ai lati, mai sulle facce.
  Le particelle additive grandi sbiancano tutta l'immagine: tenerle minuscole.
- Fisica da anime: schiaccia e allunga quando atterrano o colpiscono, cappello che rimbalza, nessuno sta dritto come un palo
  (gambe larghe, peso che si sposta, busto e testa inclinati).
- Popup e scritte in alto o piccoli in basso (nomi della ciurma piccoli sotto i sottotitoli), mai sopra le facce.
- Luce delle scene: tinte forti solo dove servono (guerra, notte); nelle scene chiare tinta bassa, sennò tutto bianco.
- (Gio 25/12, Luffy) Nel copione mai "cartone animato": si dice "anime" (alla gente non piace "cartone").
- Cronologia COMPLETA e in ordine: tutte le tappe più importanti della storia del personaggio (anche se il video si allunga un po'),
  con le scene famose rifatte come nell'anime (inquadratura e posa riconoscibili: es. il cappello in testa a Nami, la Merry che brucia).
- Inquadrature: con tanti personaggi l'auto-allargamento li rimpicciolisce: meno comparse in scena (o escluse dal controllo), camere vicine.

## 12. Lezioni Luffy03 (Gio 25/12 13:15: "pieno di bug, disegni buggati")
- Prima del render: foglio 1 foto al secondo di TUTTO il video e lista dei disegni che "sembrano sbagliati" (scatoloni, strisce strane, bianco slavato), non solo dei bug di camera.
- Mantelli (Shanks, Akainu, Kaido, Doflamingo) col disegno `op`: mantello APERTO, camicia/abito c2 al centro con il colletto a V; mai strisce bianche ai lati (sembrano una H).
- Giganti e forme potenziate (Kaido, Gear 4): `largo` massimo 1.3, sennò diventano scatoloni.
- Personaggi mai minuscoli: se i nemici sono sparsi, avvicinarli fra loro e avvicinare la camera, non allargarla.
- Folla di spalle davanti a un oggetto lontano (nave in fiamme): ciurma più vicina all'oggetto, camera alta e corta, così l'oggetto si vede sopra le teste.
- Camere lontane su set finiti (Onigashima, Marineford): il pavimento finisce e sotto diventa bianco: camera più vicina + `ritratto = true`.
- Vapore/effetti davanti ai primi piani a metà intensità, sennò la faccia si sbiadisce.

- MAI abbassare `root.position.y` sotto 0 per inginocchiare o accucciare: le gambe entrano nel pavimento (Gio 25/12 14:14). Solo `crouch()` con i piedi a terra (root.y = 0) e poca inclinazione.
- Nomi importanti nell'intro (es. "Monkey D. Luffy" = "Mànki Dì Làffi"): controllare la pronuncia in pronuncia.json prima della voce.
- Finale: una DOMANDA sul personaggio legata alla sua storia (Luffy: "Secondo te diventerà davvero il Re dei Pirati, come aveva promesso? Scrivilo nei commenti."), con la casella dei commenti che scrive una risposta.

## 13. Stile nuovo (Luffy04, Gio 25/12 sera, riferimento @anim_lore)
- Disegni: STESSE proporzioni dei nostri personaggi, ma `setVett(true)` in carta.ts: ombre nette da anime con bordo a curva, luce sul bordo, linee sottili calde, occhi lucidi (iride sfumata, pupilla, due riflessi), nero dei capelli bluastro con riflessi.
- Copione: stesso format e stessa intro, frasi più attiranti che seguono la scena (dettagli concreti, piccoli colpi di scena: "una sorpresa: Sabo è vivo"). Scriverlo MARCATO (`{stacco}parola`, `{@tempo}parola`) e usare scripts/segni_copione.py: i tagli seguono le parole anche se le frasi cambiano.
- Regia "drone": ogni scena ha il suo movimento morbido scelto per la storia (sale, scende, gira attorno, sorvola, rivela, spinta) in DRONE di Luffy04.tsx. Niente drone dove ci sono muri davanti o guerra con pavimento basso (si allontana troppo). Bagliore "fine" spento nelle scene bianche (Enies Lobby, Marineford, Nika), se no si brucia.

## 14. Grafica nuova "vettoriale + 3D" (Gio 25/12 20:01-20:04, primo video intero: Luffy)
Gio ha scelto questa grafica (prova Chopper fatta con Fable: "ci siamo quasi") e la vuole nei suoi video. Si fa con la skill `storia-vettoriale` del motore (`.claude/skills/storia-vettoriale`, codice in `progetti/vettoriale/`).
- Durata massima 1:20-1:30, con TANTE scene (una ogni 1-2 secondi, legata alle parole).
- Format e presentazione del solo protagonista restano. Proporzioni chibi vanno bene.
- Mondo a 360 gradi: camera che gira e vola come un drone e vede sempre qualcosa.
- Tutto animato nei minimi dettagli, fluido; effetti visivi e sonori su ogni azione.
- Copione a frasi corte e accattivanti. Atmosfera: ombre, sfumature, pioggia, braci, raggi di luce.
- Disegni: contorno spesso caldo, ombra netta, riflessi lucidi; mondo sfocato dietro e personaggi nitidi; bagliore leggero.
- Prove senza musica di sottofondo, salvo che Gio la chieda.
- Controllo obbligatorio: 3 foto per scena prima del render (personaggi interi nello schermo, scritte non tagliate, niente sopra la faccia).

## 15. BASE del 26/12 (Luffy "personaggi di sempre prova 2" + Killua prova 3 + Piccolo): quello che ha funzionato, da rifare SEMPRE
Gio 26/12: "questa è la BASE", "quelli di Killua e Luffy sono quelli fatti bene: hai adattato tutto al suo mondo". Ogni video nuovo parte da qui e non scende mai sotto ("non posso postare un video se quello di prima è fatto meglio").

### Cosa è la base
- Personaggi = quelli VERI di sempre (classe `Carta` del motore, cast in `src/personaggi/<nome>/cast.ts`) messi come pezzi 3D illuminati dal mondo (`vecchi.js`, `setVett(true)`): niente imitazioni disegnate, niente chibi, niente "foglio incollato".
- Mondi nuovi con modelli 3D pronti CC0 (Kenney in `/tmp/kn/x`, `mod()`), pieni di dettagli vicino all'azione, luci, nebbia colorata, atmosfera dietro e davanti. Un colore forte per scena.
- Voce veloce "RV" (`PAUSA=0.14 MAXSIL=0.2`), durata 1:20-1:30, circa 1 stacco al secondo (80-100 inquadrature), 2-4 inquadrature per frase.
- Un oggetto grande disegnato o un'idea visiva per OGNI frase (metafora: braccia che si incrociano, vestito cucito, Terra con la corona sbarrata).

### TUTTO adattato al mondo del personaggio (non riusare gli schemi di un altro anime)
- Presentazione del protagonista fatta con un oggetto del SUO anime: Luffy = manifesto WANTED, Killua = Licenza da Hunter, Piccolo = lettore di potenza (scouter) che lo inquadra. I secondari non si presentano.
- All'inizio la SUA mossa speciale fatta al meglio (Piccolo: Cannone Speciale con carica, raggio 3D e spirale 2D).
- Mondi, oggetti, suoni, scritte, transizioni: tutti del suo anime (Piccolo: rocce a strati, castello del Grande Mago, ring del Torneo, Namek, Santuario di Dio, case a cupola; capsule Saiyan, sfere del drago, Shenron).
- Finale = una domanda sul personaggio, da scrivere nei commenti.

### Transizioni (Gio 26/12: "fighe", basate su quello che SUCCEDE)
- Ogni transizione nasce da un oggetto o da un'azione della storia in quel momento: la camera parte da lontano, entra nell'oggetto e la scena dopo ESCE da lì (copertura con un BUCO a forma dell'oggetto che si apre: `copK`, tabella `TRP`/`TRK` + `extraOv`).
- Esempi fatti: Luffy = lacrima, cappello, frutto/cassa, gomma. Killua = licenza, goccia, artigli (UNA volta sola, nel momento in cui colpisce davvero e graffia anche lo schermo), ago, fulmine, yo-yo, porta, foglia. Piccolo = scouter, uovo che si schiude, gong del torneo, capsula Saiyan, spirale del Cannone, mantello, mela, sfera del drago, nuvola del Santuario, gemma del turbante.
- Mai la stessa transizione troppe volte. Zoom di camera dentro/fuori a ogni transizione, panoramica a schiaffo (`WHIP`) su qualche stacco.

### Regia
- Pochi primi piani (massimo 6-8 in tutto il video), a MEZZO BUSTO e CENTRATI (scala 1.75, y 900): mai la faccia troppo vicina o di lato.
- Variare come si filma: basso, alto, orbita, carrello, indietro, dutch, crash zoom, profilo, drone, salita, campo largo (`camS`). Mai due inquadrature uguali di fila.
- Personaggi interi dalla testa ai piedi (tranne i primi piani voluti), piedi a terra, sottotitoli a 3/4 dello schermo, scritte massimo font 215.
- Espressioni che cambiano in TUTTO il video e dentro l'inquadratura (`AUTOE` per i principali + espressioni scritte a mano nei momenti forti).
- Energie, aure, onde: SEMPRE misto 3D + 2D nello stesso effetto (volume/luce 3D nel mondo + fiamme, lampi, spirali e linee 2D disegnate).
- Combattimenti e corse curati, 3D + 2D: scambio di colpi (`scambioK`), colpo con preparazione, scia, impatto e nemico che vola (`colpoK`), polvere ai piedi nelle corse.
- Essere ORIGINALI in ogni dettaglio: provare idee nuove a ogni video (gli esempi di Gio servono per ispirarsi, non per copiarli).

### Audio
- Canzone di sottofondo che SI SENTE bene: volume 0.52 con abbassamento leggero sotto la voce (circa -5 dB sotto la voce). Gio l'ha chiesta più forte due volte.
- Voci e suoni VERI dell'anime SEMPRE (myinstants.com), a pezzetti corti: dire a Gio quali e a che secondo. Non li si può ascoltare: si scelgono dal titolo e dalla durata.
- Tanti effetti: uno a ogni stacco + passi + colpi + suoni delle transizioni (circa 300 per video).
- Se cambia solo l'audio NON si rifà il video (`ffmpeg -c:v copy`).

### Trappole viste (Killua e Piccolo)
- Effetti 2D sopra il personaggio (fiamme d'aura piene, lampi bianchi ripetuti) lo sbiadiscono: fiamme nello strato `c.mid` (dietro), lampo d'impatto solo una volta sul colpo, mai in un ciclo.
- Gusci d'aura 3D quasi trasparenti e DIETRO al personaggio; niente luci puntuali che restano accese da un'inquadratura all'altra.
- Personaggi sdraiati: opzione `rz: 1.45` (ruota attorno ai piedi: passare x = centro + metà altezza); la posa `caduto` da sola resta in piedi.
- Oggetti d'arredo a meno di 3 metri dal centro finiscono davanti alla camera.
- Video verticale = campo stretto: due personaggi lontani (più di 1,5 m dal centro) escono dai bordi; allontanare la camera o avvicinarli.
- Controllare OGNI inquadratura con le foto (foglio) e ogni transizione con due fotogrammi prima del render.

## 16. LISTA DI CONTROLLO OBBLIGATORIA (Gio 26/12: "non dimenticare mai nessun dettaglio")
Si rilegge PRIMA di cominciare e si spunta voce per voce PRIMA di consegnare. Nel messaggio di consegna si scrive cosa è stato fatto per ogni gruppo e cosa manca: se una voce non è fatta, lo si dice chiaro. Ogni giudizio nuovo di Gio diventa SUBITO una voce di questa lista.

**Storia e format**
- [ ] Durata 1:20-1:30, voce veloce, frasi corte, circa 1 stacco al secondo
- [ ] Apertura con la mossa speciale del personaggio, fatta al meglio
- [ ] Presentazione del solo protagonista con un oggetto del SUO anime; secondari non presentati
- [ ] Tono chiesto da Gio (es. triste) rispettato in racconto, colori e musica
- [ ] Finale con una domanda da commentare; nomi pronunciati all'italiana (pronuncia.json)

**Personaggi**
- [ ] Personaggi veri di sempre (Carta), curati e riconoscibili, evoluzioni comprese
- [ ] Interi dalla testa ai piedi, piedi a terra, mai tagliati ai bordi né sotto i sottotitoli
- [ ] Espressioni che cambiano in tutto il video e dentro le inquadrature

**Mondo**
- [ ] Ogni luogo è del SUO anime, con modelli 3D pronti e pieno di oggetti vicino all'azione
- [ ] Dettagli 2D disegnati SOPRA il 3D (ciuffi, fiori, sassi, crepe, torce, stendardi, nuvole da fumetto: `dett2`)
- [ ] Atmosfera in ogni scena, adatta al luogo (polvere, braci, foschia, raggi di luce, bolle, coriandoli: `atmoP` + `ATMO`)
- [ ] Un colore forte per scena, luci e ombre, niente mondi "giocattolo"

**Regia**
- [ ] Massimo 6-8 primi piani, a mezzo busto e centrati
- [ ] Inquadrature varie (basso, alto, orbita, carrello, drone, crash zoom, profilo...), mai due uguali di fila
- [ ] Un'idea visiva o un oggetto grande disegnato per ogni frase
- [ ] Come nella scena del frutto di Luffy (Gio 26/12 13:01: "proprio figa"): la camera si SPOSTA dentro ogni inquadratura (si avvicina, scivola, gira), ogni frase è una piccola sequenza causa-effetto di 3-4 inquadrature
- [ ] I personaggi RECITANO: gesticolano, muovono testa e occhi, cambiano espressione a metà inquadratura, si schiacciano e si allungano sui colpi di scena (`recita` + `shP`)

**Transizioni**
- [ ] Ognuna nasce da un oggetto o da un'azione di QUEL momento della storia, e la scena dopo esce da lì
- [ ] Ingegnose e tutte diverse (vetro che va in frantumi, uovo che si spacca, schermo che brucia, morsi...), mai la stessa due volte
- [ ] Controllate con due fotogrammi ciascuna

**Effetti e animazioni**
- [ ] Aure DISEGNATE bene: fiamma a più strati dietro al personaggio, anello a terra, sassi che salgono, scintille, saette (`auraP`), più luce 3D
- [ ] Energie, raggi e colpi sempre misto 3D + 2D (raggio con anelli, onde d'urto `onda3`, detriti `detriti3`, colonne di luce)
- [ ] Combattimenti e corse spettacolari: preparazione, scia, impatto, nemico che vola, sparizioni, polvere
- [ ] Niente effetto che sbiadisce o copre il personaggio; niente lampi che lampeggiano in ciclo

**Audio**
- [ ] Versi e voci VERI del personaggio (pacchetto voci / myinstants), a pezzetti corti: controllare lingua e contenuto col riconoscimento vocale (faster-whisper) e dire a Gio quali e a che secondo
- [ ] Suoni veri dell'anime per colpi, raggi, aure, teletrasporti
- [ ] Un effetto a ogni stacco + passi + colpi + suoni delle transizioni
- [ ] Canzone chiesta da Gio, che si sente bene (volume 0.52 con abbassamento leggero)

**Prima di consegnare**
- [ ] Foglio con le foto di OGNI inquadratura guardato e corretto
- [ ] Foglio del video finito guardato
- [ ] Confronto col video precedente: questo non deve essere fatto peggio in nessun punto
- [ ] Mai pubblicare senza il sì di Gio; file in project-files; difetti noti detti chiaramente
- [ ] Regole e questa lista aggiornate con le novità; memoria aggiornata

**Aggiunte del 26/12 pomeriggio (Piccolo prova 5, approvata e pubblicata)**
- [ ] METODO: prima una prova dei primi 10 secondi, mandata a Gio; solo dopo il resto del video
- [ ] Ogni frase scritta come una piccola sequenza sua (non uno strato uguale per tutto il video); VARIARE le idee, mai la stessa per tutto il video
- [ ] Personaggi grandi e in scorcio quando serve, mani e oggetti giganti disegnati, camera che parte da terra o da dietro e si allontana; MAI il primissimo piano con la faccia che riempie lo schermo
- [ ] Modelli 3D curati per gli oggetti importanti (es. `pianeta3` in progetti/vettoriale/piccolo/p5.js: pianeta a pezzi di roccia che si crepa di magma; palette terra/roccia/namek/luna/uovo)
- [ ] Luoghi curati in TUTTI i mondi (`curaC`: suolo dipinto, crepe accese, centinaia di sassi, creste o città lontane); mondo nuovo fatto apposta per ogni personaggio
- [ ] Lotte: i personaggi si colpiscono DAVVERO (`lottaV`: rincorsa, pugno o calcio che arriva sull'altro, testa che scatta, volo, schianto); non in ogni scena, ma dove c'è un combattimento
- [ ] La voce si capisce sempre: effetti a circa 0.38 e abbassati sotto la voce, voce x1.25, canzone 0.45 con abbassamento
- [ ] Se cambia solo un pezzo, rifare solo quei fotogrammi e non toccare il resto che è già approvato
