---
id: mcp
title: Choisir une connexion MCP
description: Choisir stdio, HTTP local ou un service natif existant.
section: Parcours du Core
order: 260
parent: core-agents
sourceRevision: 9
kind: guide
previous: core-agents#connect
next: native-automation#connect
---

## Se connecter {#connection}

Un client stdio lance le `cycode_cli --sdk … mcp` installé pour un projet existant.
Un client HTTP rejoint la vraie URL locale `/mcp` d’un service lancé. Free est le
défaut ; Protégé/Jeton seul exigent le jeton correspondant. L’annonce publique
`/.well-known/cymcp` indique chemin et besoin de jeton sans révéler accès secrets
ou outils. Voir [connexion et découverte natives](doc:native-automation#connect).

Utilisez [le Manager](doc:core-manager#agents) pour les configurations Windows
examinées ou [le guide des agents](doc:core-agents#configuration) pour les alternatives
natives. Confiance et chargement du client sont distincts de l’écriture de sa configuration.

## Opérations et résultats {#operations}

La passerelle compacte expose cinq outils de découverte/ressources. Découvrez et
décrivez une opération canonique, puis appelez-la avec `cy_tools_call`. Les arguments
sont validés ; les grands résultats peuvent être fragmentés et les modifications
nécessiter un suivi de job. Lisez le vrai résultat/job, pas seulement le succès du
transport. [La référence publique](doc:api-links#contract) contient tous les schémas.
Les anciens modes de catalogue/enveloppe restent décrits dans
[l’automatisation native](doc:native-automation#operations).

## Core partagé sans interface {#headless}

Une connexion native/HTTP attachée partage documents courants, révisions et
Undo/Redo de l’Engine existant. Un autre processus est un autre responsable.
Terminer une tâche MCP n’enregistre ni n’abandonne les tampons d’un éditeur hôte.
Le Core n’ajoute ni chat ni modèle de langage ; l’assistant appartient au client.
Voir [les responsabilités natives](doc:native-core#ownership).
