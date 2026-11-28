---
id: reader
title: Utiliser le lecteur hors ligne
description: Parcourir les sujets, chercher une section, agrandir les schémas et garder des notes.
section: Premiers pas
parent: overview
order: 30
sourceRevision: 2
kind: guide
previous: overview
next: troubleshooting#reader
---

## Ouvrir le lecteur local {#open}

Ouvrez directement `app/Documentation/Documentation.html` installé avec une URL
locale `file://`. Gardez son `DocData/` complet à côté. La lecture ne demande ni
serveur, CDN, Node ni Internet ; les liens externes de dépôts/licences nécessitent
une connexion. Menus et raccourcis d’aide appartiennent à l’application hôte.
La CLI du Core n’ouvre pas de fenêtre d’IDE. Si des fichiers manquent, restaurez
l’export complet plutôt que d’ouvrir ses sources Markdown à la place.

## Naviguer et conserver sa position {#navigate}

Dépliez les sujets dans l’arbre et utilisez le fil d’Ariane au-dessus de l’article
pour revenir au vrai parent. **Précédent/Suivant** suit le parcours d’apprentissage
d’introduction, pas nécessairement l’ordre global des pages. Survol/focus révèle
les titres et descriptions complets. Changer anglais/français conserve page et ancre.

Cherchez dans l’en-tête ou avec Ctrl+K. Les résultats couvrent textes, code et
opérations API. Les filtres contenu/langue réduisent la recherche ; effacez-les
pour l’élargir. Un résultat peut ouvrir directement la section correspondante.
La recherche locale tolère accents et petites fautes ; elle ne cherche pas dans
les fichiers de votre projet.

**Mon espace** contient favoris et notes. Données et positions de lecture dépendent
du stockage du navigateur pour les origines fichier. Si le stockage est indisponible,
gardez la session ouverte et utilisez **Exporter les favoris et notes** pour une
copie ; aucune commande d’import n’est fournie. Le lecteur possède six thèmes sans
hériter automatiquement du thème/DPI de l’hôte.

## Images, galeries et schémas {#media}

Les contrôles d’images apparaissent au survol/focus et restent accessibles en
tactile. L’agrandissement reste dans la fenêtre ; Échap le réduit. Une galerie
monte l’image choisie. Les schémas statiques proposent un bouton d’agrandissement
et une alternative textuelle dépliable des éléments/relations. Fermer rend le
focus au contrôle initial. Le [plan des composants](doc:tour#interface?media=interface-image)
est une illustration, pas une capture. Le manuel utilise seulement image/gallery,
sans vidéo, contrôle de trames GIF, maillage/Three.js ni moteur de graphe interactif.
