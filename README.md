# Port Mr.Benkhriza

Port story-mode pour GTA VI (build Xbox Series 1.0.2.1), profil RTX 4060 Ti 8 Go. BÃ¢ti sur la couche de compatibilitÃ© open-source LarpCity (GPL-3.0-or-later), avec les amÃ©liorations reprises de la v1.4-rc.1 et les rÃ©glages 8 Go.

**Aucun fichier de jeu n'est fourni.** Chaque utilisateur utilise sa propre copie du jeu (dossier contenant `game_scarlett_master.exe`). Aucune sauvegarde n'est incluse.

## Ce que contient ce port

- Base LarpCity 1.3.1-rc.4 + travail FARE (FARE dÃ©sactivÃ© par dÃ©faut : `LARP_FOX_FARE_TEXTURE=0`).
- AmÃ©liorations reprises de LarpCity v1.4-rc.1 :
  - dÃ©tile par bandes multi-threads (`#3635`) et dÃ©codage BCPack rapide AVX2/BMI2 (`fast-bcpack 0.2.0`)
  - rafraÃ®chissement du menu F10 3,5Ã— plus rapide (`#5165`)
- Titre de fenÃªtre et journal : **Mr.Benkhriza**.
- Kerosene 0.11.1-alpha (officiel) + ViceHook 0.3.3 fournis dans `Larp\mods\`.
- Commandes AZERTY, camÃ©ra souris directe, tir/visÃ©e instantanÃ©s, FG interne DLSS 2x (empilable avec Lossless Scaling Ã—2 via `Ctrl+Alt+S`).
- Profil 8 Go : budget streaming 3000 Mio, cible carte 6200 Mio, alias pool activÃ©.

## Installation

1. TÃ©lÃ©charger ce dÃ©pÃ´t (ZIP ou clone), hors OneDrive.
2. Ouvrir `Larp\game-dir.txt` et mettre **une seule ligne** : le chemin de votre dossier de jeu (celui qui contient `game_scarlett_master.exe`).
3. Double-cliquer `Jouer-Fox-Online.cmd`.
   - Premier lancement : compilation des pipelines (quelques minutes, une fois). Les suivants rechargent le cache `Larp\cache\`.
   - Sauvegardes crÃ©Ã©es dans `PlayerData\`.

## Commandes

- DÃ©placement **ZQSD**, souris directe (pas de recentrage).
- Kerosene : **Home** (ou **F4**).
- `Ctrl+Alt+S` : Lossless Scaling Ã—2 en plus du FG interne 2x.

## DÃ©pannage

- Lancer Ã©choue : vÃ©rifier `Larp\game-dir.txt`.
- Supprimer `Larp\cache\` force une recompilation complÃ¨te (Ã  Ã©viter : lent).
- Ne pas empiler deux versions de Kerosene dans `Larp\mods`.

## Licences

LarpCity : GPL-3.0-or-later. Kerosene : MIT. ViceHook : MIT. Voir les fichiers `LICENSE` / notices dans `Larp\`.





- Ports v1.4-rc.1 supplémentaires (17/12) : comptage des draws par liste au lieu d'un atomique partagé (#6453), seconde chance des vues gardées redemandées (#3438), rétention du warm manifest à travers les réglages runtime (#6640/#6448). Binaire A81ADCD2.


- Ports v1.4 (17/12) : #2416 (reutilisation list7, keep_pipeline sous un verrou, SentObjects TLS, skip viewed vide) et #3751 (LARP_OPT_RECORD_PRIORITY=1 actif dans le lanceur). Binaire 7F57788F. Mesure A81ADCD2 30 min : 21,07 FPS moyens natifs (16,7-26,6), VRAM 6,5->7,1 Go pour ~6,6 Go de budget, aucun crash.


- Port v1.4 #5690 (17/12) : pression memoire passee a chaque frame, heaps textures 32 Mo sur cartes <10 Gio, marge budget 1/32 (min 160 Mo), plancher pager 2400 Mo. Binaire E3DCA700.


- Correctif 17/12 : suppression d'un appel duplique a l'allocateur de textures dans le port #5690 (32 Mo effectif sur <10 Gio). Binaire 497CC443.


- 18/12 : blocs D3D12MA 8 Mo sur cartes <10 Gio (au lieu de 32 Mo) pour reduire la VRAM libre piegee dans les heaps (1,7 Go observes sur session longue). Binaire 50808E32.


- 18/12 : port v1.4 #6364 adapte a la base : cache des index RT decodes par BLAS ALLOW_UPDATE reutilise sur les updates en place (supprime ~100-150 dispatchs/frame). Binaire 75779725.


- 18/12 : #6757 adapte : suppression des barrieres UAV globales redondantes dans give_sizes (post-build RT). Binaire 94369926.


- 18/12 : optimisations soutirees de Yotikz v2.13 : heap graphique ecrit en place via Resizable BAR (heap GPU_UPLOAD, plus de copies copy queue) et LARP_FAST_MATH=1 (produit/conversion 16 bits hote dans les shaders). Binaire F2E9CAC1.



- 18/12 : LARP_FAST_MATH retire du build par defaut (cela forcait une re-traduction complete des shaders) ; patch conserve dans G:/GtaBench/fastmath-yotikz-v2.13.patch. Heap direct Resizable BAR conserve. Binaire EB0432D9.




- 18/12 : test de stream_follow (Yotikz) non concluant : baisse le pool jusqu'a 1500 Mo sans gagner de FPS (22,7) -> retire, binaire EB0432D9 (heap direct seul) replace.


- 18/12 : blocs D3D12MA 4 Mo sur cartes <10 Gio (au lieu de 8 Mo) pour reduire encore la VRAM libre piegee. Binaire 9B1335AB.




- 18/12 : LARP_FAST_MATH teste puis retire : la modification du traducteur force la recompilation complete des 84 000 pipelines (tres long, >30 min, seulement 500 shaders/460 blobs en 10 min) ; patch conserve G:/GtaBench/fastmath-yotikz-v2.13.patch (experimental). Binaire actif 9B1335AB (blocs 4 Mo, mips 64 Mo, heap direct Resizable BAR).


- 18/12 soir : fast_math active (LARP_FAST_MATH=1, patch Yotikz) avec cache de pipelines pre-traduite (24,3 Go) ; binaire 1B75EB31 + blocs 4 Mo + mips 64 Mo + heap direct BAR. Mesure 30 min monde : 20,45 fps moyens (17,6-21,8), CPU-bound (~9 000 draws, attente GPU 6-10 ms sur 48 ms).

