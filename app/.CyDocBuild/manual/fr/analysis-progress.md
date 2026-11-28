---
id: analysis-progress
title: Progression persistante de l’analyse
description: Reprendre le parcours natif, distinguer les preuves historiques et mesurer les grands projets.
section: Parcours du Core
parent: native-core
order: 20
sourceRevision: 4
kind: guide
---

## Périmètre et preuves {#scope}

`analysis.prepare` parcourt les vraies commandes de compilation, avec un seul
tampon temporaire natif à la fois. Les documents déjà ouverts restent propriétaires
de leur contenu. Inventaire, fichiers visités, diagnostics actuels et complétude
de l’index sont des observations différentes. Le même propriétaire natif sert les
clients et le véritable SDK/MCP CyMCPSDK.

## Enregistrer et reprendre le parcours {#persistence}

Activez explicitement les métadonnées natives dans `.cycode/analysis-progress` :

```json
{"scope":"compilation-database","persist":true,"batchSize":64}
```

Conservez l’identifiant `checkpoint` émis. Le processus courant poursuit un lot
avec `continuation`. Après fermeture, `analysis_checkpoints` retrouve les
identifiants et `analysis_prepare` reprend un instantané :

```json
{"checkpoint":"analysis-0123456789abcdef0123456789abcdef","batchSize":64}
```

Ce nom illustre le format ; utilisez l’identifiant réellement retourné. Un lot de
taille zéro inventorie ou restaure les métadonnées sans analyser de source.
Le parcours n’est pas limité à 128 fichiers. La réponse initiale contient au plus
128 lignes ; `analysis_results` fournit les suivantes, par pages de 256 au maximum.

La reprise conserve l’ordre du parcours, pas une preuve du compilateur. Les lignes
restaurées deviennent `diagnostics: unknown`, avec `evidence: historical-checkpoint`.
Leur état antérieur reste dans `previousDiagnostics`. Les anciennes révisions sont
des métadonnées historiques, jamais des autorisations actuelles de modification :
relisez d’abord le document vivant. `historicalObserved` et `currentPassObserved`
séparent les observations. Une restauration dans le même processus, après une
modification de document, applique également cette invalidation explicite.

La base de compilation est protégée par BLAKE2b-256 ; configuration, chemin et
métadonnées doivent aussi correspondre. Sinon, un nouvel inventaire est requis.
Un verrou système réserve l’écriture. Les chemins restent relatifs au projet,
les redirections sont refusées. Le format 2 publie des pages immuables de 256
entrées au plus (16 Mio par page) et un manifeste atomique de 32 Mio. L’ensemble
peut dépasser 32 Mio ; seules les pages nouvelles/modifiées sont écrites. Le
format 1 reste lisible.
Les instantanés ne stockent aucun texte source. Leur publication atomique utilise
`CyCode::Files`. Une annulation conserve le préfixe terminé. La persistance après
fermeture normale ne prouve ni la récupération après coupure électrique ni la
persistance de l’index du compilateur. Les identifiants ne sont ni des secrets
d’accès ni un ordonnanceur SDK supplémentaire.

## Erreurs isolées de sources {#failures}

Une source illisible, non UTF-8 ou trop volumineuse produit une ligne inconnue
avec son erreur, puis les autres unités continuent. Un fichier non ouvert porte
la révision zéro, inutilisable pour modifier un document. Annulation, conflit de
révision du document/espace de travail et panne de serveur restent des échecs
distincts ; aucun ne devient un diagnostic propre. Les erreurs du compilateur
restent visibles sans interrompre tout le parcours en lecture seule. Le renommage
conserve ses conditions plus strictes sur tous les candidats.

## Lire progression et durée {#measurement}

Chaque source traitée fournit `elapsedMilliseconds`. Pendant le travail, `analysis_status` expose `currentPath` et `currentFileMilliseconds` sans autre requête compilateur. Les nombres propre/erreur/inconnu/restant décrivent le périmètre choisi. Ils ne certifient pas toutes les macros Unreal, Blueprints, configurations ou l’index d’arrière-plan. Gardez la même configuration clangd réelle à la restauration.

## Interpréter les observations restaurées {#validation}

Une ligne restaurée est historique, même si son ancien diagnostic était propre. Examinez séparément `historicalObserved`, `currentPassObserved`, erreurs et périmètre restant. Lisez le document courant avant d’utiliser une révision de modification. Un parcours interrompu peut reprendre ses métadonnées ; un nouvel inventaire commence un passage frais. Cette distinction évite de présenter un ancien succès comme preuve compilateur actuelle.

## Utiliser la vue de l’IDE {#ide}

Dans CyCodeIDE, ouvrez **Affichage → Analyse et inspections → Progression de
l’analyse**. Le panneau distingue disponibilité du service, serveurs de langage,
inventaire des fichiers, diagnostics du document actif et parcours des sources.
Choisissez le fichier C++ actif ou la véritable base de compilation, fixez un lot
borné puis demandez sa préparation. **Mettre l’analyse en pause** annule l’opération
émise par cette vue ; **Reprendre le lot suivant** demande la portion suivante.
Ouvrir le panneau ne lance aucune campagne de compilation. La campagne Unreal
arrêtée n’est pas reprise automatiquement.

Pour la base de compilation, activez explicitement un point de reprise durable.
Retrouvez les points existants et restaurez-en un sans compilation (lot zéro),
puis demandez le lot suivant. Les pages de résultats gardent erreurs et durées
par fichier. Observations historiques et courantes restent distinctes ; une
ancienne ligne n’autorise pas de modification. Le pourcentage du parcours ne
mesure pas la couverture complète de l’index du compilateur.

Dans Références, **Actualiser au curseur** demande `refresh: true` pour la navigation
choisie. Utilisez-le quand la progression de l’index conserve un résultat initial
en cache. L’invalidation automatique liée à cette progression reste non validée.


## Limites {#limits}

Les fichiers restaurés peuvent être sautés comme historique ; commencez un nouvel inventaire pour un passage frais. Les bornes de tampon et d’opération restent applicables. La découverte du cache signale les enregistrements invalides/tronqués sans supprimer les données utilisateur. Le parcours persistant n’est ni un index compilateur persistant ni une garantie de coupure de courant. Capacités natives, graphiques et plateformes de l’hôte restent distinctes.
