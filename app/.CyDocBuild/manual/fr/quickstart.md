---
id: quickstart
title: Rechercher dans un premier projet
description: Lancer une recherche indexée en lecture seule et comprendre le résultat.
section: Premiers pas
order: 10
parent: overview
sourceRevision: 3
kind: guide
previous: core-installation#distribution
next: core-agents#connect
---

## Rechercher dans un projet existant {#first-work}

**Objectif :** trouver un nom connu grâce à l’index du Core. Il faut un paquet Core
complet et un petit projet existant. Ce tutoriel ne modifie aucune source du projet.
Depuis le dossier d’installation, utilisez `./cycode_cli` sous Linux et
`.\cycode_cli.exe` dans PowerShell sous Windows.

```steps
{"items":[{"title":"Vérifier l’exécutable","body":"Lancez `cycode_cli --version` avec son chemin complet ou l’écriture propre à votre plateforme indiquée ci-dessus.","result":"Le moteur natif affiche sa version. La version historique de son contrat est indépendante de celles du paquet et de la documentation.","troubleshooting":"Si la commande manque, restaurez le paquet complet. Voir [les problèmes d’installation](doc:troubleshooting#installation)."},{"title":"Choisir un projet et une requête","body":"Choisissez la racine d’un projet existant et créez `query.json` dans un dossier de travail distinct. Reprenez le JSON ci-dessous avec un nom présent dans ce projet.","result":"La requête possède une valeur `query` littérale et choisit `engine: index`.","troubleshooting":"La racine du projet est un dossier existant, pas le fichier de requête ni un dossier de compilation généré."},{"title":"Lancer la recherche","body":"Exécutez la commande ci-dessous en remplaçant chaque chemin entre chevrons par un vrai chemin.","result":"La CLI retourne un JSON avec les correspondances et l’état de l’index. La première requête peut préparer l’index.","troubleshooting":"En cas d’erreur d’index ou de service, examinez le code retourné et consultez [le dépannage de l’index](doc:troubleshooting#index). Une requête en échec ne signifie pas zéro résultat."}]}
```

```json
{"query":"answer","engine":"index","waitMs":20000}
```

```text
cycode_cli --sdk --workspace "<racine-du-projet>" --data-dir "<dossier-etat-prive>" invoke search_text --params-file "<dossier-de-travail>/query.json"
```

Le dossier d’état contient les jobs SDK et l’état privé. Il est distinct de la
requête et des sources du projet. clangd n’est pas requis pour cette recherche
textuelle. Un nom absent peut légitimement donner zéro correspondance ; l’état
de l’index et de la requête doit néanmoins indiquer une réussite.

Poursuivez avec [la connexion d’un client IA](doc:core-agents#connect) ou [CLI/MCP natif](doc:native-automation#connect).
Pour un arbre de projet graphique, utilisez [les guides des applications hôtes](doc:host-workflows#choose).

## Terminer la session {#close}

Une commande CLI ponctuelle se termine après sa réponse. Un service persistant
reste sous la responsabilité de son appelant ; fermez ou rechargez ce client pour
le terminer normalement. Tampons partagés, Undo des transactions et enregistrement
sont des actions distinctes. Fermer un client ne signifie pas que les documents
non enregistrés d’un éditeur sont sauvegardés ou abandonnés.
