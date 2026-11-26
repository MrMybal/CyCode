---
id: cyinstaller
title: Installation et mises à jour CyInstaller
section: API and extensions
parent: core-installation
order: 264
sourceRevision: 1
---

## Contrat {#contract}

Le paquet Core **0.1.7** adopte CyInstaller **0.1.0**, révision
`a74e1b751e895cb60b6755e21f2bd387b040e91e`. Le contrat du moteur reste 0.2.3.
Les fichiers publics 0.1.6 restent l’ancienne distribution Inno/ZIP jusqu’à publication.
Identifiant permanent : `mrmybal.cycodecore`. Première distribution : Windows x64,
installation utilisateur. Le Core reste sans interface, Manager est l’entrée graphique.
Core/SDK, Python stdlib du Manager, runtimes locaux, ripgrep, licences et manuel
EN/FR hors ligne sont conservés. Clangd privé reste proposé après vérification,
sans changement de PATH global.

CyInstaller choisit versions/canaux, télécharge, vérifie signatures/empreintes,
ferme normalement, remplace, relance et gère le retour arrière. L’unique adaptateur
`app/cyinstaller.py` sert Manager, vérifications au démarrage et entrées CLI/compatibilité.
Les erreurs conservent codes/détails ; aucun repli vers l’ancien updater.

## Première migration {#migration}

Lancer le **Setup hors ligne** reçu par un canal de confiance. Destination par
défaut : `%LOCALAPPDATA%/Programs/CyCodeCore-CyInstaller`, séparée de l’ancienne.
Un dossier ancien occupé est refusé avant les actions legacy. Le ZIP extrait reste
portable. Si `_cyinstall` ou son enregistrement manque, utiliser Setup/réparation,
jamais un faux reçu ou un moteur global copié dans une version portable.

Dans **Agents et skills > Installation précédente**, choisir l’ancienne racine,
puis **Vérifier la migration**. Examiner chemins/entrées ignorées avant application.
Seules les connexions MCP gérées inchangées sont réaffectées. Profils explicites et
état désactivé sont conservés. Les entrées/préférences de destination ont priorité.
Les configurations modifiées/non gérées et skills personnels sont préservés.
Des sauvegardes privées précèdent les écritures vérifiées. Les paramètres JSON de
`data/settings` absents de la destination sont copiés après vérification ; les
paramètres déjà présents ont priorité.

Anciens binaires, jobs/récupération, clangd privé et sauvegardes restent en place.
Projets et caches `.cycode` sont hors du payload. Réinstaller clangd via Dépendances
pour la nouvelle racine si besoin ; aucun outil volumineux n’est déplacé implicitement.
Garder l’ancien Core jusqu’à fermeture de ses clients/jobs et validation des nouvelles
connexions. Désactiver son ancienne vérification à l’ouverture de session via ses
options Setup/Démarrage Windows avant d’activer le nouveau raccourci. Aucun ancien
désinstalleur ni nettoyage du registre n’est exécuté automatiquement.

État Manager : `%LOCALAPPDATA%/CyCodeCore/manager/<empreinte-racine>`. Autres données :
`%LOCALAPPDATA%/CyCodeCore` ou chemins explicites des connexions/projets.
La désinstallation normale conserve configuration/données. `--keep config,data`
exige `--clean` ; omettre les deux pour une suppression normale. Un nettoyage des
caches/journaux peut utiliser `--clean --keep config,data`. Ne pas utiliser
`--clean` seul pour conserver les données Core.

## Cycle de mise à jour {#updates}

Manager appelle `startup` avant chargement des données et `confirm` après
initialisation de l’interface et du premier état. Le code 103 ouvre le retour arrière
et ferme normalement. Ensuite `check --auto` s’exécute en arrière-plan selon les
préférences/intervalle du moteur. Une recherche manuelle omet `--auto`. L’événement
final `type: result` et le code sont interprétés : 100 disponible, 102 prêt. Cache,
hors ligne et erreurs restent distincts d’un état à jour.

**Ouvrir CyInstaller** transmet le vrai PID du Manager, `--wait-pid` et `--relaunch`
à sa fenêtre installée. Le worker prépare les arguments vérifiés et le Manager
natif effectue le lancement hors du job temporaire du worker. L’ouverture ou
**Plus tard** laisse Manager ouvert.
L’acceptation demande sa fermeture normale. Sauvegarder/checkpointer et fermer les
clients Core/MCP actifs : stratégie `ask`, jamais de terminaison forcée. Un client
qui reste actif produit une erreur. CyInstaller applique et relance avec
`--cy-updated-from` ; l’initialisation confirme la version. Des démarrages échoués
répétés permettent le retour arrière.

```text
tools/python/python.exe -B app/cyinstaller.py --home . check
tools/python/python.exe -B app/cyinstaller.py --home . --auto check
tools/python/python.exe -B app/cyinstaller.py --home . update-ui
_cyinstall/cyinstall.exe --json config --app mrmybal.cycodecore set auto_check false
_cyinstall/cyinstall.exe --json config --app mrmybal.cycodecore set channel beta
_cyinstall/cyinstall.exe uninstall --app mrmybal.cycodecore
```

Une fenêtre lancée ne prouve pas l’installation. Les copies de développement/portables
renvoient `setup_required`, sans utiliser les versions historiques non signées.

## Paquets signés en local {#build}

Compiler la révision de `app/cyinstaller-source.lock.json` avec `CYI_BUILD_TESTS=OFF`
et `CYI_BUILD_UI=ON`, CLI/fenêtre correspondantes côte à côte. Aucun GitHub Actions.
Générer une seule clé éditeur hors de tous les dépôts avec `cyinstall keygen --out
<dossier-prive>`. Conserver `publisher.key` hors dépôts/payload/sortie. La clé publique
du manifeste est la confiance permanente. La signature des paquets n’ajoute ni
certificat Authenticode Windows ni certification antivirus.

Après commit propre et builds Core/Manager de production :

```text
python -B app/scripts/build_documentation.py
python -B app/scripts/package_core.py --revision <SHA-source> --version 0.1.7 --build <build-Core> --executable <build-Core>/Release/cycode_cli.exe --manager-executable <build-Manager>/Release/CyCodeManager.exe --manager-bundle <bundle-verifie> --cyui-source <CyUI-verrouille> --tools-root <outils-verifies> --output <sortie-vide> --installer --cyinstaller <moteur>/cyinstall.exe --signing-key <dossier-prive>/publisher.key
```

Le ZIP portable reste non géré. `cyinstaller-0.1.7/` contient la release complète :
Setups hors ligne/en ligne, payload, moteur, manifeste/ressources, `update.json`,
signature et sommes. Publier **tous** les fichiers ensemble dans **`v0.1.7`** sur
`MrMybal/CyCode`, après autorisation séparée. CyInstaller lit les tags `v<SemVer>`
sans authentification GitHub. Les anciens `core-v` sont historiques. Setup/mises
à jour en ligne nécessitent cette publication. Ensuite : actualiser
`.cyinstaller/CHANGELOG.md`, conserver ID/clé et passer `--previous
<release-signee-precedente>/update.json`. Version, changelog et tag doivent correspondre.
L’ancienne version non signée n’est pas un précédent manifeste valide.

L’ancienne recette Inno et le sélecteur/téléchargeur/applicateur du Core sont retirés.
La bibliothèque native partagée reste disponible aux consommateurs IDE/Reader ;
leurs dépôts et protocoles d’installation ne sont pas migrés ici.

## Vérifications et périmètre restant {#validation}

Windows, 27/11/2026 : CyInstaller CLI/fenêtre et CyCodeManager compilés en production
localement, cibles de tests natifs désactivées. Le vrai Core installé démarre et
les appels snapshot/check/confirm du backend Manager fonctionnent. **23 contrôles
du moteur** couvrent les releases signées complètes, Setup hors ligne, refus d’un
dossier occupé, inventaire installé, panne réseau/cache, signature altérée,
téléchargement/application, conservation des préférences, démarrage échoué/retour
arrière, confirmation et fermeture normale du Manager/désinstallation avec données
retenues. Releases locales dans `CYI_SANDBOX` ; 0.1.8 est une version de métadonnées
d’essai utilisant les mêmes binaires. Aucune ancienne installation ni projet n’a été
modifié. Aucun workflow GitHub n’a été utilisé.

Les tests de données vérifient conflits de revue, profils, priorité des paramètres
de destination et propriété des configurations. Le vrai lecteur CyDoc EN/FR est
généré et vérifié en local. Setup signé hors ligne et ZIP restent locaux.

Conformément au choix du propriétaire, pas de validation visuelle après le refus
d’accès Computer Use à CyCodeManager. **Plus tard**, présentation des notes,
relance graphique et présentation du retour arrière restent non vérifiés. Aucun
paquet Linux/macOS, mise à jour en ligne d’une 0.1.7 publiée ni réputation de signature
Windows n’est revendiqué. Le canal en ligne nécessite la publication séparée de la
release signée complète. Pour reproduire la campagne isolée :

```text
python -B app/scripts/verify_cyinstaller.py --engine <moteur>/cyinstall.exe --payload <payload-complet-plat> --signing-key <dossier-prive>/publisher.key --work <nouveau-dossier-prive>
```

Cette commande installe/met à jour volontairement les binaires de production en
sandbox. Elle est explicite, hors vérification courante des sources. La copie
reste disponible pour une éventuelle validation visuelle ; la désinstaller avec
son propre moteur après usage.
