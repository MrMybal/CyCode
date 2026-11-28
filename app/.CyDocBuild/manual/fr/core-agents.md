---
id: core-agents
title: Connecter et utiliser un client IA
description: Configurer un projet, choisir les accès et comprendre les résultats indexés/sémantiques.
section: Parcours du Core
parent: overview
order: 15
sourceRevision: 10
kind: guide
previous: quickstart#first-work
next: native-automation#connect
---

## Connecter un client {#connect}

Le client fournit son assistant ; le Core fournit les outils natifs. Le Core n’a
ni chat ni fournisseur de modèles. Un **skill** donne des consignes au client ;
une **connexion MCP** démarre ou rejoint les vrais outils. Installer l’un ne
prouve pas que l’autre est actif.

Sous Windows, utilisez [Manager → Agents et skills](doc:core-manager#agents) :
choisissez client, portée et projet existant, examinez le profil d’accès,
prévisualisez puis appliquez. Rechargez le client et examinez sa connexion MCP
chargée. Le dossier du projet définit l’espace de travail, pas un accès à tout le disque.

### Configuration native {#configuration}

Un client compatible avec le MCP stdio local peut lancer l’exécutable natif installé :

```text
cycode_cli --sdk --workspace "<projet-existant>" --connection-state "<racine-etat-privee>" --disable-plugins mcp
```

Utilisez le vrai chemin de l’exécutable et une racine d’état privée accessible en
écriture. Le MCP natif ne nécessite pas de serveur Python. Sous Linux, enregistrez
un projet Codex avec `python3 -B app/scripts/install_core_agents.py --home
<dossier-Core> --workspace <projet> --skill-home <skills-du-client> --enable` ;
utilisez le helper installé, pas une seconde copie du modèle d’éditeur. Les profils
multiclients examinés du Manager restent réservés à Windows. Conservez les règles
de confiance du client et ses configurations existantes.

**Free** est le profil local par défaut : opérations enregistrées sans jeton ni
confirmation SDK supplémentaire. **Local contrôlé**, **Jeton seul** et **Protégé**
restent disponibles. Les choix enregistrés explicitement survivent aux mises à
jour. Examinez [les profils d’accès](doc:native-automation#access-profiles).

## Trouver une opération {#methods}

Le mode compact annonce cinq outils passerelles, pas des centaines de descriptions complètes :

| Outil | Utilité |
| --- | --- |
| `cy_tools_search` | Trouver une opération par tâche/nom. |
| `cy_tools_describe` | Obtenir le schéma de l’opération choisie. |
| `cy_tools_call` | Appeler son nom canonique avec des arguments validés. |
| `cy_resources_read` | Lire une ressource ou un fragment retourné. |
| `cy_resources_grep` | Chercher dans les instantanés de ressources enregistrées, pas les fichiers du projet. |

Les 257 opérations canoniques restent découvrables. Service, projet et profil
choisis déterminent si l’appel peut s’exécuter. Les catalogues complets/historiques
restent des choix de compatibilité ; [l’automatisation native](doc:native-automation#operations)
explique leurs enveloppes différentes. La [référence publique](doc:api-links#contract)
contient paramètres complets, résultats et opérations associées.

## Rechercher avec l’index du projet {#index}

Utilisez `search_text` avec `engine: index` pour le texte du projet. Le Core possède
l’index persistant ; ce n’est pas un scan de dossiers par le SDK. Par exemple,
voici l’objet d’arguments transmis à `cy_tools_call` :

```json
{"name":"search_text","arguments":{"query":"answer","engine":"index","waitMs":20000}}
```

Examinez état/erreurs de l’index, puis utilisez `index_read` ou les opérations de
documents pour le contenu nécessaire. `workspace_files` est paginé : conservez
génération/révision émises, suivez `nextOffset` et recommencez si l’instantané
change. Troncature, indexation initiale ou lignes absentes après un échec ne
prouvent pas la complétude. Voir [le tutoriel CLI](doc:quickstart#first-work).

## Comprendre les résultats des jobs {#jobs}

Une modification soumise peut retourner un job émis plutôt que son résultat métier
final. Utilisez `core_job_get/list/cancel` pour le job de cette connexion. Examinez
état terminal, erreurs et codes de sortie des processus externes. Après redémarrage,
les actions en attente/en cours sont interrompues, sans rejeu silencieux. Après une
réponse perdue, examinez le job avant de soumettre à nouveau une modification.

Les grands résultats peuvent utiliser des ressources/fragments privés expirables.
Lisez tous les fragments nécessaires ; l’expiration ne relance pas l’action.
Les fichiers du projet sont des références persistantes, pas des imports de tâche
jetables. Terminer une tâche SDK n’enregistre ni n’abandonne les tampons d’un éditeur.
[Le traitement des résultats](doc:native-automation#results) décrit ces contrats.

## Préparer la navigation par compilateur {#analysis}

Index textuel, disponibilité du serveur et préparation sémantique sont distincts.
Examinez `service_status` et `language_status` ; configurez clangd installé avec
les vraies commandes de compilation et en-têtes générés avant d’interpréter le C++.
Lisez document courant et révision avant définitions, références ou actions.
Utilisez les coordonnées documentées, généralement ligne/caractère UTF-16 à base
zéro pour la navigation LSP.

Pour les gros projets, inventoriez la base de compilation active, préparez des lots
et paginez `analysis_results`. Un checkpoint restauré conserve le parcours, pas une
preuve compilateur actuelle. Observations historiques, inconnues et erreurs restent
explicites. Voir [la progression persistante](doc:analysis-progress#persistence) et
[le texte paginé](doc:large-projects#agents). Un parcours terminé ne certifie pas
toutes les configurations Unreal, les noms générés par macros ou les assets Blueprint.

## Examiner un refactoring {#refactor}

1. Lisez texte courant et révision ; demandez le renommage/l’action au compilateur.
2. Examinez tous les fichiers, annotations et couverture du plan émis.
3. Appliquez ce plan avec les confirmations d’annotations requises ; un périmètre modifié fait rejeter l’ensemble.
4. Examinez le résultat de transaction. Apply change les tampons, pas les fichiers enregistrés.
5. Utilisez Undo tant que révisions/références disque correspondent ; enregistrez explicitement si souhaité.

Une couverture sémantique partielle ne garantit pas un renommage complet.
Opérations de fichiers non supportées et identités compilateur ambiguës sont refusées.
Voir [les transformations C++](doc:core-quality#refactoring).

## Résoudre une erreur {#errors}

`RevisionConflict` demande une nouvelle lecture et un nouveau plan.
`BackendUnavailable` demande de réparer l’outil ou sa configuration réelle.
`Cancelled` correspond à l’annulation du propriétaire ; `DeadlineExceeded` à une
tentative expirée. Une erreur de capacité exige un périmètre supporté adapté,
pas l’acceptation de données incomplètes comme une réussite.
[Le dépannage par symptôme](doc:troubleshooting#start) relie ces cas aux vérifications
et résultats attendus.

## Historique natif partagé {#history}

`changes_history_status` et `changes_history_prepare` exposent l’Undo/Redo
multipas protégé, local au même Engine. Examinez puis appliquez le replay émis
avec identités/révisions courantes et tête d’historique actuelle. Les reçus de
commit aident à réconcilier une réponse perdue ; ce ne sont ni une récupération
durable ni l’historique VCS. Voir [la responsabilité de l’historique](doc:large-projects#history).
