---
id: core-quality
title: Inspections C++ et actions protégées
description: Utiliser les diagnostics compilateur et examiner les plans natifs.
section: Parcours du Core
parent: native-core
order: 40
sourceRevision: 4
kind: guide
---

## Publication atomique commune {#atomic}

CyCode::Files fournit désormais un seul mécanisme natif de fichiers temporaires,
écriture, vidage et publication. Documents, métadonnées CMake/MSBuild et descripteurs
privés l’utilisent. La création du temporaire est exclusive et son nom est indépendant
du fichier cible. Les erreurs ordinaires nettoient uniquement le temporaire possédé ;
un échec partiel de ReplaceFile conserve les octets de remplacement restants.

Chaque appelant choisit sa politique : création exclusive, remplacement conservant
les métadonnées ou publication du fichier nouvellement protégé. Le transport impose
et vérifie une DACL utilisateur/LocalSystem avant écriture sous Windows et les droits
0600 du propriétaire sous POSIX. Documents et métadonnées conservent leurs contrôles
de conflit ; MSBuild garde sa reprise bornée des partages Windows transitoires.
Les métadonnées sont limitées à 32 Mio et une écriture identique est évitée. La
vérification précédant la publication n’est pas un compare-and-swap du système.
Les contrats source et ABI restent compatibles, sans dépendance graphique.

## Responsabilités MSBuild {#msbuild}

Sélection du projet, métadonnées d’artefacts et préparation de l’index disposent
de fonctions distinctes et lisibles. Les cycles de dossiers de solution sont
refusés. Inclusions, définitions, mode du langage et exceptions proviennent toujours
de l’évaluation réelle par MSBuild. Les limites et sélections explicites existantes
restent visibles ; un profil préparé ne valide pas toutes les configurations.

## Inspections C++ {#inspections}

L’opération MCP analysis_inspect et la méthode native analysis.inspect lancent
clang-tidy installé sur une unité enregistrée ayant une commande de compilation
unique dans un vrai compile_commands.json du projet. Une lecture préalable fournit
expectedRevision ; indiquez path, compilationDatabase et le profil souhaité.
CyMCPSDK gère les jobs ; les profils contrôlés nécessitent l’autorisation `process.execute`.

Le profil recommended inclut Clang Static Analyzer, bugprone, performance et
portability. Les profils security, modernize, performance et portability sont
également disponibles. Aucun correctif -fix, argument arbitraire, drapeau de
compilation inventé ou enregistrement de source n’est demandé. Les entrées de
compilation/configuration du projet restent des outils exécutables de confiance.
Un outil absent produit BackendUnavailable.

Les documents modifiés ou en conflit bloquent l’analyse disque. Identité, révision,
observations du projet, contenu enregistré et base de compilation protègent le
résultat ; un changement produit le statut stale. Les coordonnées du compilateur
sont des colonnes d’octets UTF-8 commençant à 1, distinctes des positions UTF-16 de
l’éditeur. Diagnostic, sortie et état du processus restent bornés. Le propriétaire
de build existant fournit état, journal et annulation. Chaque requête couvre une
unité et ses en-têtes ; parcourez explicitement une portée pour en couvrir davantage.

## Transformations C++ protégées {#refactoring}

La préparation des actions reconnaît une liste explicite de transformations
clangd : extraction de fonction/variable, variable en ligne, expansion de macro
ou de type auto, définition inline/hors classe, suppression de using namespace,
enum class et inversion des branches if, lorsqu’elles sont réellement proposées.
Aucune commande arbitraire du serveur n’est autorisée. La disponibilité dépend du clangd installé, du contexte source et de la sélection. Un nom autorisé ne signifie pas que le serveur propose cette action.

Le serveur calcule la modification ; ses demandes workspace/applyEdit sont
toujours refusées. Une seule modification capturée passe par l’aperçu natif puis
Apply/Undo. URI, sélection, révision, projet, backend et session sont contrôlés.
Aucune source n’est sauvegardée automatiquement et les opérations de fichiers
non prises en charge restent refusées. Après interruption d’un aperçu de commande,
redémarrez le backend avant un autre aperçu pour écarter les réponses tardives.

## Lire les observations de performance {#benchmarks}

Utilisez les durées et nombres de résultats retournés dans leur vrai contexte. Index textuel chaud, requête compilateur et parcours complet mesurent des travaux différents. Comparez projet, configuration, périmètre et cycle de vie identiques avant d’interpréter temps ou mémoire. Une réponse rapide ne prouve pas une équivalence générale à Rider/CLion.

## Vérifier un résultat de diagnostic {#validation}

Lisez état natif, erreur, configuration choisie et vrais diagnostics. Un résultat périmé demande un contexte/source actuel avant une nouvelle inspection ou modification. Une opération terminée est distincte de la réussite du processus externe. Conservez les colonnes d’octets UTF-8 des rapports compilateur ; les positions éditeur/LSP suivent leurs coordonnées documentées.

## Utiliser la vue de l’IDE {#ide}

Dans CyCodeIDE, **Affichage → Analyse et inspections → Inspections C++**, choisissez une source
C++ enregistrée, sa véritable base de compilation et un des cinq profils natifs.
La base configurée peut être reprise de la compilation du projet. Un champ d’outil
vide utilise la détection Core ; les outils manquants sont signalés. Lancez et
annulez explicitement l’inspection. Le résultat montre son état périmé/tronqué,
les diagnostics et la sortie native. Les colonnes sont des octets UTF-8 depuis un,
distincts des positions LSP UTF-16 depuis zéro. L’inspection n’applique aucun
correctif et n’enregistre pas la source.


## Limites {#limits}

L’action disponible dépend du compilateur/version d’outil configuré et de la sélection source. Gardes natives, types d’opérations de fichiers supportés et bornes par opération restent applicables. Un panneau hôte est distinct de la disponibilité du service Core. Une action compilateur proposée ne prouve ni refactoring Blueprint général, ni débogage distant ni parité de tout l’IDE.
