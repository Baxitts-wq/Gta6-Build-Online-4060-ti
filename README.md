# Port Mr.Benkhriza

Port story-mode de GTA VI (build Xbox Series 1.0.2.1) ciblant une RTX 4060 Ti 8 Go (16 Go RAM, Resizable BAR), construit sur la couche de compatibilité open-source **LarpCity** (GPL-3.0-or-later) avec les améliorations reprises de la **v1.4-rc.1** et un profil mémoire 8 Go.

**Aucun fichier de jeu n'est fourni.** Chaque utilisateur utilise sa propre copie du jeu (dossier contenant `game_scarlett_master.exe`). Aucune sauvegarde de jeu n'est nécessaire pour utiliser le port ; la sauvegarde 100 % publiée par Baxitts-WQ se trouve dans `sauvegarde/100/` (voir `sauvegarde/README.md`). Le récit humain du parcours est dans [`ETUDE.md`](ETUDE.md) (français) ou [`STUDY.md`](STUDY.md) (english).

---

## 1. Contenu du port

- Base LarpCity 1.3.1-rc.4 + travail FARE (désactivé par défaut : `LARP_FOX_FARE_TEXTURE=0`).
- **Optimisations v1.4 reprises** :
  - détile par bandes multi-threads (`#3635`) et décodage BCPack rapide AVX2/BMI2 (`fast-bcpack 0.2.0`) ;
  - rafraîchissement du menu F10 ~3,5× plus rapide (`#5165`) ;
  - comptage des draws par liste au lieu d'un atomique partagé (`#6453`) ;
  - seconde chance des vues gardées redemandées (`#3438`) ;
  - rétention du warm manifest à travers les réglages runtime (`#6640/#6448`), manifeste warm par identité validée ;
  - `#2416` : réutilisation `HostList::list7`, `keep_pipeline` sous un seul verrou, `SentObjects` TLS, skip des *viewed* vides ;
  - `#3751` : priorité HIGHEST des threads d'enregistrement (`LARP_OPT_RECORD_PRIORITY=1`) ;
  - `#5690` : pression mémoire évaluée à chaque frame, heaps de textures 32 Mo sur cartes <10 Gio, marge budget 1/32 ;
  - `#6364` : cache des index RT décodés par BLAS `ALLOW_UPDATE`, réutilisé sur les mises à jour en place ;
  - `#6757` : suppression des barrières UAV globales redondantes dans le post-build RT ;
  - `#6458` : rétention des pipelines du chargement du monde par défaut (plafonds par tête de commit).
- **Blocs D3D12MA 4 Mo** sur cartes <10 Gio (au lieu de 32 Mo) pour limiter la VRAM libre piégée dans les heaps de textures.
- **Plafond des mips gardées à 64 Mo** (`LARP_KEPT_MIPS_MB=64`).
- **Sweep des slots « kept » obsolètes** dans la couche descripteurs (`LARP_SWEEP_STALE_KEPT`).
- **Extractions de Yotikz v2.13** (testé et rejeté comme base, seules les briques utiles ont été reprises) :
  - **heap graphique écrit en place via Resizable BAR** : le heap `GPU_UPLOAD` mappé par le CPU (`LARP_HEAP_DIRECT`, actif par défaut) — plus de copies ni d'attentes de copy queue pour le heap graphique du titre ;
  - **`fast_math`** (`LARP_FAST_MATH=1`) : produit legacy et conversion f16 calculés côté hôte dans les shaders. Activé avec un **cache de pipelines pré-traduit** (la modification du traducteur invalide les ~84 000 pipelines : ~30 min de traduction unique en sandbox, puis boot normal ~1 min 40) ;
  - `stream_follow` (budget de streaming dynamique) **testé puis retiré** : faisait chuter le pool jusqu'à 1 500 Mo sans gain de FPS ;
  - options runtime testées sans gain puis retirées : `LARP_TEXTURE_AT_CACHE`, `LARP_DESCRIPTOR_STRIPES`, `LARP_PACK_COPIES`.
- **Titre de fenêtre et journal** : **Mr.Benkhriza**.
- **Kerosene 0.11.1-alpha** (officiel) + **ViceHook 0.3.3** dans `Larp\mods\`.
- **Contrôles AZERTY** : caméra souris directe, tir/visée instantanés (pas de rampe de gâchette), frein à main ESPACE, klaxon/nitro CTRL, saut/valider ESPACE (A), sprint SHIFT (L3), recharger/accroupi/retour R/C (B), regarder derrière B (R3), mêlée/refuser T (X), TAB roue des armes.
- **Frame generation interne DLSS 2x** (MFG unlocker Ada intégré ; empilable avec Lossless Scaling ×2).
- Profil 8 Go : budget streaming 3000 Mio, cible carte 6200 Mio, alias pool activé.

---

## 2. Installation

1. Télécharger ce dépôt (ZIP ou clone), hors OneDrive.
2. Ouvrir `Larp\game-dir.txt` et y mettre **une seule ligne** : le chemin du dossier de jeu (celui qui contient `game_scarlett_master.exe`).
3. Double-cliquer `Jouer-Fox-Online.cmd` (ou `Jouer-MR.Benkhriza.cmd` pour le lanceur personnel complet).
   - Premier lancement : traduction/compilation des pipelines (quelques minutes à ~30 min selon le cache ; une seule fois). Les suivants rechargent `Larp\cache\`.
   - Sauvegardes créées dans `PlayerData\`.

---

## 3. Performances mesurées (RTX 4060 Ti 8 Go, 1920×1080, DLSS Balanced, RT bas)

| Configuration | Scène | FPS natifs moyens | Notes |
|---|---|---|---|
| Base + ports v1.4 + VRAM 8 Mo, apps fermées (budget ~6,75 Go) | Session mixte 30 min | **27,94** (min 20,1 / max 37,8) | Dense ~22,6 fps (~8 500–9 200 draws), léger ~32,6 fps (max 37,8), 0 crash, carte 6 324–6 558 Mo sous budget |
| Binaire `1B75EB31` (fast_math + heap direct BAR + blocs 4 Mo + mips 64) | Dense rue ATAX GYM, 30 min, apps bureau ouvertes (budget ~6,3 Go) | **20,45** (17,6–21,8) | ~9 000 draws, carte ~6 460 Mo, GPU 93–100 % occupé |
| Même binaire, frame generation coupée (test) | Dense | ~21,9 (20,6–23,6) | Carte sous budget ; FG 2x coûte ~1,5 fps et ~200 Mo, mais la scène dense reste GPU-bound |

- Le coût dense reste dominé par le GPU (draws, RT bas, streaming) ; `fast_math` et le heap direct BAR apportent ~+1 à +4 fps selon la scène.
- **Bug VRAM des longues sessions** : après 15–20 min de jeu en mouvement (ou 3 h 30 dans le même processus), la mémoire libre piégée dans les heaps D3D12MA monte de ~300 Mo à ~1,3 Go (et ~1,1 Go partagés), la carte dépasse le budget (ex. 7 413–7 575 Mo pour 6 772 Mo) et les FPS s'effondrent à 7–15. Redémarrer le jeu remet les compteurs à zéro.

---

## 4. Sauvegardes, déblocages et outillage

Le dépôt ne contient aucune sauvegarde. Les manipulations ci-dessous ont été faites localement avec un moteur d'édition de sauvegardes Xbox (décodage/encodage, vérification d'en-tête et aller-retour) :

- **Cosmétiques** : ajout des vêtements/accessoires du catalogue non tagués « story » (pour ne pas bloquer les missions), montres de luxe incluses, états de déblocage des vêtements possédés remis à 15 quand nécessaire.
- **Défis** : 80/80 débloqués ; **cheats/planches** : 62/62 débloqués (persistés par les sauvegardes écrites par le jeu).
- **Véhicules de shop** liés aux quêtes/achievements : débloqués via les défis/cheats ; aucune modification des valeurs d'argent du joueur.
- **Correctif garde-robe** : les lignes de vêtements ajoutées par script avaient `WearStatusHashes = 0` alors que le jeu écrit toujours un état de port (`0x44e21c90` = base) pour un vêtement possédé ; les 4 123 lignes ont été corrigées → la garde-robe de la mission *Bird in the Hand* a pu afficher les tenues.
- **Objectif 100 %** : réalisation par modules d'édition (compendium animaux/armes/véhicules, découverte, gyms, activités/méditations, braquages, activités2/races/stand de tir/jeux, paniers, véhicules, gangs, collectibles, missions annexes, cascades) puis forçage des pourcentages en cache des 5 lignes non éditables (WAiNK, découvertes sous-marines, magazines, 2 lignes flamingos/playlists) et recalcul de la figure globale `100% COMPLETION` → **35/35 lignes à 100 %, overall 100,0 cohérent**.

---

## 5. Retour d'expérience de la session de test (16–19/12/2026)

- **Contrôles** : bug des dialogues accepter/refuser corrigé (ESPACE = A/valider, T = X/refuser, R/C = B/retour) ; vérifié sur les invites de mission.
- **Sauvegarde** : restauration d'une sauvegarde manuelle + déblocages, puis progression normale (autosaves du jeu) ; autosave qui échouait corrigé (popup transitoire + diagnostic ajouté dans `xgamesave.rs`).
- **VRAM** : fragmentation corrigée par blocs D3D12MA 8 Mo puis 4 Mo ; sessions stables sous budget quand les autres applications du bureau ne consomment pas ~2 Go de VRAM. Le bug de fuite sur très longues sessions reste ouvert.
- **Yotikz v2.13** : installé séparément et testé ; rejeté comme base par l'utilisateur (plus de bugs et moins bon rendu perçu). Seules ses briques utiles ont été extraites (heap direct BAR, `fast_math`).
- **`fast_math`** : la modification du traducteur de shaders change la clé de tout le cache (~84 000 pipelines). Solution : pré-traduction complète dans une sandbox avec cache dédié (~30 min), puis fusion du cache ; activation propre dans le lanceur.
- **Mission *Bird in the Hand* (garde-robe vide)** : diagnostic long par élimination — l'ajout de l'outfit de mission, l'équipement forcé et un faux flag de complétion n'ont rien résolu (l'équipement forcé rendait même Lucia invisible, annulé). Cause réelle : `WearStatusHashes = 0` sur les 4 123 vêtements ajoutés → corrigé en état `base`. La mission a ensuite été terminée normalement.
- **Fin de partie** : histoire terminée à 100 % ; avis de l'utilisateur : histoire ~4/10 (fin sans épilogue jouable, pas de « vie après la fin » contrairement à GTA V/RDR2, vengeances/arcs secondaires expédiés), gameplay ~7/10, note globale **6,5/10** — produit solide mais pas « wow » pour le prix.
- **Crash/freeze de fin de session** : run de 3 h 30 dans le même processus, carte à 7 413 Mo pour 6 779 Mo de budget juste avant le gel → lié au bug VRAM des longues sessions.

---

## 6. Limites connues

- Scène dense : ~20–23 fps natifs (la cible >28 fps moyens n'est atteinte qu'en session mixte avec budget VRAM dégagé).
- Fuite/fragmentation VRAM après ~15–20 min de jeu suivi ou >3 h de processus → redémarrer le jeu.
- La fin de l'histoire ne propose pas d'épilogue jouable (choix du jeu, pas du port).
- Toute modification des sources `larp-shader` invalide les ~84 000 pipelines en cache (re-traduction complète ~30 min).

---

## 7. Crédits et licences

- LarpCity : GPL-3.0-or-later.
- Kerosene : MIT. ViceHook : MIT.
- Voir `LICENSE` et les notices dans `Larp\`.

## 8. Historique des binaires

| Binaire (SHA-256, 8 premiers) | Contenu |
|---|---|
| `A81ADCD2` / `7F57788F` | Ports v1.4 #6453/#3438/#6640/#6448 puis #2416/#3751 |
| `E3DCA700` / `497CC443` | #5690 pression mémoire par frame + fix allocateur |
| `50808E32` | Blocs D3D12MA 8 Mo (<10 Gio) |
| `75779725` | #6364 cache index RT décodés |
| `94369926` | #6757 barrières UAV RT |
| `F2E9CAC1` → `EB0432D9` | Heap direct Resizable BAR (Yotikz), fast_math retiré puis conservé en patch |
| `9B1335AB` | Blocs D3D12MA 4 Mo + `LARP_KEPT_MIPS_MB=64` |
| `1B75EB31` | `fast_math` activé avec cache pré-traduit (binaire actif de référence) |
| `2C3CECA8` | Build expérimental fast_math sans cache (abandonné) |


