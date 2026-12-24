# Blocs Stories

Repo del canale **Blocs Stories**: collegamento a YouTube (e TikTok via Buffer) e pubblicazione.
I video 3D li fa il motore 3D (`DeployGio/Motore-3D`, render sul PC di Gio). Per ora **niente automatico**.

## Pubblicare un video (a mano)
- Actions > **Chiedi un video a blox** > Run workflow: composizione, titolo, descrizione, tag, ora, copertina.
  Lancia il render sul PC, aspetta, scarica il video e lo carica su YouTube (e TikTok se collegato).
  Con `run` = ID di un render già fatto salta il render.
- Video mp4 già pronto: **Carica un file dal ramo** (`carica-file.yml`). Il video NON si mette in questo repo, che è pubblico: va in un ramo di
  `DeployGio/Motore-3D` (privato), cartella `da-pubblicare/`, e il file si indica con `3d:<ramo>:da-pubblicare/<nome>.mp4` (uguale la copertina).
- **Anteprima**: scarica un render del motore e lo mette nella release in bozza "anteprime-nascoste" per guardarlo.

## Secrets
- `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN`: le stesse chiavi del canale già usate in blox-serie
  (lì il token si chiama `YT_TOKEN_1`).
- `BLOX_TOKEN`: token GitHub fine-grained solo per il motore 3D (Actions: Read and write, Contents: Read).
- `BUFFER_API_KEY`: solo per TikTok (stessa chiave di clipping), più `tiktok_buffer_canale` in `config.yaml`.
- Variabile `MOTORE_3D` (facoltativa): nome del repo motore (predefinito `DeployGio/Motore-3D`).
- `collega-youtube.yml` + `scripts/`: per ricollegare il canale se il token scade.
