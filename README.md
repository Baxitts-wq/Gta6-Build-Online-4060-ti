# GTA VI — Fox Hybrid Build (RTX 4060 Ti 8 Go) + Online SixM

Build perso prêt à jouer, profil 4060 Ti 8 Go : LarpCity (wrapper), Kerosene officiel 0.11.1-alpha, commandes AZERTY, caméra souris directe, FG DLSS 2x interne.

**Aucun fichier de jeu n'est fourni ici** : chacun utilise sa propre copie du jeu (dossier contenant `game_scarlett_master.exe`). Aucune sauvegarde n'est incluse.

## Installation (ton pote)

1. Clone ou télécharge ce dépôt (le dossier peut aller n'importe où, hors OneDrive).
2. Ouvre `Larp\game-dir.txt` et mets **une seule ligne** : le chemin de ton dossier de jeu, celui qui contient `game_scarlett_master.exe`.
3. Double-clique **`Jouer-Fox-Online.cmd`**.
   - Premier lancement : le jeu compile ses pipelines (quelques minutes, une seule fois). Les suivants chargent le cache.
   - Sauvegardes dans `PlayerData\` (créé au premier lancement).

## Commandes

- Déplacement **ZQSD**, souris directe (pas de recentrage).
- Kerosene : **Home** (ou **F4** si le menu ne répond pas).
- `Ctrl+Alt+S` : active Lossless Scaling ×2 en plus du FG interne 2x (4x à l'écran).
- Tir et visée instantanés.

## Jouer ensemble (SixM — multi communautaire, pas l'online officiel)

1. Les deux joueurs : installe SixM avec `SixM-Windows-Launcher.zip` (https://github.com/traidy2222/sixm/releases/latest), lance `launcher.bat` et pointe-le sur ce dossier. Sinon, copie `sixm.dll` et `sixm_host.dll` (de `sixm-mod-p11.zip`) dans `Larp\mods\`.
2. Un joueur héberge : télécharge `sixm-server-p11.zip` (même page Releases), lance le serveur, note l'IP locale (ex. `192.168.x.x`) — ouvre le port indiqué dans le pare-feu.
3. En jeu : **F8** → rejoindre le serveur de l'hôte (même protocole `p11`). Les deux joueurs doivent avoir la même version du build.

## Rollback / dépannage

- Si un lancement échoue : `Larp\bin\larp.exe` (stable `FD13A906…`) est le binaire de référence ; supprimer `Larp\cache\` force une recompilation propre.
- Ne pas mettre Kerosene d'une autre version dans `Larp\mods` en même temps (conflits de plugins).
