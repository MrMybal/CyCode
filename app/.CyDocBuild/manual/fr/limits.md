---
id: limits
title: Capacités et limites
description: Distinguer services natifs, outils externes, interfaces hôtes et couverture sémantique.
section: Premiers pas
order: 50
parent: overview
sourceRevision: 4
kind: guide
previous: overview
next: troubleshooting#start
---

## Périmètre {#limits}

Le Core fournit documents natifs, index, transactions protégées et services de
projet. Serveurs de langage, adaptateurs DAP et outils VCS déterminent les opérations
configurées réellement disponibles. Lier ou annoncer un service n’installe pas son
backend. Ni parité complète Rider/CLion/Visual Studio ni sémantique exhaustive
Unreal ne sont établies. Assets Blueprint, configurations inactives et noms créés
par macros demandent une interprétation propre supportée.

Tampons ordinaires de documents/LSP et stockage UTF-8 paginé natif sont des profils
distincts. L’enregistrement paginé publie tout le document possédé, pas le fragment
visible. Un composant de stockage ne fournit pas implicitement une surcouche LSP
ou un adaptateur d’éditeur virtuel achevé. Les plugins natifs exécutent du code de
confiance ; une isolation générale n’est pas fournie. Compilation de shaders et
prévisualisation GPU sont distinctes ; les panneaux tests/débogage d’un hôte ne
prouvent pas chaque framework ou parcours distant.

Service prêt, initialisation du backend, diagnostics actuels et couverture globale
restent distincts. Les checkpoints restaurés sont historiques jusqu’à réanalyse.
Voir [la progression](doc:analysis-progress#persistence) et [les responsabilités natives](doc:native-core#ownership).
Windows x64 et un périmètre Ubuntu 24.04 x64 disposent de vérifications locales.
Autres distributions, anciennes ABI runtime, macOS et ARM64 restent à valider.
Le Manager graphique reste réservé à Windows.

## Anglais et français {#translations}

Les deux éditions possèdent les mêmes pages et ancres explicites. Identifiants
API, mots-clés et noms de fichiers conservent leur écriture littérale. Le sélecteur
de langue conserve le sujet ; il est distinct des langages source du projet.

## Périmètre du lecteur {#reader}

Le dossier généré complet s’ouvre hors ligne sans serveur. La recherche reste
locale au manuel. Images et schémas statiques s’agrandissent dans la fenêtre ;
Échap les ferme. Le stockage du navigateur gouverne notes et positions de lecture.
Aucun graphe dynamique, vidéo, moteur 3D ou service en ligne n’est requis ici.
Les liens externes nécessitent une connexion.
