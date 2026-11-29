---
id: cyinstaller
title: Installer et mettre à jour avec CyInstaller
section: Installation et mises à jour
parent: core-installation
order: 10
sourceRevision: 7
description: Migrer, vérifier les mises à jour vérifiées et récupérer une installation gérée.
kind: guide
previous: core-installation#distribution
next: troubleshooting#updates
---


## Installation gérée {#contract}

CyCodeCore **0.1.9** utilise CyInstaller **0.1.0**, révision
`410d520f2f7298f61f8046b27d1e7ce0f338a37a`. Identifiant permanent :
`mrmybal.cycodecore`. Le contrat API natif reste 0.2.3. Le moteur gère choix
de release, téléchargements vérifiés, remplacement, relance et retour arrière.

Le **mode GitHub** explicite fait confiance au dépôt configuré via HTTPS et
vérifie SHA-256. Il n’utilise aucune clé de signature éditeur ni signature
Authenticode. Aucun jeton GitHub n’est embarqué. Des releases privées exigeraient
des assets publics pour les mises à jour sans authentification ; les paquets
hors ligne restent utilisables.

## Migrer une ancienne copie {#migration}

1. Gardez l’installation précédente et ses données.
2. Lancez le Setup hors ligne complet dans un **nouveau dossier vide**. Les dossiers hérités occupés sont refusés.
3. Sous Windows : Manager → Agents et skills → Ancienne installation. Prévisualisez puis appliquez les réglages possédés examinés. Les réglages de destination et entrées modifiées localement sont conservés.
4. Reconnectez les clients et vérifiez une vraie requête avant de retirer l’ancienne copie.

Une installation ayant adopté **Ed25519 ou une autorité racine refuse une mise
à jour en mode GitHub**. Gardez sa confiance intacte : utilisez l’installation
manuelle séparée ci-dessus, puis examinez le raccordement des clients et réglages.
Ne remplacez pas son reçu, n’effacez pas sa confiance et ne forcez pas une
mise à jour ordinaire.

Les nouvelles installations proposent
`%LOCALAPPDATA%/Programs/CyCodeCore` et
`~/.local/opt/CyCodeCore`. Le Manager installé conserve son
emplacement AppData/XDG. La désinstallation normale préserve données et réglages.

## Choisir le dossier d'installation {#install-directory}

Le dossier final s'appelle **CyCodeCore**. Son parent habituel reste inchangé et
le Setup permet de choisir un autre emplacement autorisé : Program Files n'est
pas imposé. L'installation Windows pour la machine propose
`%PROGRAMFILES%/CyCodeCore` ; le paquet Debian conserve son emplacement géré
par le paquet, `/opt/mrmybal.cycodecore`.

Les copies déjà gérées gardent leur dossier actuel, même s'il portait un suffixe.
Ce correctif ne les déplace pas, ne change pas leurs données et ne réinitialise
pas leur confiance. Continuez avec leur propre moteur de mise à jour. Ne renommez
jamais un dossier installé et ne modifiez pas reçus ou registre pour simuler un
déplacement.

Si la destination normale est occupée, fermez les clients, sauvegardez réglages
et données hors des deux dossiers du programme, vérifiez cette sauvegarde, puis
exécutez le désinstalleur vérifié de l'ancienne installation avant le Setup.
Conservez les fichiers utilisateur restants hors de la cible et vérifiez qu'elle
est disponible ; ne supprimez aucun fichier non identifié et n'inventez pas de
suffixe. Installez dans le dossier normal ou un emplacement vide explicitement
choisi, restaurez uniquement données/réglages applicatifs, puis réenregistrez les
clients avec les contrôles examinés du Manager. Ne restaurez ni ancien dossier
`_cyinstall` ni chemins d'exécutables périmés. Gardez la sauvegarde jusqu'à la
vérification des opérations réelles et des réglages. Une copie gérée existante
n'a pas besoin d'être déplacée.

## Vérifier, télécharger et appliquer {#updates}

Windows : **Manager → Mises à jour**. Linux : `CyCodeCore --check-updates`
ou `CyCodeCore --update` en session graphique. La vérification au démarrage
n’installe pas automatiquement. **Plus tard** garde l’application ouverte.
Lisez les notes, téléchargez, enregistrez et fermez normalement les clients
avant application. Aucun processus refusant la fermeture n’est tué de force.
La relance traite `--cy-updated-from` ; un démarrage sain confirme la version,
des échecs répétés proposent un retour arrière. Le cache hors ligne est signalé ;
une erreur réseau ne signifie jamais « à jour ».

Chaque nouveau **-portable.zip** est autonome : extrayez toute l’archive,
utilisez le Manager, le lanceur Linux ou `CyInstallerUpdate(.exe)`. Gardez
`_cyinstall/`. Réglages/journaux/cache restent dans `UserData/`, données dans
`data/`, dépendances dans `dependencies/` ; ils survivent aux mises à jour et
déplacements. Les autres copies ne sont pas sélectionnées. Les configurations
d’agents externes contiennent des chemins : après déplacement, examinez et
raccordez à nouveau ces clients avant reconnexion.

## Fichiers distribués et confiance {#build}

Téléchargez **-setup.exe**, **-setup.run**, **.deb** ou **-portable.zip** selon
votre plateforme. **-portable-payload.zip** sert à l’updater, pas à l’utilisateur.
Gardez lecteur complet et licences. La release contient aussi payloads installés,
moteurs correspondants, `cyinstaller.json`, `update.json` et `SHA256SUMS.txt`.
La vérification GitHub n’est ni une signature cryptographique éditeur ni une
garantie antivirus.

## Vérifier le résultat {#validation}

Exécutez la version installée, vérifiez l’inventaire avec son propre moteur,
puis essayez l’opération réelle. Un téléchargement ou une fenêtre ouverte ne
prouve pas l’installation. Voir [le dépannage](doc:troubleshooting#updates).

## Données des installations machine {#machine-data}

Un `.deb` ou une installation Windows pour la machine conserve jobs natifs,
réglages de langage et état d'enregistrement des agents dans les données de
l'utilisateur, sans écrire dans le dossier du programme. Sous Linux :
`$XDG_DATA_HOME/CyCodeCore/native/` (par défaut `~/.local/share/CyCodeCore/native/`) ;
sous Windows : `%LOCALAPPDATA%/CyCodeCore/native/`. Les dépendances privées utilisent
son sous-dossier `dependencies/`. Les préférences du Manager gardent leur emplacement
actuel par installation. Les chemins explicites des jobs restent inchangés.

Les installations utilisateur et les portables officiels conservent leurs dossiers
locaux `data/`, `agent-state/` et `dependencies/`. La désinstallation normale préserve
les données utilisateur.

## Linux x64 {#linux}

La cible validée localement est **Ubuntu 24.04 x64** (glibc ≥2.38,
libstdc++ ≥13), avec Python ≥3.11 pour les helpers de cycle de vie/agents et
libcurl. Le serveur CLI/MCP est natif ; le Manager reste Windows uniquement.
clangd système est facultatif et installé explicitement via le gestionnaire
de paquets, sans installation silencieuse ni modification du PATH par Core.

```sh
chmod +x CyCodeCore-0.1.9-linux-x64-setup.run
./CyCodeCore-0.1.9-linux-x64-setup.run
# Ou installer le .deb local vérifié ; aucun dépôt APT éditeur :
sudo apt install ./CyCodeCore-0.1.9-linux-x64.deb
```

Le .deb installe pour la machine ; le .run cible l’utilisateur par défaut.
Les mises à jour Debian téléchargent et vérifient le .deb local avant son
installation APT avec élévation. Conservez les droits d’exécution Unix lors
de l’extraction des portables.

```sh
./CyCodeCore --version
./_cyinstall/cyinstall check
./_cyinstall/cyinstall update --download-only
# Enregistrer et fermer les clients avant application :
./_cyinstall/cyinstall update --apply
./CyCodeCore --version
./_cyinstall/cyinstall rollback --yes
```

### Portée Linux et récupération sans écran {#linux-validation}

La validation de release utilise le WSL Ubuntu 24.04 existant. Les autres
distributions, anciens runtimes, ARM64 et macOS ne sont pas annoncés validés.
Sans écran, la récupération retourne le code 103 et les instructions de retour
arrière, sans prétendre ouvrir une fenêtre. Le MCP natif direct n’exige jamais
de serveur MCP Python.
