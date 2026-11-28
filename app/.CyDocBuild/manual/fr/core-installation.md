---
id: core-installation
title: Installer CyCodeCore
description: Choisir un paquet complet, préparer les dépendances et raccorder un projet existant.
section: Premiers pas
parent: overview
order: 5
sourceRevision: 14
kind: guide
previous: overview#getting-started
next: quickstart#first-work
---

## Choisir une distribution complète {#distribution}

Utilisez le paquet fourni pour votre plateforme. La version du paquet, le contrat
du moteur natif (`cycode_cli --version`) et la version du lecteur CyDoc sont
indépendants. Cette release fournit la distribution 0.1.9 ; le contrat API natif reste 0.2.3. Les liens du README identifient la version distribuée publiquement.

| Plateforme | Point d’entrée | Dépendances |
| --- | --- | --- |
| Windows x64 | Setup utilisateur puis CyCodeCore Manager | Runtime MSVC, ripgrep et Python standard pour la gestion sont inclus. Le MCP natif n’utilise pas Python. |
| Linux x64 | `.run` hors ligne puis `CyCodeCore` ou `cycode_cli` | Python 3.11+ pour les helpers de gestion, libcurl et libstdc++ ; voir [l’installation Ubuntu](doc:cyinstaller#linux). |
| ZIP portable | Extraire toute l’archive | Garder exécutables, `app/`, outils, notices et aide hors ligne ensemble. Conserver les droits d’exécution Unix sous Linux. |

La validation Linux actuelle concerne Ubuntu 24.04 x64. Le Manager reste réservé à
Windows. Compilateurs, clangd, adaptateurs de débogage et clients VCS sont des
outils distincts. Sans clangd, la recherche textuelle indexée fonctionne, mais pas
les services sémantiques C++ correspondants.

```steps
{"items":[{"title":"Installer dans un nouveau dossier","body":"Utilisez le Setup hors ligne ou le `.run`. Pour migrer une ancienne installation, choisissez un nouveau dossier vide.","result":"L’exécutable natif, les helpers et le dossier Documentation hors ligne complet sont présents.","troubleshooting":"N’ignorez pas une erreur de remplacement. Fermez les clients qui utilisent la destination ou choisissez un dossier voisin vide. Voir [le dépannage d’installation](doc:troubleshooting#installation)."},{"title":"Vérifier le Core","body":"Exécutez `cycode_cli --version` avec son chemin installé. Sous Linux, `CyCodeCore --version` vérifie aussi le lanceur de cycle de vie.","result":"La version native s’affiche sans fenêtre d’IDE.","troubleshooting":"Restaurez le paquet complet si un runtime ou un outil manque."},{"title":"Essayer une requête en lecture seule","body":"Suivez [la première recherche indexée](doc:quickstart#first-work) avant d’activer les services par compilateur.","result":"Une requête sur le vrai projet retourne ses résultats et l’état de l’index.","troubleshooting":"Examinez le code d’erreur retourné ; un outil absent ne signifie pas zéro résultat."}]}
```

### Anciens paquets {#history}

Les anciens paquets de bureau CyCode 0.2.x précèdent la séparation Core/IDE.
Les anciennes installations Core Inno/portables précèdent aussi CyInstaller.
Elles ne sont pas interchangeables avec le nouveau format géré. Conservez leurs
données et utilisez [le guide de migration](doc:cyinstaller#migration).

## Raccorder un projet existant {#connect}

Sous Windows, ouvrez **Manager → Agents et skills**, choisissez client, portée
projet/utilisateur, projet existant et profil d’accès, puis prévisualisez les
changements. Rechargez le client après application. Le Setup du Core n’enregistre
pas votre projet personnel. Voir [les connexions clients](doc:core-agents#connect)
pour les possibilités natives en ligne de commande.

## Reconnecter après une mise à jour {#versioned-installation}

Laissez l’installateur terminer et fermez normalement les clients de l’ancien
paquet. Examinez **Mettre à jour les connexions gérées** dans le Manager ou
actualisez le chemin de l’exécutable configuré manuellement. Un MCP ouvert reste
l’ancien processus jusqu’à reconnexion du client. Préservez les entrées de
configuration modifiées localement ou non possédées au lieu de forcer leur remplacement.

## Vérifier et installer les mises à jour {#updates}

Les copies gérées utilisent CyInstaller. Lisez les notes, téléchargez et choisissez
le moment de l’application. Les nouvelles archives -portable.zip embarquent leur propre moteur CyInstaller.
Leurs réglages restent dans UserData/ et les mises à jour ciblent cette seule copie. Voir [le cycle de mise à jour](doc:cyinstaller#updates).

## Distribuer une intégration {#package}

Conservez tout l’export `Documentation/`, son `DocData/` et le `DocAI.md` séparé.
Node et l’espace d’écriture sont des outils de génération, pas des dépendances du
lecteur. L’intégrateur fournit les outils installés et un runtime compatible,
conserve les notices tierces et décrit les plateformes réellement couvertes.
Voir [l’intégration native](doc:native-core#build) pour les composants C++ ; les
instructions de maintenance des paquets restent hors de ce manuel utilisateur.
