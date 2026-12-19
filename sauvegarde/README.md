# Sauvegarde 100 % — « La fin du chemin »

Autosave finale de **Baxitts-WQ** (Baxi) (19/12/2026), publiée telle quelle pour être rechargée plus tard.

## Contenu

- `0`, `1`, `blobs`, `manifest` : version **v1712** de l'autosave `SARC0015~f3ad35e1a05a7da0`.
- Titre interne : `(Auto) La fin du chemin`.
- **Histoire** : 100 %.
- **Checklist** : 35/35 lignes à 100 %, `100% COMPLETION` = 100,0 (stocké = recalculé = cohérent).
- **Compte en banque** : intact (ledger identique à la version d'origine).
- Aucune donnée de compte dans l'en-tête (titre, tailles, hash, date uniquement).

## Restauration

1. Ferme le jeu.
2. Copie ton `PlayerData` actuel ailleurs (on ne touche jamais à une sauvegarde sans backup).
3. Va dans :
   `PlayerData\7952987A\saves\0009000000000001\00000000-0000-0000-0000-00007952987a\SARC0015~f3ad35e1a05a7da0\`
4. Crée un dossier `v<N+1>` (où `N` est la plus grande version existante, par exemple `v1712` si aucune version n'existe) et copie dedans `0`, `1`, `blobs`, `manifest`.
5. Relance le jeu et charge l'autosave : tu dois arriver sur *La fin du chemin* avec l'écran 100 %.

> Le titre peut supprimer les anciennes versions à la première sauvegarde : garde une copie de ce dossier ailleurs.

Récit complet du parcours : voir [`../ETUDE.md`](../ETUDE.md).
