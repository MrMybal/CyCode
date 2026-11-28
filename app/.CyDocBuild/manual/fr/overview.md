---
id: overview
title: CyCodeCore
description: Comprendre le Core natif, l’installer et choisir une première tâche.
section: Premiers pas
order: 0
sourceRevision: 5
kind: guide
previous:
next: core-installation#distribution
---

CyCodeCore est le moteur de code natif partagé par les applications et clients IA.
Il lit et indexe les fichiers d’un projet, raccorde de vrais outils de langage,
compilation et débogage, puis prépare des modifications de documents protégées.
Il fournit une CLI et un service MCP, sans fenêtre d’IDE, chat ni modèle de langage.

## Commencer ici {#getting-started}

- **Première utilisation :** [installer le Core](doc:core-installation#distribution), puis [rechercher dans un petit projet](doc:quickstart#first-work).
- **Raccorder un client IA :** [configurer un projet existant](doc:core-agents#connect), choisir son profil d’accès et recharger le client.
- **Utiliser les API natives :** suivre [CLI/MCP](doc:native-automation#connect) et la [référence publique des opérations](doc:api-links#contract).
- **Utiliser une fenêtre d’éditeur :** consulter [CyCodeIDE et CyCodeReader](doc:host-workflows#choose). Leurs guides d’interface restent dans une branche distincte de ce manuel.

## Plateformes et outils {#platforms}

Le Core utilise C++20, sans dépendre de CyUI, SDL, OpenGL ni d’un modèle GPU. Le
paquet Windows inclut son runtime et le Manager. Linux x64 possède un Core natif
et un installateur `.run` ; le Manager graphique reste réservé à Windows. La
validation Linux actuelle porte sur Ubuntu 24.04 x64, pas toutes les distributions.
La livraison macOS/ARM64 reste en dehors de ce périmètre.

La navigation C++ par compilateur nécessite clangd et de vraies commandes de
compilation. Compilateurs, adaptateurs de débogage et clients de contrôle de versions
sont des outils distincts. La recherche textuelle indexée peut fonctionner avant
que l’analyse sémantique soit prête. Voir [capacités et limites](doc:limits#limits).

## Licence {#licensing}

CyCodeCore est sous GPL-3.0-only. Les bibliothèques incluses gardent leurs licences ;
voir [les licences](doc:licences#licence). Un exécutable local non signé et un
manifeste de mise à jour signé désignent deux propriétés différentes d’une distribution.

## Choisir un parcours {#task-guides}

- [Comprendre les composants](doc:tour#interface).
- [Rechercher, préparer l’analyse et examiner une modification](doc:core-agents#index).
- [Reprendre le parcours d’un gros projet](doc:analysis-progress#persistence).
- [Lire de grands textes et gérer les transactions](doc:large-projects#storage).
- [Installer une dépendance ou reconnecter un client](doc:core-manager#dependencies).
- [Résoudre un problème précis](doc:troubleshooting#start).
- [Utiliser navigation, recherche et notes du lecteur](doc:reader#navigate).
