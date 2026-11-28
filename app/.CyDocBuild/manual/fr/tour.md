---
id: tour
title: Se repérer dans les composants
description: Suivre une requête du client vers le Core natif et les outils du projet.
section: Premiers pas
order: 20
parent: overview
sourceRevision: 4
kind: guide
previous: overview#getting-started
next: quickstart#first-work
---

## Plan des composants {#interface}

Il s’agit d’un schéma explicatif, pas d’une capture d’écran. La CLI, un client MCP
et une application intégratrice accèdent aux services natifs. Le Core possède les
révisions des documents, l’index et les transactions protégées ; les outils externes
fournissent les services de compilation et de débogage.

```image
{"id":"interface-image","src":"assets/interface-fr.svg","alt":"Les clients accèdent au Core natif qui possède les documents et l’index et appelle les outils installés","controls":"minimal"}
```

```gallery
{"id":"interface-gallery","controls":"minimal","items":[{"type":"image","src":"assets/interface-fr.svg","alt":"Plan des composants du Core natif","description":"Repérer les clients, les services natifs de documents/index et les outils externes."},{"type":"image","src":"assets/app-logo.png","alt":"Logo CyCodeCore","description":"Le logo de l’application."}]}
```

CyCodeIDE possède son éditeur et ses panneaux. CyCodeReader utilise le profil de
texte autonome ; son intégration ne lance pas d’analyse de projet. Le Core ne
contient ni éditeur de bureau, ni chat, ni modèle d’inférence local. Voir [les parcours des applications hôtes](doc:host-workflows#choose).

## Aide et navigation {#help-flow}

Ouvrez directement `app/Documentation/Documentation.html` dans l’installation.
Les raccourcis d’aide appartiennent à l’hôte : dans CyCodeIDE, Ctrl+F1 ouvre le
manuel et Maj+F1 le sujet contextuel. F1 dépend du profil clavier de cet hôte.

L’arbre latéral et le fil d’Ariane permettent de se repérer. **Précédent/Suivant**
suit le parcours d’apprentissage des pages d’introduction. Ctrl+K recherche textes,
code et opérations API. Le changement anglais/français conserve page et section
explicite. [Les contrôles du lecteur](doc:reader#navigate) décrivent aussi les notes
et l’agrandissement des schémas.
