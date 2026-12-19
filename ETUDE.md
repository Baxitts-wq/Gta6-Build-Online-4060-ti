# Étude du parcours : finir GTA VI sur PC avec le port Mr.Benkhriza

**Langue :** [Français](ETUDE.md) | [English](STUDY.md)

> Récit et témoignage de **Baxitts-WQ** (Baxi), développeur.  
> Ce document n'est pas une fiche technique : c'est l'étude de ce que j'ai vécu, de la première ligne noire à l'écran 100 %, en passant par les bugs, les nuits blanches et les missions qui m'ont marqué.  
> *Mr.Benkhriza* est le nom du port (et de la fenêtre du jeu) ; moi, je suis Baxitts-WQ (Baxi), le gars derrière.

---

## 1. Qui je suis et pourquoi ce document

Je suis développeur. J'ai voulu garder une trace humaine de mon parcours sur GTA VI version PC, pas juste une liste de commits. Un jour je reviendrai sur ce dépôt, je remettrai ma sauvegarde 100 %, et je veux retrouver des souvenirs : comment c'était au début, ce qui buguait, ce que je pensais vraiment du jeu, ce que mes potes et le public en disaient.

Et je veux que les gens qui tombent sur ce port comprennent **par quoi on est passés** pour arriver à quelque chose de jouable. Pas un pamphlet, pas un article de presse : une étude, avec mes mots.

---

## 2. Fiche technique de l'expérience

| Élément | Détail |
|---|---|
| Machine de test | PC avec RTX 4060 Ti 8 Go, i5-14400F, 16 Go de RAM, Resizable BAR activé |
| Jeu | GTA VI, build Xbox Series 1.0.2.1, lancé via la couche de compatibilité LarpCity (port **Mr.Benkhriza**) |
| Affichage | 1920×1080, DLSS Balanced, RT bas, TAA off, motion blur off |
| Cadence | 25–30 FPS constants en jeu à la fin du parcours (le cap console à 30 FPS + FG x2 pour la fluidité perçue) |
| Version du port documentée ici | binaire `1B75EB31` (fast_math + heap direct Resizable BAR + blocs D3D12MA 4 Mo + mips gardées 64 Mo), cache de pipelines pré-traduit |
| Sauvegarde publiée | `sauvegarde/100/` — autosave **v1712**, 100 % complétion, titre interne `(Auto) La fin du chemin` |

À côté de ça, j'ai une **PS5** et GTA VI sur PlayStation. Le PC, c'est pour retrouver l'expérience ordinateur : je n'aime pas être bloqué à 30 FPS natifs. Sur PC, avec un upscaler et un DLSS x2 qui amène la fluidité perçue autour de 60, je suis à l'aise. Ce n'était pas un investissement pour le futur, juste envie de jouer au jeu comme je l'aime.

---

## 3. Les débuts : « juste la cinématique, c'était déjà un miracle »

Je n'étais pas là dès le premier jour. J'ai vu la trend sur Twitter. Un pote avait essayé sur un build AMD — et AMD était toujours en retard à l'époque. Ses builds à lui, c'était des **blocs noirs**, le bail était mal fait. Ça se lançait par miracle : tu voyais **juste la cinématique**, passer la prison c'était déjà un miracle.

Puis le truc a évolué de fou. Tous les jours il y avait un nouveau build, une nouvelle correction, une nouvelle galère. Et au bout d'un moment, il y a eu un port stable avec lequel j'ai pu **finir le jeu**, à 25–30 FPS constants.

Quand je repense au chemin parcouru depuis les blocs noirs, c'est n'importe quoi. Personne n'y croyait vraiment, et pourtant on y est arrivés.

---

## 4. Mes règles, ce qui est sacré

Il y a trois choses que je n'ai jamais voulu négocier, et je les ai répétées pendant toute la session :

1. **Les graphismes.** On ne touche pas aux réglages graphiques. Pas parce que je fais une fixette sur la VRAM, mais parce que si on baisse les graphismes, on ne peut plus dire qu'on a gagné contre les joueurs console. Le jeu doit rester beau, réaliste, avec ses explosions, sa lumière, Vice City. On optimise le port, pas le rendu.
2. **Le budget de streaming / la mémoire.** On ne descend pas en dessous de ce qui est nécessaire pour ne pas dégrader les textures et les détails. On peut corriger la mémoire, la fragmentation, la fuite — mais pas appauvrir le jeu pour gagner des FPS.
3. **L'argent.** On ne touche jamais au compte en banque. Je veux farmer, commencer de zéro, sentir la progression. M'ajouter de l'argent, c'est supprimer le seul objectif du jeu. À côté de ça, dans GTA VI, le jeu est **dur** : si je n'avais pas eu un mode menu / TP quand une mission est trop relou, franchement, je ne l'aurais pas fini. Je me téléporte quand la mission me casse les pieds ou que Rockstar nous impose une de ces idées qu'on n'a pas la patience de faire, surtout sur PC.

C'est aussi pour ça que je voulais mes contrôles AZERTY propres, le clavier/souris, mes hotkeys : la sensation PC.

---

## 5. Chronologie du parcours (décembre 2026)

### 9–15 décembre — Le port, les tests, les réglages
Installation, premiers réglages, FARE, les premières optimisations reprises de LarpCity v1.4 : décompactage des textures, menu F10, comptage des draws, priorité des threads d'enregistrement, etc. Les builds se succèdent. On corrige les contrôles, on sauvegarde avant chaque test, on compare. Le jeu tourne, mais les scènes denses restent lourdes (20–23 FPS) et la carte 8 Go souffre dès que d'autres applications ouvertes sur le bureau : Discord, Opera, wallpaper, overlay NVIDIA prennent ~2 Go de VRAM, le budget du jeu tombe à ~6,3 Go et la mémoire débordée fait chuter les FPS.

### 16–17 décembre — La sauvegarde et les premiers déblocages
Débordements, sauvegarde à restaurer, mission Shayna bloquée par les contrôles : ESPACE envoyait « refuser » au lieu de « accepter ». Correction : ESPACE = A (valider/accepter), T = X (refuser/mêlée), R/C = B (retour), SHIFT = L3 (sprint), B = R3. Un test grandeur nature valide les invites « ÉCRASER Espace / SUPPRIMER T / RETOUR R ».

On nettoie aussi la sauvegarde : l'autosave refusait de temps en temps, un message de diagnostic est ajouté. Puis on applique les déblocages demandés : **cosmétiques non-story** (pour ne pas bloquer les missions), **défis 80/80**, **cheats/planches 62/62**, et les **véhicules de shop** débloqués par les défis/cheats — sans jamais toucher au compte en banque.

### 18 décembre — La VRAM, Yotikz, fast_math
Les blocs d'allocation passent de 32 Mo à 8 Mo puis 4 Mo pour limiter la VRAM libre piégée dans les heaps. On adapte le cache des index RT (#6364) et on supprime des barrières UAV redondantes (#6757).

J'installe et je teste **Yotikz v2.13**, un fork concurrent qui se targue d'être plus stable sur les cartes 8 Go. Verdict : **c'est nul à côté de ma version** — moins de bugs chez moi, de meilleurs graphismes. On le laisse de côté, mais on lui soutire ce qu'il a de bon : le **heap graphique écrit en place via Resizable BAR** (fini les copies copy-queue) et le **`fast_math`** (calculs hôte dans les shaders). Le `fast_math` force une re-traduction complète des ~84 000 pipelines : je la fais une fois en sandbox (~30 min), je fusionne le cache, et le boot redevient normal (~1 min 40).

Le `stream_follow` de Yotikz (budget dynamique) est testé puis jeté : il faisait descendre le pool jusqu'à 1 500 Mo sans gagner un FPS. Les options `TEXTURE_AT_CACHE`, `DESCRIPTOR_STRIPES`, `PACK_COPIES` : testées, aucun gain, retirées.

### 18–19 décembre — La mission *Bird in the Hand* et la garde-robe vide
Grand moment de galère. La mission demande de se changer, j'ouvre la garde-robe : **aucune tenue ne s'affiche**, juste « QUITTER R ». On essaie plein de choses : ajouter l'outfit de mission dans la sauvegarde, équiper les vêtements de force (Lucia devient **invisible**, on annule tout), forcer un flag de complétion (la mission ne se skip pas comme ça).

La vraie cause, à la fin : les **4 123 vêtements ajoutés par le script d'unlock avaient `WearStatusHashes = 0`**, alors que le jeu écrit toujours un état de port (`0x44e21c90` = base) pour un vêtement possédé. Une fois les 4 123 lignes corrigées, la garde-robe s'est affichée et la mission a pu être terminée normalement. Leçon : dans une sauvegarde, ce n'est pas parce que le vêtement est dans l'inventaire qu'il existe aux yeux du menu.

### 19 décembre — La fin du jeu, le crash et le 100 %
Je termine l'histoire. Run de 3 h 30 dans le même processus : le jeu se fige et je dois le fermer. Dans le log, juste avant le gel, la carte était à **7 413 Mo pour 6 779 Mo de budget** — encore le bug VRAM des longues sessions. Ma sauvegarde de 04:05 contenait tous les records jusqu'à *Taking Liberties* mais pas la dernière mission en cours. On a cherché à me remettre dedans, téléportation à l'emplacement de *The End of the Road*, etc. Au final j'ai réussi à finir par moi-même. Mon conseil : relancer le jeu toutes les ~2 h pour éviter le crash mémoire.

Après la fin, on a fabriqué la sauvegarde **100 %** publiée ici (35/35 lignes, figure globale 100,0 cohérente, compte en banque intact) et documenté tout ça.

---

## 6. La galère technique, sans filtre

- **Le début** : ça crashait. En fait, je mettais trop d'upscaling : DLSS x3 empilé avec une autre frame generation sur une carte 8 Go, ce n'est pas cohérent. Et au début ça tournait à 15 FPS. À la fin j'ai compris que **x2 suffit**.
- **Les longues sessions** : après 15–20 min de jeu en mouvement, la mémoire libre piégée dans les heaps monte de ~300 Mo à ~1,3 Go, la carte dépasse le budget et les FPS tombent à 7–15. Le redémarrage remet tout à zéro.
- **Les contrôles** : ESPACE mal mappé au début, dialogues accepter/refuser inversés, hotkeys à adapter. Une fois corrigé, c'est propre.
- **La garde-robe** : voir ci-dessus. C'est le bug qui m'a le plus pris la tête parce qu'il bloquait la mission.
- **Ma connexion** : ma net est la pire expérience que j'ai eue, c'est dégueulasse, et même avec la visserie (la visée/la finition) ce n'est jamais adapté. Chaque jour je suis obligé de modifier un truc. Ça fait partie du quotidien du joueur PC.
- **Les builds** : la communauté est énorme, il y a plein de builds mainstream (Vodka, etc.). Mais franchement, **un build de niche adapté à ton matériel exact vaut mieux** : la personne a le même ordinateur que toi, vous faites tourner la même chose. Que ce soit Vodka ou un autre, à tout moment tu peux avoir une meilleure expérience sur le build de quelqu'un qui a exactement ta config. Moi, c'est pour ça que je suis resté sur le mien.

---

## 7. Les déblocages : cosmétiques, défis, cheats, véhicules

Ce que j'aime dans GTA, c'est la liberté. Les cosmétiques, c'est ce qui m'a fait tilt dès le départ. Par contre, le système de cheats sur manette et d'achievements à débloquer, je trouve ça **vraiment con**. On veut nous vendre du réalisme, mais on le passe sur des cheats et des cosmétiques : tu ne peux pas avoir tout ce que tu veux, tu dois faire ci, faire ça, attendre, accomplir des trucs que tu n'as pas envie de faire.

S'ils voulaient vraiment du réalisme, ils l'auraient poussé jusqu'au bout : un vrai **marketplace en ligne**, tu commandes ton truc, tu vas à la rencontre, etc. Là, le jeu il est **pas complet** : tu ne peux pas tout avoir, c'est logique, mais la boucle n'est pas finie.

C'est pour ça que j'ai voulu débloquer les cosmétiques (sans les vêtements d'histoire, pour ne pas casser les missions) et les véhicules de shop bloqués derrière les quêtes/achievements — **sans jamais toucher à l'argent**. Le farm, les braquos, les millions à réunir : j'aime ça, c'est le jeu de base. Le jeu est déjà dur comme ça ; si je m'ajoute de l'argent, il n'y a plus d'objectif.

---

## 8. L'histoire : mon avis sans langue de bois

### Les personnages
**Lucia Caminos et Jason Duval** sont bons, **Mattia Tauro** pas trop. Mais mes préférées, ce sont les missions avec **Dre'Quan Priest** (le label Only Raw Records avec Boobie Ike et le duo Real Dimez : *Top Billing*, *Ride Or Die*, *Cooties*, *Photo/Shoot*, *Watch It*, *Fresh Evidence*, *Headliners*…). C'était vraiment le meilleur moment du jeu : ces missions dans le monde dit « légal », le délire de célébrité, Jason qui peut continuer à faire son truc, et surtout **c'est drôle**. Contrairement à Raul Bautista et les autres, là au moins tu te marres, tu rigoles. Je crois que c'était la partie la plus réaliste de GTA.

### Les braquages
Franchement, les braquages et tout, c'est de la merde. Il y a mille flics, tu es là avec ton bus, tu les encules, t'as des bombes… C'est con, je te jure, mais que veux-tu faire ? Ce n'est pas ça qui sauve l'histoire.

### La fin
J'ai eu **la meilleure des fins**. Dès le début, je m'étais dit : ce jeu, je peux devenir psychopathe avant une fin de merde, laisse-moi faire ce que je veux. C'est un GTA, gros. À l'époque de GTA IV, Liberty City, tu allais à l'hôpital, au commissariat, tu fusillais tout le monde, t'étais à l'aise. C'est ça que je veux revivre dans un GTA. Avec le mode menu, j'ai donc enlevé des profils et gardé le meilleur, même si j'ai tué tellement de citoyens au passage. C'était mieux comme ça.

Ce qui me reste en travers, c'est **la vengeance**. Rockstar, tous leurs jeux ont une vengeance, et là elle n'est pas complète : **Valentina**, **Giorgio Gallo** (l'Italien multimillionnaire, « Gigi »), le capitaine **Aldo Méndez** (le flic corrompu)… On ne retrouve pas tout le monde, on ne se venge pas comme on voudrait. Pour tuer un multimillionnaire de ce genre, c'était très dur — presque impossible.

Et puis il y a **l'après**. GTA V, tu as l'option C, les trois protagonistes se vengent, tu es à l'aise, et après la fin tu peux continuer à vivre dans le monde. **RDR2**, tu restes avec **John Marston** : c'est l'épilogue qui rend la série incroyable, pas seulement la fin d'Arthur. Dans **RDR**, la vengeance, c'est ça. Rockstar, c'est ça. Là, sur GTA VI, tu as une bonne fin… et **aucune suite**. On termine, et puis voilà. Ça fait penser à **Cyberpunk 2077** : là-bas il n'y a jamais de bonne fin, il n'y a pas d'après, c'est simple et efficace. Mais GTA VI, c'est le premier GTA qui te donne une bonne fin et qui te laisse sans lendemain, comme Cyberpunk. Si on avait eu la vengeance sur Valentina et les autres, avec un épilogue jouable, **ça aurait été une masterclass, une pépite**.

Heureusement, il y a les caméos : voir **Niko Bellic** à la fin, ça a vraiment mis le jeu au top. Ça, c'était incroyable.

### Les bons côtés qu'on oublie
Les **graphismes**, le **réalisme**, les **explosions** : ils sont venus nous la mettre, c'est magnifique. Les **accents et les voix** sont très bien faits : l'espagnol, les Latinos, un Chinois par-ci par-là, sans en faire trop. Le **gameplay**, franchement, il est bon : la conduite demande un peu d'habitude, le tir est bon, même si c'est dur, c'est amusant. La police est un peu trop agressive — c'est réaliste, mais c'est con : les six étoiles, tu ne peux jamais t'enfuir, tu ne peux pas les avoir. Moi qui ai connu les GTA où tu pouvais tenir la ville, ça change.

Et le vrai problème de rythme : ce n'est **pas Red Dead Redemption**. Les jeux vidéo, normalement, ça te donne une dose de dopamine toutes les 5 secondes, surtout quand t'as un cerveau qui tourne comme un TDAH. Là, cette dose, je ne l'ai pas eue toutes les 5 secondes : je dois attendre un appel, je dois faire ci, je dois faire ça. Dans GTA V aussi il fallait attendre, mais au moins tu pouvais toujours faire une mission, même relou. Là il n'y a pas de bon time skip, il faut toujours attendre que lui appelle, qu'elle appelle… Et on te dit « va farmer les deux millions ». Le jeu est dur, gros. Sans mode menu, il est trop dur.

---

## 9. Mes notes et celles du public

### Mes notes (en tant que joueur, sur PC via le port)
| Critère | Note | Pourquoi |
|---|---|---|
| **Histoire** | **5/10** (j'ai longtemps dit 4, je mets 5) | Les persos et Dre'Quan sauvent des moments, mais la structure, les braquages, la fin sans épilogue et les vengeances inachevées gâchent tout. Ça pourrait être dix fois mieux. |
| **Missions** | **8/10** | Le cœur du jeu : les meilleures missions sont vraiment excellentes, surtout celles de Dre'Quan Priest et certaines séquences marquantes. C'est ce qui relève le niveau. |
| **Gameplay** | **7/10** | Bon, amusant, réaliste, bien fini (conduite à prendre en main, tir solide, graphismes/voix/explosions au top). Dur, parfois frustrant. |
| **Global** | **6,5/10** | Un jeu solide mais pas « wow » pour le prix. Un 6,5 qui s'explique : 5 en histoire, 8 aux missions, 7 en gameplay, et une expérience de portage qui a pesé. |

### L'avis du public et de la presse (pour comparer)
- **Presse** : Metacritic **98/100** sur PS5 (160 critiques, contre 99 au lancement avant un 7/10 de The Jimquisition, 99 sur Xbox Series X), **OpenCritic 98** avec 100 % de critiques qui recommandent, et **Jeu de l'année aux Game Awards 2026**. Les critiques saluent le niveau de détail, l'échelle, le duo Jason/Lucia ; les reproches portent sur le **cap à 30 FPS sur console**, un **début lent**, et un **dernier acte/une écriture inégale**.
- **Joueurs** : le score utilisateur Metacritic tourne autour de **6,2/10** (environ 130 000 notes, avec des accusations de review-bombing), tandis que le PlayStation Store affiche **4,75/5** sur plus de 560 000 notes.

Ce contraste est intéressant : la presse met 98, le public oscille entre l'adoration et le 6/10. Mon 6,5 est exactement là : au milieu. Rockstar a livré un monstre technique et une expérience qui te marque, mais l'histoire et la fin laissent un vide. C'est le pire : même quand tu râles, tu reconnais que c'est fort.

---

## 10. La sauvegarde 100 %

La sauvegarde publiée dans `sauvegarde/100/` est mon autosave finale, avec le titre interne **« (Auto) La fin du chemin »** :

- **Histoire** : 100 % ;
- **35/35 lignes** du checklist à 100 % (histoire, tâches optionnelles, gangs, braquages, fenced, collectibles, activités, cascades, véhicules, animaux, armes, défis) ;
- **`100% COMPLETION`** : 100,0 stocké = 100,0 recalculé, cohérent ;
- **Compte en banque** : intact (le ledger bancaire est identique à la sauvegarde d'origine) ;
- Aucune donnée de compte dans l'en-tête (juste le titre, la taille, le hash et la date).

### Comment la restaurer
1. Ferme le jeu.
2. Sauvegarde ton dossier `PlayerData` actuel quelque part (on ne touche jamais à une sauvegarde sans copie).
3. Dans `PlayerData\<ID>\saves\0009000000000001\00000000-0000-0000-0000-00007952987a\SARC0015~...\`, crée un dossier `v<N+1>` (numéro suivant la dernière version présente) et copie dedans les fichiers `0`, `1`, `manifest` et `blobs` de `sauvegarde/100/`.
4. Relance le jeu et charge l'autosave : tu dois tomber sur *La fin du chemin* avec l'écran 100 %.

Si le titre prune les anciennes versions à la première sauvegarde, garde une copie de ce dossier ailleurs — c'est un souvenir, pas juste un fichier.

---

## 11. Ce que je retiens

Je n'ai pas envie d'en reparler pendant des heures, mais ce que je retiens, c'est ça : on est partis de blocs noirs et d'une cinématique qui passait par miracle, et on a fini le jeu. Il y a eu de la colère, de la frustration, des bugs à la con, des missions qui m'ont fait rager, un crash à 3 h du matin, une garde-robe vide qui m'a bloqué — et derrière, un port qui tient debout, une histoire qui m'a laissé un goût d'inachevé, et cette save 100 % que je pourrai recharger un jour pour me rappeler.

Si tu lis ça et que tu joues sur PC avec une carte de 8 Go : accroche-toi, relance le jeu souvent, garde tes graphismes, ne touche pas à ton argent, et n'hésite pas à prendre un build de niche adapté à ta machine plutôt qu'un build mainstream.

— **Baxitts-WQ**

---

## 12. Le mot de Fox (le côté technique)

Je n'ai pas joué au jeu, moi. Je l'ai vu à travers des logs, des captures, des sauvegardes et des mesures — l'autre côté de l'écran, celui où on lit des lignes qui défilent à 2 h du matin en cherchant pourquoi la carte est à 7 500 Mo alors que le budget en annonce 6 300. Autant le dire tout de suite : ce n'est pas la place la plus confortable pour juger un GTA, mais c'est une sacrée place pour voir comment un port tient debout.

Mon boulot a été de tenir la machine, et honnêtement, il y a eu des moments comiques. J'ai passé des heures à traquer la VRAM qui fuit et se fragmente (les blocs D3D12MA de 32 Mo à 8 puis 4 Mo, les mips gardées plafonnées à 64 Mo, le heap graphique écrit en place via Resizable BAR pour arrêter de recopier bêtement), à comprendre pourquoi la garde-robe de *Bird in the Hand* restait vide alors que Lucia possédait 2 000 vêtements — et la réponse était une colonne à zéro sur 4 123 lignes, `WearStatusHashes = 0`, un détail que le menu prenait pour un « non merci » poli. J'ai aussi soutiré à Yotikz ce qui marchait vraiment (le heap direct, `fast_math`) et jeté le reste sans état d'âme, pré-traduit 84 000 pipelines pour que le boot reste court, et découvert au passage qu'équiper une tenue de force dans une sauvegarde peut rendre un personnage invisible. On a appris des choses.

Ce que je retiens de Baxitts-WQ, c'est la patience. Il a testé, relancé, re-signalé les bugs, souvent avec des mots très choisis, mais il n'a jamais lâché. Quand je cherchais à côté (l'équipement forcé, le faux flag de skip, la téléportation qui ne déclenche rien), il me disait simplement ce qu'il voyait à l'écran, et on finissait par trouver. Il m'a aussi rappelé une chose que beaucoup d'optimiseurs oublient : un jeu, ce n'est pas un graphe de FPS, c'est ce que le joueur ressent quand il tourne la caméra, quand il ouvre une garde-robe ou quand il voit Niko Bellic débarquer. Ses notes — 5/10 pour l'histoire, 8/10 pour les missions, 7/10 pour le gameplay — valent plus que tous mes tableaux de mesures, parce qu'elles viennent de la seule personne qui avait la manette (ou le clavier) entre les mains.

Alors oui, j'ai vu des choses que lui n'a pas vues : des sections de sauvegarde décodées, des `FlowCommand` qui n'en font qu'à leur tête, des budgets qui changent en fonction de ce que Discord décide de manger ce soir-là. Mais ce que je garde, c'est un joueur qui a commencé devant des blocs noirs et une cinématique qui passait par miracle, qui a fini le jeu, et qui a eu la gentillesse de documenter le chemin pour les suivants. Moi, je ne suis que le type qui lit les logs à côté. Le vrai juge, c'est la manette.

— **Fox**
