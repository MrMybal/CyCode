---
id: core-manager
title: Gestionnaire, agents et mises à jour
description: Installer le skill, gérer les connexions et mettre à jour avec des paquets CyInstaller signés.
section: API et extensions
parent: core-installation
order: 263
sourceRevision: 6
---



Le gestionnaire des sources actuelles utilise **CyUI Core** dans une application
distincte du moteur. Il propose les vues agents/skills, dépendances et mises à
jour, en anglais/français, avec cinq thèmes, deux densités et adaptation au DPI.
Les préférences sont conservées par installation. Le Core reste sans interface.

## Dépendances privées {#dependencies}

La vue **Dépendances** détecte clangd, ripgrep, Git, CMake, .NET, clang-tidy et
lldb-dap sans les exécuter. Si clangd est absent, elle s’ouvre au premier état
chargé. Les autres outils facultatifs renvoient aux téléchargements officiels ;
leurs installateurs ne sont pas lancés automatiquement.

**Installer clangd pour Core** propose la version officielle Windows x64
**23.1.0** : **29 690 805 octets** à télécharger et **101 011 414 octets** extraits,
en-têtes intégrés et `LICENSE.TXT` compris. Le seul exécutable représente
51 872 768 octets. Vérifier la source, la destination et accepter la licence
Apache-2.0 WITH LLVM-exception avant de confirmer. CyMCPSDK fournit le
téléchargement vérifié en taille/SHA-256, la reprise, la progression et l’annulation.
Les chemins de l’archive sont contrôlés avant extraction, les fichiers avant sélection.

La destination est `<CyCodeCore>/dependencies/clangd/23.1.0/`, à côté de
`versions/`. `dependencies/clangd/current.json` sélectionne une version conservée
lors des mises à jour du Core. Aucun changement du PATH global, du registre ou
des installations LLVM existantes. `CYCODE_CLANGD` reste prioritaire ; sinon le
Core préfère cette version privée aux emplacements embarqués/PATH/système.
Recharger les clients MCP après changement de version. `language_status` distingue
désormais `executablePresent`/`requiresInstallation` d’un serveur en attente de
démarrage à la première requête. Un compilateur reste nécessaire pour compiler.

## Découverte MCP compacte {#mcp-profile}

Les nouvelles connexions utilisent **Outils à la demande (compact)** : cinq outils
CyMCPSDK découvrent et appellent toutes les opérations canoniques. **Catalogue
complet** sélectionne `direct-full` ; les connexions `code`/`full` existantes gardent
leurs enveloppes de jobs et droits au rafraîchissement. Rechercher une capacité,
charger uniquement son schéma, puis appeler `cy_tools_call` et réutiliser ce schéma.
Voir [l’intégration native](native-automation#operations) pour les paramètres,
les tâches durables, les morceaux, le cache, les notifications et les mesures.

## Agents et skills {#agents}

Ouvrir **CyCodeCore Manager** dans le menu Démarrer après installation de la 0.1.4.
Il remplace CyCodeUpdater. L’installateur ne demande plus de projet et ne configure
aucun agent ni skill personnel à lui seul.

1. Sélectionner une ou plusieurs applications et la portée projet/utilisateur.
2. Choisir le skill, le MCP ou les deux. Un skill personnel seul ne demande aucun
   projet. Une connexion MCP reste attachée à un dossier de projet précis.
3. Conserver la lecture seule ou autoriser explicitement édition et compilation.
   VCS, plugins et paramètres gardent leurs permissions distinctes.
4. Prévisualiser les chemins, puis appliquer. Les autres serveurs et paramètres
   restent intacts ; des sauvegardes privées précèdent les écritures.
5. Recharger/approuver la connexion dans le client. La présence d’un fichier ne
   prouve pas qu’un outil MCP a été chargé ou utilisé.

Le pont MCP utilise CyMCPSDK natif. Le lanceur attribue un dossier de jobs SDK
distinct à chaque hôte ; plusieurs clients et générations ne partagent pas les
données d’un runtime encore vivant. Le gestionnaire ne démarre pas Core pendant
la préparation ou l’application d’une configuration.

| Profil | MCP du projet | MCP personnel | Skill |
| --- | --- | --- | --- |
| Codex | `.codex/config.toml` | `~/.codex/config.toml` | `.agents/skills` ; l’ancien skill personnel géré dans `.codex/skills` est conservé |
| Claude Code | `.mcp.json` | `~/.claude.json` | `.claude/skills` |
| Cursor | `.cursor/mcp.json` | `~/.cursor/mcp.json` | `.cursor/skills` |
| VS Code / Copilot | `.mcp.json` | `~/.copilot/mcp-config.json` | `.github/skills` pour le projet, `~/.copilot/skills` personnel |
| VS Code Local, ancien format | `.vscode/mcp.json` | `%APPDATA%/Code/User/mcp.json` | mêmes emplacements de skills Copilot |
| Gemini CLI | `.gemini/settings.json` | `~/.gemini/settings.json` | `.gemini/skills` |
| Claude Desktop | indisponible | `%APPDATA%/Claude/claude_desktop_config.json` | pas d’installation locale de SKILL.md dans ce profil |

Codex utilise TOML ; VS Code Local utilise `servers`, les autres profils JSON
utilisent `mcpServers`. Claude Code et Copilot partagent l’entrée du projet dans
`.mcp.json`. Les commentaires JSONC et virgules finales du profil Local sont
préservés. La portée projet ignore un profil uniquement personnel en l’expliquant ;
elle n’écrit pas silencieusement une configuration globale.

Les emplacements de profils personnalisés, environnements distants et politiques
d’entreprise nécessitent une revue manuelle. Aucune règle d’approbation, de
confiance ou de filtrage d’outils n’est contournée.

**Actualiser les connexions gérées** prépare la migration vers le moteur sélectionné,
y compris pour les anciens reçus Codex. Une entrée modifiée ou non gérée est
conservée et signalée. Permissions et état désactivé sont retenus ; la migration
ne réécrit pas les skills personnalisés. **Retirer la connexion sélectionnée**
retire uniquement l’entrée MCP gérée, en conservant les autres paramètres et skills.

Reçus, sauvegardes et jobs sont privés dans les données locales utilisateur sous
`CyCodeCore/manager`, séparés par installation. Les sauvegardes peuvent contenir
des paramètres privés : elles ne font pas partie du dépôt ni des paquets.

## Mises à jour CyInstaller {#updates}

Voir le [guide d’installation, migration et mise à jour](cyinstaller.md#updates).
L’ancien updater par générations est historique (0.1.6).

## Vérification et limites {#validation}

La nouvelle fenêtre Windows/Direct3D 11 utilise CyUI, sa navigation clavier, ses
rôles de couleurs et ses dimensions adaptées au DPI. Compilation de production et
tests de fichiers/SDK sans processus natif sont distincts
de l’acceptation dans chaque application IA. Les connexions réelles des clients
Claude/Cursor/Copilot/Gemini et les fenêtres Linux/macOS ne sont pas revendiquées
comme testées. La validation visuelle et l’exécution de cette nouvelle interface
restent à faire. Les anciennes validations natives conservent leur provenance.

## Références des clients {#references}

Voir les formats officiels :
[Codex](https://learn.chatgpt.com/docs/build-skills),
[Claude MCP](https://code.claude.com/docs/en/mcp) et
[skills](https://code.claude.com/docs/en/skills),
[Cursor MCP](https://cursor.com/docs/mcp) et
[skills](https://cursor.com/help/customization/skills),
[VS Code MCP](https://code.visualstudio.com/docs/agents/reference/mcp-configuration) et
[skills](https://code.visualstudio.com/docs/agent-customization/agent-skills),
[Gemini MCP](https://geminicli.com/docs/tools/mcp-server/) et
[skills](https://geminicli.com/docs/cli/skills/).

## Accès MCP local {#access-profiles}

Le sélecteur **Profil MCP local** propose Free (défaut), Local contrôlé, Jeton seul et Protégé. L’actualisation conserve les profils explicites. Les connexions sans choix migrent vers Free ; les anciens droits lecture/édition explicites restent contrôlés. Le jeton HTTP est indépendant de la découverte compacte/complète. Voir [le tableau des profils](native-automation#access-profiles).
