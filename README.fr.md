<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="https://github.com/MrMybal/CyCode/tree/main">Sources du Core natif</a><br>
      <a href="https://mrmybal.github.io/CyCode/Documentation.html#/fr/overview">Documentation · manuel HTML</a><br>
      <a href="https://github.com/MrMybal/CyCode">GitHub</a><br><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <img src="icons/CyCode.png" alt="CyCode Core" width="128">
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Licence du projet</sub><br><a href="LICENSE"><strong>MIT</strong></a></p>
      <p><sub>Paquet Core publié</sub><br><a href="https://github.com/MrMybal/CyCode/releases/tag/v0.1.10"><strong>0.1.10</strong></a><br><strong>PRÉVERSION DE DÉVELOPPEMENT</strong></p>
      <p><a href="https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-setup.exe"><strong>Installer CyCodeCore</strong></a><br><sub>Windows x64</sub><br><a href="https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-portable.zip">ZIP portable</a></p>
    </td>
  </tr>
</table>

<h1 align="center">CyCode Core</h1>

Un moteur de code natif C++20 pour les **agents IA, outils de développement et
éditeurs**. Les mêmes services de documents, de projets et de langage sont
accessibles par bibliothèque C++, service en ligne de commande persistant ou
registre CLI/MCP natif CyMCPSDK.

> **PRÉVERSION DE DÉVELOPPEMENT · Paquet Core 0.1.10**
>
> L’installateur et le ZIP Windows publiés concernent le Core autonome.
> La version 0.1.10 inclut CyMCPSDK 0.8.0, l’accès MCP local Free et quatre profils au choix, le catalogue de 257 opérations et les transactions natives communes.
> Consulter les [notes de version et limites connues](https://github.com/MrMybal/CyCode/releases/tag/v0.1.10).




**CyInstaller 0.1.0** gère installation, mises à jour et retour arrière en **mode GitHub** : dépôt configuré, HTTPS et SHA-256, sans clé de signature éditeur ni Windows Authenticode. [Guide de migration](https://mrmybal.github.io/CyCode/Documentation.html#/fr/cyinstaller).

Les nouvelles installations proposent un dossier nommé **CyCodeCore** et le Setup
permet de choisir un autre emplacement. Les paquets **0.1.10** incluent
le moteur natif mis à jour et validé localement ; les installations existantes gardent leur dossier, leurs
réglages et leur confiance. Une destination héritée occupée exige une sauvegarde
et une désinstallation/migration vérifiée avant le Setup ; aucun suffixe ajouté
ne contourne ce contrôle.

Téléchargements : [Setup Windows](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-setup.exe) · [Portable Windows](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-portable.zip) · [.run Ubuntu 24.04 x64](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-linux-x64-setup.run) · [.deb Linux](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-linux-x64.deb) · [Portable Linux](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-linux-x64-portable.zip).

Chaque portable contient son propre moteur de mise à jour et conserve ses réglages dans son dossier après déplacement. Le Manager graphique reste réservé à Windows ; Linux fournit le Core/MCP natif et son lanceur. Une ancienne installation Ed25519/root exige une migration manuelle séparée, jamais une baisse automatique de confiance.

## Un Core, des applications distinctes

| Projet | Rôle |
| --- | --- |
| **CyCode Core · ce dépôt** | Documents natifs, services de projets, analyse par les outils du compilateur, modifications protégées et automatisation sans interface. |
| [CyCodeIDE](https://github.com/MrMybal/CyCodeIDE) | IDE de bureau : fenêtres, panneaux, commandes et parcours d’édition graphique. |
| [CyCodeReader](https://github.com/MrMybal/CyCodeReader) | Éditeur autonome de texte/code utilisant le profil texte natif léger. |

**Sources actuelles :** `main` contient le Core natif autonome. Le développement
de l’interface de bureau appartient à CyCodeIDE, et celui de l’éditeur de texte
autonome à CyCodeReader. Les anciens téléchargements CyCode 0.2.x correspondent
à l’application de bureau précédente. Les sources ajoutent `CyCode::PagedText`,
lecture protégée par lignes/UTF-16, Enregistrer sous exclusif et récupération
paginée explicite après crash. Le catalogue canonique expose 257 opérations
publiques. Voir [les grands textes et projets](https://mrmybal.github.io/CyCode/Documentation.html#/fr/large-projects),
[l’analyse persistante](https://mrmybal.github.io/CyCode/Documentation.html#/fr/analysis-progress) et
[l’intégration native](app/Docs/CoreExtraction.md). Le paquet Windows 0.1.10 provient de ces sources natives maintenues.
Installer et reconnecter un client restent distincts de la mise à jour des sources.

Le Core fonctionne sans CyUI, SDL, ImGui, OpenGL ni fenêtre d’IDE. Les applications
choisissent les services nécessaires ; le profil texte autonome ne démarre pas
les services de projet ou de langage.

## Ce que permet le Core

- **Explorer le code** : rechercher des fichiers et du texte, puis interroger
  définitions, références, symboles et diagnostics via un serveur de langage configuré.
- **Travailler sur de vrais projets** : utiliser les adaptateurs CMake,
  MSBuild/solutions Visual Studio et Unreal avec la véritable chaîne d’outils et
  le contexte de compilation du projet.
- **Examiner les changements avant application** : préparer des modifications
  protégées par révision, prévisualiser les transactions multifichiers,
  appliquer/annuler puis enregistrer explicitement. La récupération et les
  contrôles de conflit disque préservent la gestion des documents actifs.
- **Automatiser les services de développement** : exposer compilation, débogage
  DAP, contrôle de versions et plugins natifs à une application ou à un agent
  autorisé. Les capacités dépendent des outils installés et du fournisseur choisi.
- **Intégrer les composants utiles** : `CyCode::Core` pour les projets,
  `CyCode::TextSession` / `TextBridge` pour le texte autonome, ou les composants
  natifs `Files`, `Snippets`, `PagedText`, `Process`, `Transport` et `Protocol`.

Compilateurs, clangd/autres serveurs de langage, adaptateurs de débogage et clients
de contrôle de versions restent des prérequis externes. Les plugins natifs
exécutent du code de confiance. La couverture sémantique dépend des véritables
commandes de compilation et des en-têtes générés ; la couverture exhaustive
d’Unreal et l’équivalence avec Rider/CLion ne sont pas établies. Le travail sur
les grands projets est documenté séparément ; la campagne complète Unreal reste inachevée.

---

## Installation

1. [Télécharger l’installateur CyCodeCore pour Windows x64](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-setup.exe) et installer
   pour l’utilisateur actuel. Aucun compte administrateur ni Python système n’est nécessaire.
2. Ouvrir **CyCodeCore Manager** pour installer le skill, configurer les clients IA
   et gérer les mises à jour. Setup utilise CyInstaller ; enregistrez le travail et fermez normalement les clients avant remplacement.
   La vérification à l’ouverture de Windows reste une option distincte, décochée par défaut.
3. Pour une installation portable, [extraire le ZIP complet](https://github.com/MrMybal/CyCode/releases/download/v0.1.10/CyCodeCore-0.1.10-win-x64-portable.zip).
   Conserver le runtime, `app/`, les outils, notices et documentation à côté du moteur.

Le paquet complet inclut le CLI natif, le runtime MSVC local, l’environnement
CyMCPSDK natif, la bibliothèque standard CPython pour le Manager, ripgrep, le skill `cycode-core` pour les agents et
le lecteur CyDoc hors ligne anglais/français. La vérification utilise GitHub, HTTPS et SHA-256, sans signature Authenticode.
La distribution cible Windows x64 et Ubuntu 24.04 x64. macOS et les autres distributions restent à valider. Voir le
[guide d’installation et de mise à jour](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-installation/distribution).

### Connecter un agent IA

Ouvrir **CyCodeCore Manager > Agents et skills**. Choisir Codex, Claude Code,
Cursor, VS Code/Copilot, Gemini CLI ou le profil MCP Claude Desktop, puis la portée
personnelle/projet et le skill et/ou MCP. Prévisualiser les chemins avant application.
Une connexion MCP reste liée à un projet existant. Le profil est **Free**
par défaut : l’adresse HTTP locale suffit pour appeler toutes les opérations exposées.
Local contrôlé, Jeton seul et Protégé restent disponibles. Recharger le client ensuite.

### Ce que l’IA peut utiliser

La connexion MCP par défaut expose **six outils passerelles, dont Code Mode embarqué**, donnant accès
aux **257 opérations canoniques** : recherche indexée, symboles, documents ouverts,
diagnostics, modifications contrôlées, compilation, tests, débogage, contrôle de
versions et extensions. `cy_tools_search` recherche une capacité,
`cy_tools_describe` charge son schéma et `cy_tools_call` l’exécute. Les gros
résultats restent lisibles intégralement par ressources privées et morceaux.

L’hôte choisit le projet et le profil d’accès. Free autorise les opérations enregistrées ;
les profils contrôlés gardent les droits d’édition, processus, VCS, plugins et paramètres.
Arguments, révisions et fichiers restent validés. Les serveurs de langage et outils de compilation/débogage nécessaires
doivent être installés. Aucun tchat n’est ajouté au Core.
[Guide CLI/MCP natif](https://mrmybal.github.io/CyCode/Documentation.html#/fr/native-automation).

Le [guide du gestionnaire](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-manager) explique les profils, la
migration des configurations gérées et les mises à jour versionnées. Le
[guide des agents](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-agents) conserve la configuration stdio manuelle,
les permissions, les jobs et le service partagé de l’IDE. Le script historique
`install_core_agents.py` reste disponible dans le moteur sélectionné pour Codex.

## Documentation

Le manuel utilise **CyDoc 0.2.0**, avec des éditions anglaise et française complètes.

- [Présentation](https://mrmybal.github.io/CyCode/Documentation.html#/fr/overview) · [Première recherche indexée](https://mrmybal.github.io/CyCode/Documentation.html#/fr/quickstart/first-work).
- [Installer et mettre à jour](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-installation/distribution) · [Connecter un client](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-agents/connect).
- [Dépannage](https://mrmybal.github.io/CyCode/Documentation.html#/fr/troubleshooting/start) · [Référence publique des opérations](https://mrmybal.github.io/CyCode/Documentation.html#/fr/api-links/contract).

Le paquet hors ligne ouvre directement `app/Documentation/Documentation.html`
avec son `DocData/` complet, sans serveur ni Internet. Les contrôles du lecteur,
schémas de composants et distinctions Core/applications hôtes y sont expliqués.
Les consignes IA restent séparées dans `Documentation/DocAI.md`, sans page de
navigation/recherche utilisateur. Régénération locale : `python -B app/scripts/build_documentation.py`.
Cette mise à jour source ne déploie pas le lecteur public et ne remplace pas les binaires publiés.

## Sources, compilation et intégration

Les sources intègrent **CyMCPSDK 0.8.0** et la découverte MCP locale publique ; le build demande les fichiers de développement libcurl avec TLS. Voir [l’automatisation native](https://mrmybal.github.io/CyCode/Documentation.html#/fr/native-automation).

<details>
<summary>Compiler le Core natif sans dépendances graphiques</summary>

Prérequis : Git, Python 3.11+, CMake 3.24+ et un compilateur C++20. Les projets
Windows demandent les outils Visual Studio/MSBuild correspondants. Les
dépendances des sources sont épinglées ; les chaînes d’outils de langage ont
leurs propres prérequis.

```sh
git clone --branch main https://github.com/MrMybal/CyCode.git
cd CyCode
python app/scripts/fetch_dependencies.py --core-only
cmake -S . -B runtime/core -DBUILD_TESTING=OFF
cmake --build runtime/core --config Release --target cycode_cli
```

Utiliser le tag `v0.1.10` pour reproduire les sources de la préversion publiée.
Les builds ordinaires ne lancent ni tests natifs ni application. GitHub Actions
reste désactivé. Le [guide d’intégration native](https://github.com/MrMybal/CyCode/blob/main/app/Docs/CoreExtraction.md)
décrit les composants, l’intégration et le service persistant stdio/loopback.
L’API source ne constitue pas une ABI binaire C++ stable.

</details>

## Documentation

Le [manuel HTML français](https://mrmybal.github.io/CyCode/Documentation.html#/fr/overview)
conserve le lecteur CyDoc, la recherche, les images et le choix de langue. Le
manuel des applications hébergé contient des éléments de l’ancien IDE ; utiliser
les guides actuels d’[installation du Core](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-installation/distribution),
d’[intégration native](https://github.com/MrMybal/CyCode/blob/main/app/Docs/CoreExtraction.md) et le
[catalogue des méthodes](https://github.com/MrMybal/CyCode/blob/main/app/MCPMethods.json) pour le moteur publié.
Le lecteur du paquet complet s’ouvre aussi localement par `file://`, sans serveur.

---

## Licence

**Les sources originales, la documentation et les exemples de CyCode utilisent
la [MIT](LICENSE) (`MIT`).** Voir [COPYRIGHT](COPYRIGHT).
Les dépendances conservent leurs propres conditions.

### Core natif et SDK/runtime optionnels

| Bibliothèque · sources | Licence · texte | Utilisation / périmètre |
| --- | --- | --- |
| [nlohmann/json](https://github.com/nlohmann/json) | [MIT](https://github.com/MrMybal/CyCode/blob/main/app/licenses/nlohmann-json.txt) | Modèles et protocoles JSON natifs. |
| [TinyXML2](https://github.com/leethomason/tinyxml2) | [zlib](https://github.com/MrMybal/CyCode/blob/main/app/licenses/TinyXML2.txt) | Projets et données de fournisseurs XML. |
| [Monocypher](https://monocypher.org/) | [BSD-2-Clause OR CC0-1.0](https://github.com/MrMybal/CyCode/blob/main/app/licenses/Monocypher.txt) | Primitives cryptographiques et vérification des paquets de plugins natifs. |
| [PCRE2](https://github.com/PCRE2Project/pcre2) | [BSD-3-Clause WITH PCRE2-exception](https://github.com/MrMybal/CyCode/blob/main/app/licenses/PCRE2.txt) | Transformations de snippets par expressions régulières dans le profil projet. |
| [utf8proc](https://github.com/JuliaStrings/utf8proc) | [MIT + conditions des données Unicode](https://github.com/MrMybal/CyCode/blob/main/app/licenses/utf8proc.txt) | Conversion de casse Unicode des snippets. |
| [libvterm](https://www.leonerd.org.uk/code/libvterm/) | [MIT](https://github.com/MrMybal/CyCode/blob/main/app/licenses/libvterm.txt) | Modèle de terminal dans le profil projet. |
| [CyMCPSDK](https://github.com/MrMybal/CyMCPSDK) | [MIT](app/licenses/CyMCPSDK.txt) | Native registry, policies, MCP, resources and HTTP. |

Le paquet Windows complet conserve aussi les notices PSF et des composants de
CPython ainsi que les [conditions MIT OR Unlicense de ripgrep](https://github.com/BurntSushi/ripgrep/blob/15.2.0/COPYING).
Les serveurs de langage et adaptateurs optionnels ont leurs propres licences.
Le lecteur [CyDoc](https://github.com/MrMybal/CyDoc) embarqué utilise MIT ; ses
outils de génération et notices des médias sont indexés dans les
[notices tierces](https://github.com/MrMybal/CyCode/blob/main/app/THIRD_PARTY_NOTICES.md).

[CyUI](https://github.com/MrMybal/CyUI) conserve sa [licence MIT](app/licenses/CyUI.txt).
Les dépendances graphiques comme CyUI, Dear ImGui et SDL concernent les
applications de bureau et l’arborescence historique ; elles ne sont pas
nécessaires à la compilation du Core natif. Le tableau est un index des
composants et ne remplace pas les notices complètes.

## Références

- [Version publiée du Core et empreintes](https://github.com/MrMybal/CyCode/releases/tag/v0.1.10) · [Toutes les versions](https://github.com/MrMybal/CyCode/releases).
- [Sources du Core natif](https://github.com/MrMybal/CyCode/tree/main) · [Suivi des problèmes](https://github.com/MrMybal/CyCode/issues).
- [CyCodeIDE](https://github.com/MrMybal/CyCodeIDE) · [CyCodeReader](https://github.com/MrMybal/CyCodeReader).
- [Manuel français](https://mrmybal.github.io/CyCode/Documentation.html#/fr/overview) · [English manual](https://mrmybal.github.io/CyCode/Documentation.html#/en/overview).

<details>
<summary><strong>AI Usage</strong></summary>

- [Commencer ici : instructions du projet Core](https://github.com/MrMybal/CyCode/blob/main/app/AGENTS.md) — responsabilités et conventions du dépôt.
- [Guide des agents](https://github.com/MrMybal/CyCode/blob/main/app/skills/cycode-core/SKILL.md) — démarrage persistant, contexte du compilateur, jobs MCP et changements protégés.
- [Installer et mettre à jour](https://mrmybal.github.io/CyCode/Documentation.html#/fr/core-installation/distribution) — paquets, skills et enregistrement des projets.
- [Intégrer la bibliothèque native](https://github.com/MrMybal/CyCode/blob/main/app/Docs/CoreExtraction.md) — composants, API source et périmètre des validations.
- [Schémas des opérations](https://github.com/MrMybal/CyCode/blob/main/app/MCPMethods.json) — opérations prises en charge et leurs véritables contrats.

</details>

### Capacités SDK actuelles

La version 0.1.10 active par défaut les outils à la demande par catégories, le grep natif avec pagination privée, Code Mode QuickJS-NG embarqué et l’index documentaire à chargement différé. Free reste le défaut ; les autres profils enregistrés et les transactions natives sont conservés. [Guide et configuration](app/Docs/NativeAutomation.md#sdk080). Utiliser `--no-mcp-code-mode` ou `--no-mcp-documentation` pour désactiver l’une de ces capacités ; `--no-code-mode` permet de compiler sans JavaScript. Aucun tchat ni runtime Node.js n’est ajouté au Core. Les contenus documentaires et le catalogue complet ne sont pas chargés dans le contexte de l’agent au démarrage.
