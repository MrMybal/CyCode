---
id: troubleshooting
title: Dépanner une session Core
description: Partir du symptôme, vérifier son responsable et reconnaître la résolution.
section: Premiers pas
order: 40
kind: guide
parent: overview
previous: quickstart#first-work
next:
sourceRevision: 1
---

## Choisir le symptôme {#start}

| Symptôme | Point de départ |
| --- | --- |
| Exécutable absent, erreur de runtime ou fichier non remplaçable | [Installation](doc:troubleshooting#installation) |
| MCP indisponible ou accès refusé | [Connexion client](doc:troubleshooting#connection) |
| Recherche en échec ou index non prêt | [Index du projet](doc:troubleshooting#index) |
| Recherche textuelle fonctionnelle mais définition/renommage indisponible | [Outils compilateur](doc:troubleshooting#compiler) |
| Conflit de révision ou job interrompu | [État courant](doc:troubleshooting#state) |
| Mise à jour introuvable ou non applicable | [Mises à jour gérées](doc:troubleshooting#updates) |
| Manuel local vide ou média absent | [Lecteur hors ligne](doc:troubleshooting#reader) |

## L’installation échoue {#installation}

Vérifiez d’abord le paquet complet et sa plateforme. Fermez normalement les clients
qui utilisent la destination. Pour migrer, choisissez un nouveau dossier vide ;
n’ignorez pas un remplacement en échec. Un ZIP Linux doit être extrait entièrement
en conservant les droits d’exécution. Si une protection a supprimé un fichier,
conservez la détection exacte et la version du paquet, puis restaurez un paquet
complet examiné par son canal normal de distribution.
**Réussite :** `cycode_cli --version` installé se termine normalement.

## Le MCP ne se connecte pas ou une opération est refusée {#connection}

Vérifiez les chemins configurés de l’exécutable et du projet, puis rechargez le
client. Cinq outils passerelles compacts sont attendus ; le catalogue métier se
découvre à la demande. En HTTP, utilisez la vraie adresse locale `/mcp` et le
[profil d’accès actif](doc:native-automation#access-profiles). Free/Local contrôlé
n’exigent pas de jeton ; Protégé/Jeton seul en exigent un. Protégé peut aussi
refuser une opération sans permission attribuée. Les règles de confiance du client
sont distinctes du profil Core. **Réussite :** un vrai `documents_read` retourne
un fichier du projet choisi. Ne partagez pas de jetons ou descripteurs privés.

## La recherche ou l’index n’est pas prêt {#index}

Examinez `index_status`, les détails de l’index et l’erreur de la requête. Vérifiez
l’existence du projet et du ripgrep fourni. Laissez finir la préparation initiale
ou demandez `index_prepare`, puis suivez sa progression réelle. Ne conservez les
curseurs de pagination que tant que génération/révision restent valides.
**Réussite :** une recherche indexée d’un nom connu retourne un résultat réussi.
`ready` ne signifie pas que tous les symboles C++ sont indexés par le compilateur.
Voir [la progression d’analyse](doc:analysis-progress#scope).

## La navigation par compilateur est indisponible {#compiler}

Examinez `language_status` pour le chemin de clangd et l’état du serveur. Installez
ou choisissez clangd dans le Manager Windows, ou installez le paquet système sous
Linux. Configurez le vrai `compile_commands.json` et les en-têtes générés du projet.
Index textuel, coloration, initialisation du serveur et diagnostics sont des états
distincts. **Réussite :** une source préparée retourne de vrais symboles/diagnostics
et une navigation pour la configuration choisie. Un service absent n’est pas un résultat vide.

## L’état courant a changé ou un job s’est arrêté {#state}

`RevisionConflict` impose de relire document/état et de préparer un nouveau plan.
Examinez un job de modification émis avec `core_job_get` avant de réessayer après
une réponse perdue. Les modifications interrompues ne sont pas rejouées seules.
`changes_apply` et Undo concernent les tampons ; l’enregistrement est explicite.
**Réussite :** le plan examiné correspond à la révision courante et indique son vrai
résultat/commit. Voir [les transactions](doc:api-links#transactions).

## Les mises à jour sont indisponibles {#updates}

Vérifiez que CyInstaller gère la copie et que la release est accessible pour ce
produit et cette plateforme. Un ZIP portable n’est pas une installation gérée.
Une erreur réseau ne signifie pas « à jour » ; les métadonnées en cache restent
signalées hors ligne. Enregistrez le travail et fermez les clients avant application
ou retour arrière. **Réussite :** version/inventaire installés et démarrage sain
correspondent à la mise à jour choisie. Voir [CyInstaller](doc:cyinstaller#updates).

## Le lecteur hors ligne reste vide {#reader}

Ouvrez `Documentation.html` depuis le dossier installé extrait. Gardez son
`DocData/` complet à côté : scripts, styles, médias et ressources des modules.
Ni serveur, CDN ni Node n’est nécessaire pour lire. Rouvrez le fichier d’entrée
après restauration du dossier complet. **Réussite :** navigation, anglais/français
et image locale fonctionnent. Pour les notes/favoris, utilisez le même navigateur
et le même manuel ; exportez une copie personnelle depuis **Mon espace** si le
stockage est indisponible.

## Demander de l’aide {#support}

Conservez version du paquet/moteur, plateforme, opération, code d’erreur exact et
petit cas reproductible. Masquez jetons, contenu du projet et chemins personnels
dans les journaux/captures partagés. Les votes d’une page restent des données
locales du lecteur, pas un ticket de support.
