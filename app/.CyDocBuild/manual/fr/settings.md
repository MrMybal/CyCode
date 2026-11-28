---
id: settings
title: Personnaliser l’espace de travail
description: Réglez la langue, le thème, la taille du texte et la restauration de session.
section: Applications hôtes
order: 30
parent: host-workflows
sourceRevision: 4
---

```callout
{"type": "note", "title": "Contexte applicatif", "body": "Ce guide décrit l’interface de l’application hôte, pas une fenêtre intégrée à CyCodeCore. [Choisissez l’application hôte](doc:host-workflows#choose) avant de suivre ses menus et raccourcis."}
```


## Apparence {#appearance}

Ouvrez les options pour choisir le français ou l’anglais, un thème et la taille du texte de l’éditeur. Graphite est l’apparence propre à l’application ; d’autres thèmes CyUI sont disponibles. Agrandissez le texte selon votre écran plutôt que de modifier l’indentation du code.


CyCode embarque les polices d’interface Roboto, JetBrains Mono et une petite police d’icônes de contrôle pour les systèmes sans les polices Windows. Aucune police n’est téléchargée au démarrage. Ces ressources suivent les réglages existants de taille du texte et de DPI. Leur répertoire ne garantit pas une prise en charge complète des caractères CJK, des emoji ou des écritures complexes.

## Fenêtres et sessions {#windows}

Faites glisser un panneau ou un onglet d’éditeur hors de son emplacement pour créer une fenêtre native distincte. Déplacez-la sur un autre écran ou ancrez-la à nouveau. Le menu Fichier propose une nouvelle fenêtre d’application ; des instances indépendantes peuvent ouvrir des projets différents.

L’option de restauration de la dernière session contrôle la réouverture des onglets et de la disposition. La session conserve les positions de l’éditeur, les retours visuels à la ligne, les blocs repliés, les réglages d’images et les panneaux. Elle ne restaure ni les processus de terminal, ni les débogages actifs, ni l’historique Undo complet. Les textes non enregistrés passent séparément par la [récupération](doc:recovery#recover).
