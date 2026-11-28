---
id: updates
title: Mettre à jour le Core ou une application hôte
description: Utiliser le mécanisme de mise à jour du produit installé.
section: Installation et mises à jour
order: 30
parent: core-installation
sourceRevision: 6
kind: guide
previous: cyinstaller#updates
next: troubleshooting#updates
---

## Vérifier, télécharger et installer {#updates}

Une copie CyCodeCore gérée utilise **CyInstaller**, via le Manager Windows ou le
lanceur Linux. Lisez version/notes, téléchargez le paquet compatible vérifié par HTTPS/SHA-256, puis
choisissez quand appliquer. Enregistrez le travail et fermez normalement les clients.
Vérification, téléchargement, lancement d’un helper et confirmation d’installation
saine sont distincts. Voir [le cycle complet](doc:cyinstaller#updates).

Les nouvelles archives -portable.zip embarquent leur updater et se mettent à jour
en place après déplacement. Les anciennes copies non gérées/Ed25519 exigent la migration manuelle documentée.
Un échec réseau ne signifie pas « à jour » et les métadonnées en cache sont signalées.

## Installation Windows {#windows-installation}

Utilisez le Setup utilisateur fourni dans un nouveau dossier vide pour migrer de
l’ancien format Inno/versionné. Gardez installation et réglages précédents jusqu’à
validation des connexions. Le Manager examine la migration des connexions possédées ;
les entrées modifiées localement nécessitent un examen. Un client utilisant l’ancien
exécutable doit se reconnecter. Voir [l’installation](doc:core-installation#distribution)
et [la récupération](doc:troubleshooting#updates).

## Mécanismes propres aux produits {#products}

CyCodeIDE et CyCodeReader ont leur identité, leurs paquets et leur intégration de
mise à jour. Les guides conservés de [stockage](doc:update-storage#storage) et
[récupération de l’hôte](doc:update-recovery#recover) décrivent ces parcours de bureau,
pas le nouveau reçu géré du Core.

`CyCode::Updates` reste une bibliothèque native pour les applications consommatrices.
Produit/dépôt/version appartiennent à la cible, pas à un espace de travail ou à
une réponse réseau. Ne remplacez pas le canal d’une application par celui d’une
autre. Le Core utilise CyInstaller au lieu de cet ancien updater d’application.
