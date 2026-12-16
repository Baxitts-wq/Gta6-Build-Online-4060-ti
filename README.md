# Port Mr.Benkhriza

Port story-mode pour GTA VI (build Xbox Series 1.0.2.1), profil RTX 4060 Ti 8 Go. Bâti sur la couche de compatibilité open-source LarpCity (GPL-3.0-or-later), avec les améliorations reprises de la v1.4-rc.1 et les réglages 8 Go.

**Aucun fichier de jeu n'est fourni.** Chaque utilisateur utilise sa propre copie du jeu (dossier contenant `game_scarlett_master.exe`). Aucune sauvegarde n'est incluse.

## Ce que contient ce port

- Base LarpCity 1.3.1-rc.4 + travail FARE (FARE désactivé par défaut : `LARP_FOX_FARE_TEXTURE=0`).
- Améliorations reprises de LarpCity v1.4-rc.1 :
  - détile par bandes multi-threads (`#3635`) et décodage BCPack rapide AVX2/BMI2 (`fast-bcpack 0.2.0`)
  - rafraîchissement du menu F10 3,5× plus rapide (`#5165`)
- Titre de fenêtre et journal : **Mr.Benkhriza**.
- Kerosene 0.11.1-alpha (officiel) + ViceHook 0.3.3 fournis dans `Larp\mods\`.
- Commandes AZERTY, caméra souris directe, tir/visée instantanés, FG interne DLSS 2x (empilable avec Lossless Scaling ×2 via `Ctrl+Alt+S`).
- Profil 8 Go : budget streaming 3000 Mio, cible carte 6200 Mio, alias pool activé.

## Installation

1. Télécharger ce dépôt (ZIP ou clone), hors OneDrive.
2. Ouvrir `Larp\game-dir.txt` et mettre **une seule ligne** : le chemin de votre dossier de jeu (celui qui contient `game_scarlett_master.exe`).
3. Double-cliquer `Jouer-Fox-Online.cmd`.
   - Premier lancement : compilation des pipelines (quelques minutes, une fois). Les suivants rechargent le cache `Larp\cache\`.
   - Sauvegardes créées dans `PlayerData\`.

## Commandes

- Déplacement **ZQSD**, souris directe (pas de recentrage).
- Kerosene : **Home** (ou **F4**).
- `Ctrl+Alt+S` : Lossless Scaling ×2 en plus du FG interne 2x.

## Dépannage

- Lancer échoue : vérifier `Larp\game-dir.txt`.
- Supprimer `Larp\cache\` force une recompilation complète (à éviter : lent).
- Ne pas empiler deux versions de Kerosene dans `Larp\mods`.

## Licences

LarpCity : GPL-3.0-or-later. Kerosene : MIT. ViceHook : MIT. Voir les fichiers `LICENSE` / notices dans `Larp\`.
