---
id: native-core
title: Intégrer le Core natif
description: Choisir les composants natifs et conserver un seul responsable des documents et services.
section: Parcours du Core
order: 1
sourceRevision: 21
kind: guide
previous: native-automation#connect
next: analysis-progress#scope
---

## Choisir une distribution {#current-status}

Le contrat du moteur natif est 0.2.3 ; les versions des paquets autonomes sont
distinctes. Voir [l’installation](doc:core-installation#distribution) pour un paquet
complet et [CLI/MCP](doc:native-automation#connect) pour un client sans interface.
Un processus installé ne change de version qu’après reconnexion de son client.

## Stockage paginé facultatif {#paged-text}

`CyCode::PagedText` fournit pièces immuables, adressage épars par ligne/UTF-16 et
publication en flux. Incluez `cycode/paged/LargeText.h`. Il compile avec Files,
JSON et le calcul d’empreintes, sans Engine, service de langage ni UI.
Il fournit le stockage, pas un éditeur graphique ni une surcouche LSP. Les
adaptateurs Reader/IDE gardent leur vue, révisions, Undo et interactions de sauvegarde.
Voir [la responsabilité des grands textes](doc:large-projects#storage).

## Conserver un seul responsable des services {#ownership}

Le Core possède documents natifs, révisions, index du projet, validation,
transactions et Undo/Redo. CyCodeIDE possède son UI ; CyCodeReader utilise
TextSession/TextBridge sans lancer l’analyse de projet. Les profils de plugins
projet et texte sont distincts.

Un hôte de projet peut lire `cycode::Bridge::serviceStatus()` depuis
`cycode/Bridge.h` (`CyCode::Core`). Un hôte texte peut lire
`cycode::text::SessionBridge::serviceStatus()` depuis `cycode/text/SessionBridge.h`
(`CyCode::TextBridge`). Gardez le bridge vivant pendant les appels. Ces accesseurs
lisent le service existant sans créer un autre Engine, socket ou worker.

```diagram
{"type":"flow","title":"Un responsable natif unique","description":"Applications et automatisation partagent les services natifs de documents et de projet sans modèle d’éditeur indépendant.","nodes":[{"id":"host","label":"Application ou client MCP","x":0,"y":0},{"id":"core","label":"Core natif responsable","x":300,"y":0},{"id":"tools","label":"Outils configurés et fichiers du projet","x":600,"y":0}],"edges":[{"from":"host","to":"core","label":"Appels validés"},{"from":"core","to":"tools","label":"Contexte réel"}]}
```

## Compiler sans interface graphique {#build}

```sh
python app/scripts/fetch_dependencies.py --core-only
cmake -S . -B runtime/core -DBUILD_TESTING=OFF
cmake --build runtime/core --config Release --target cycode_cli
```

Le Core demande C++20 et ses dépendances verrouillées, sans Reader, SDL, ImGui,
CyUI, OpenGL ni Tree-sitter. Utilisez `CyCode::Core` pour un Engine de projet.
Un hôte plus petit choisit Documents, TextSession, TextBridge, Process, Transport,
Protocol, Files ou Snippets via `CYCODE_COMPONENTS` ; les dépendances sont résolues
automatiquement. Source API 1 est un contrat source, pas une ABI C++ binaire stable.
Les compilations de production ordinaires ne lancent ni applications ni tests natifs.

## Contrat du service persistant {#contract}

```text
cycode_cli --disable-plugins "<projet>" --stdio
```

Le transport natif `cycode-core/1` reçoit un objet par ligne avec `id`, `method`
et un objet `params`. Les réponses conservent l’ID et retournent résultat ou erreur
structurée. Exemple pour un fichier existant dans cet espace de travail :

```json
{"id":"read-1","method":"documents.read","params":{"path":"Source/main.cpp"}}
```

Gardez un Engine entre les requêtes et attendez la fin des appelants avant sa
destruction. L’adaptateur SDK natif expose le même responsable par
[CyMCPSDK CLI/MCP](doc:native-automation#connect). Jobs, ressources, politiques et
identités ne constituent pas un autre modèle de documents. Les descripteurs
privés de transport natif sont des accès : conservez leurs droits et ne les publiez pas.

## Interpréter l’état du service {#validation}

Service prêt, backend installé, initialisation compilateur, observations du fichier
courant et couverture sémantique du projet sont distincts. Lisez capacités et
erreurs rapportées ; un inventaire de fichiers n’est pas un certificat compilateur.
Vérifiez une vraie lecture et la fonction souhaitée dans le contexte choisi.
Voir [le dépannage](doc:troubleshooting#start).

## Continuer sur un gros projet {#large-projects}

Utilisez tôt la recherche indexée, puis préparez seulement le contexte compilateur
nécessaire. Le parcours de base de compilation se fait par lots et peut conserver
ses métadonnées pour redémarrer. L’UI ou l’agent peut travailler avant la fin d’un
passage complet. Gardez explicites erreurs, inconnus et historiques ; voir
[la progression persistante](doc:analysis-progress#persistence).

## Exécutable manquant ou alerte antivirus {#antivirus}

Un exécutable supprimé laisse un paquet incomplet. Conservez version du paquet,
détection exacte et chemin concerné, cessez d’utiliser la copie endommagée et
obtenez un paquet complet examiné par son canal normal de distribution. Un
manifeste signé vérifie éditeur et contenu ; il n’est ni une signature Windows
Authenticode ni une garantie antivirus. Voir [le dépannage d’installation](doc:troubleshooting#installation).

## Limites de l’intégration {#limits}

Les fonctions langage/débogage/VCS dépendantes d’un backend nécessitent de vrais
outils et le contexte du projet. Lier le profil texte autonome ne lui donne pas
de sémantique de projet. Les parcours graphiques, toutes les configurations Unreal
et les plateformes hors du périmètre documenté restent des sujets distincts.
Voir [les limites](doc:limits#limits).
