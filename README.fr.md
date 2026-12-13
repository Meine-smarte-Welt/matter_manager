| [🇩🇪<br>**Deutsch**](README.md) | [🇬🇧<br>**English**](README.en.md) | [🇳🇱<br>**Nederlands**](README.nl.md) | 🇫🇷<br>**Français** | [🇪🇸<br>**Español**](README.es.md) | [🇷🇸<br>**Српски**](README.sr.md) |
|:-:|:-:|:-:|:-:|:-:|:-:|

[![S'abonner sur YouTube](https://img.shields.io/badge/YouTube-S%27abonner-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@meinesmartewelt?sub_confirmation=1)
[![Facebook](https://img.shields.io/badge/Facebook-Suivre-1877F2?logo=facebook&logoColor=white)](https://www.facebook.com/meinesmartewelt)
[![Instagram](https://img.shields.io/badge/Instagram-Suivre-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/meinesmartewelt)
[![TikTok](https://img.shields.io/badge/TikTok-Suivre-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@meinesmartewelt)
[![Blog](https://img.shields.io/badge/Blog-Lire-3b6642)](https://meinesmartewelt.de)
[![Soutenir](https://img.shields.io/badge/Soutenir-Linktree-ed8c2a)](https://meinesmartewelt.de/linktree)

<p align="center"><img src="https://raw.githubusercontent.com/Meine-smarte-Welt/matter_manager/main/docs/images/matter-manager-banner.webp" alt="Matter Manager" width="420"></p>

# Matter Manager pour Home Assistant

Gérer les appareils Matter sans quitter Home Assistant : appareils, batteries, mises à jour de firmware, fabrics (multi-admin), bindings et Matter Server dans une carte de tableau de bord – en tant qu'intégration HACS. La structure et le design correspondent au [Zigbee2MQTT Manager](https://github.com/Meine-smarte-Welt/zigbee2mqtt_manager) : catégories avec icônes, listes en lignes, fenêtre de détail, sections en accordéon, éditeur graphique et couleurs librement ajustables.

📖 **Article détaillé avec guide et contexte (en allemand) :** [Matter Manager pour Home Assistant sur Meine smarte Welt](https://meinesmartewelt.de/matter-manager-home-assistant/)

## Captures d'écran

<table>
<tr>
<td align="center" valign="top"><img src="https://raw.githubusercontent.com/Meine-smarte-Welt/matter_manager/main/docs/images/screenshot-geraeteuebersicht.webp" alt="Vue d'ensemble des appareils avec puces de statistiques, recherche, tri et filtres" width="340"><br><sub>Vue d'ensemble des appareils avec puces de statistiques, recherche, tri et filtres</sub></td>
<td align="center" valign="top"><img src="https://raw.githubusercontent.com/Meine-smarte-Welt/matter_manager/main/docs/images/screenshot-karten-editor.webp" alt="Éditeur de carte avec bloc de version et catégories" width="340"><br><sub>Éditeur de carte avec bloc de version et catégories</sub></td>
</tr>
</table>

<sub>Les captures d'écran proviennent de la version 1.0.3.</sub>

## Sommaire

- [Nouveautés de la 1.3.1](#nouveautés-de-la-131)
- [Nouveautés de la 1.3.0](#nouveautés-de-la-130)
- [Fonctionnalités](#fonctionnalités)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [La carte](#la-carte)
- [Couleurs](#couleurs)
- [Services](#services)
- [Événements pour les automatisations](#événements-pour-les-automatisations)
- [Notification Center (optionnel)](#notification-center-optionnel)
- [Capteurs](#capteurs)
- [Affichage de la version et avis de mise à jour](#affichage-de-la-version-et-avis-de-mise-à-jour)
- [Paramètres de l'intégration](#paramètres-de-lintégration)
- [Sécurité](#sécurité)
- [Fonctions expérimentelles et retours](#fonctions-expérimentelles-et-retours)
- [Confidentialité](#confidentialité)
- [Limitations connues](#limitations-connues)
- [Dépannage](#dépannage)
- [Historique des versions](#historique-des-versions)
- [Intégrité des fichiers](#intégrité-des-fichiers-commentaires-de-hachage)

## Nouveautés de la 1.3.1

- **Vérifiées (plus expérimentales) :** carte réseau, affichage et commande des fonctions, images des appareils, suppression d'une connexion fabric, messages vers le Notification Center (retours « ça marche » pour 1.3.0, aucune erreur ouverte).
- Toujours expérimentales : liaisons, ajout d'appareil, partage vers un autre écosystème, entrée de la barre latérale, serbe.
- Testé uniquement avec des données de test et les retours de la communauté.

## Nouveautés de la 1.3.0

- **Retour directement depuis la carte :** chaque fonction pas encore confirmée porte le badge orange **« Expérimental »**. Survole-le avec la souris (touche-le sur mobile) : **✓** = fonctionne, **✕** = signaler un problème. Après ton retour, le badge disparaît à cet endroit – jusqu'à la prochaine version.
- **Catégorie « Paramètres »** (anciennement « Serveur », toujours la roue dentée) : nouvelle section **Retour et souhaits** avec « Donner un retour », « Proposer une idée », la liste de toutes les fonctions expérimentales et la section **« Meine smarte Welt »**. Les clés `show_bridge`, `color_icon_bridge` et `default_tab: bridge` restent inchangées.
- **Serbe** (latin et cyrillique) dans l'intégration, la carte et les textes du Notification Center – contribution de la pull request #9, merci ! Plus une version courte de ce README en serbe.
- **Notification Center désactivé par défaut :** rien n'est envoyé tant que tu ne l'actives pas sous **Paramètres → Notification Center** ou dans la boîte de dialogue **Configurer**. Si tu n'as jamais touché l'interrupteur, active-le une fois.
- **Corrigé :** en serbe (latin), la carte affichait le cyrillique, car la balise de langue `sr-Latn` était raccourcie en `sr`.
- La configuration et **Configurer** affichent une courte note sur l'abonnement YouTube et « Soutenir ».
- Testé uniquement avec des données simulées et dans un navigateur headless, pas sur du matériel réel.

## Fonctionnalités

La carte comporte huit catégories dans une barre d'icônes (sous environ 480 px de largeur de carte, uniquement les icônes). Chaque catégorie peut être affichée ou masquée individuellement.

| Catégorie | Fonctions |
|---|---|
| **Appareils** | Liste avec disponibilité, modèle, fabricant, force du signal (dBm), batterie, « vu pour la dernière fois » ; puces statistiques comme filtres (hors ligne / batterie faible / mises à jour) ; recherche ; tri ; **filtres** (statut, alimentation, signal, réseau, firmware, vu pour la dernière fois, écosystèmes, fabricant, nom de l'appareil, classe d'appareil) et **regroupement** par fabricant, nom de l'appareil ou classe d'appareil ; « Ajouter un appareil » |
| **Batterie** | Appareils sur batterie, niveau le plus bas en premier ; couleurs selon les seuils faible et critique ; les appareils sans pourcentage affichent l'état de charge (OK/avertissement/critique) |
| **Mises à jour** | Firmware installé vs. disponible ; « Tout rechercher » et « Tout installer l'une après l'autre » comme tâche d'arrière-plan avec progression et annulation |
| **Fonctions** | Fonctions expose de tous les appareils : **interrupteurs** (marche/arrêt) commutables directement dans la carte, plus des valeurs comme luminosité, température de couleur, température, humidité, pression, éclairement (lx), présence, état de serrure et de volet (lecture seule) ; filtre (Tous / Commutables / Allumés) ; un interrupteur reste verrouillé jusqu'au retour de l'appareil (pas de double clic) ; non commutable en cas d'erreur ou d'appareil hors ligne |
| **Fabrics** | Écosystèmes (Apple Home, Google Home, Alexa, …) auxquels les appareils sont connectés ; dissocier la connexion à un écosystème tiers |
| **Bindings** | Aperçu de toutes les liaisons d'appareils ; dissocier ; relier à nouveau dans la fenêtre de l'appareil |
| **Réseau** | Carte du réseau (nouveau en 1.2.0) : **Thread** (leader, routeurs, routeurs externes comme les border routers, appareils terminaux avec signal en dBm), **Wi-Fi** (par point d'accès) et **Ethernet**, avec zoom, glisser et listes de connexions ; un appui sur un nœud ouvre la fenêtre de l'appareil. Construite à partir des données de diagnostic que le Matter Server connaît déjà – aucune requête supplémentaire n'est envoyée aux appareils |
| **Paramètres** (engrenage, « Serveur » jusqu'à 1.2.0) | **Version de l'application** (intégration et carte, avec un avis coloré lors d'une nouvelle version), statut du Matter Server, ajouter un appareil (code d'installation), libellé du fabric, reconnecter, journal des événements, Notification Center (optionnel), **Retour et souhaits** avec la liste des fonctions expérimentales et « Meine smarte Welt » |

**Fenêtre de l'appareil** (appui sur une ligne) avec sections en accordéon : Informations · Commentaire (modifiable) · Renommer (avec la liste des entités HA concernées) · Firmware · Bindings · Fonctions · Entités (copie dans le presse-papiers pour automatisations et scripts) · Fabrics (y compris le partage avec un autre écosystème) · Diagnostic (vérifier la disponibilité, réinterroger) · Supprimer.

Autres points :

- **Puces Thread et Wi-Fi (nouveau en 1.2.0) :** Deux puces de statistiques de plus indiquent combien d'appareils fonctionnent en Thread ou en Wi-Fi et filtrent la liste d'un appui (une puce n'apparaît que s'il existe de tels appareils).
- **Équivalents Matter au lieu des termes Zigbee :** la disponibilité provient du Matter Server, la force du signal est une valeur RSSI en dBm (Wi-Fi ou Thread), les groupes sont remplacés par les fabrics, le « coordinateur » est le Matter Server.
- **Entrée propre dans la barre latérale (nouveau en 1.1.1) :** Matter Manager apparaît comme entrée à part dans la barre latérale de Home Assistant. Le nom est libre (par défaut « Matter Manager ») et se modifie dans la boîte de dialogue **Configurer** ; avec plusieurs entrées, chacune peut être nommée séparément. L'entrée peut aussi être masquée.
- **Appareils derrière des bridges** (p. ex. un bridge Hue) apparaissent séparément ; renommer et commuter des fonctions est possible, firmware, bindings et fabrics restent verrouillés.
- **Images d'appareils :** Une petite image de l'appareil apparaît à côté de chaque ligne et dans la fenêtre. Matter ne fournit pas d'images de produits ; la carte essaie donc successivement des noms d'image formés du numéro de pièce, du nom du produit et du modèle auprès de la bibliothèque d'images du projet Zigbee2MQTT (`https://www.zigbee2mqtt.io/images/devices/<modèle>.png`). Si tout échoue, l'icône par type d'appareil s'affiche. **Confidentialité :** votre navigateur (pas Home Assistant) demande les images à `zigbee2mqtt.io` et lui transmet ainsi le numéro de pièce ou le nom du produit des appareils. Avec `show_images: false`, rien n'est demandé ; `image_base` pointe vers votre propre serveur (p. ex. `/local/appareils`), `device_images` attribue des URL d'image propres à des appareils individuels (YAML uniquement).
- **Fonctions et presse-papiers :** Les interrupteurs ne sont commutés que par les commandes Matter « On »/« Off » du cluster OnOff. Les serrures ne peuvent volontairement pas être commandées. Dans la fenêtre, le bouton par entité (ou « Tout copier ») copie l'ID de l'entité dans le presse-papiers ; si l'accès est bloqué (p. ex. sans HTTPS), un champ de texte pour la copie manuelle apparaît.
- **Commentaires :** La fenêtre de l'appareil contient une section « Commentaire » pour ta propre note (jusqu'à 1000 caractères), modifiable et supprimable à tout moment. Elle est enregistrée dans le stockage de Home Assistant (pas dans l'appareil), peut être retrouvée par la recherche et n'apparaît pas dans le téléchargement de diagnostic. Seuls les administrateurs peuvent la modifier ; avec `read_only: true`, un commentaire existant est seulement affiché.
- **Cache :** « vu pour la dernière fois » et l'état des mises à jour survivent à un redémarrage.
- **Confirmation en deux clics** au lieu d'une boîte de dialogue du navigateur pour les actions risquées (supprimer, mettre à jour, reconnecter, dissocier).
- **Lecture seule :** `read_only: true` masque tous les éléments de commande qui modifient quelque chose (tablettes murales).
- **Zoom :** `zoom` met à l'échelle toute la carte.
- **Langues :** allemand, anglais, néerlandais, français et espagnol (intégration et carte, selon la langue de Home Assistant).
- **Téléchargement des diagnostics** avec noms et ID anonymisés.

## Prérequis

- Home Assistant **2025.6** ou plus récent
- Un **Matter Server** en cours d'exécution (p. ex. le module complémentaire « Matter Server » ou le conteneur `python-matter-server`) avec interface WebSocket, schéma d'API **8** ou plus récent
- L'intégration standard **Matter** est nécessaire pour les entités des appareils. Matter Manager utilise la même adresse de serveur et la propose automatiquement lors de la configuration.

## Installation

1. HACS → ⋮ → **Dépôts personnalisés** → URL de ce dépôt, catégorie **Intégration**
2. Installer « Matter Manager », redémarrer Home Assistant
3. **Paramètres → Appareils et services → Ajouter une intégration → Matter Manager**
4. Vérifier l'adresse du Matter Server (par défaut `ws://core-matter-server:5580/ws`) et choisir le seuil « batterie faible »

Manuellement : copier le dossier `custom_components/matter_manager` vers `<config>/custom_components/`.

## La carte

L'intégration fournit la carte et l'enregistre comme ressource Lovelace (persistée, avec `?v=<version>` contre les caches de navigateur obsolètes). Vous n'avez rien à ajouter manuellement. Si Lovelace fonctionne en mode YAML, ajoutez `/matter_manager/matter-manager-card.js` comme ressource de type `module`. Si vous avez configuré la version 1.0.1 en mode YAML, remplacez l'ancien chemin `/matter_manager_files/…` par celui-ci.

Ajouter la carte : **Modifier le tableau de bord → Ajouter une carte → « Matter Manager »**. L'éditeur graphique regroupe tous les paramètres dans des sections repliables (catégories, affichage avec colonnes, édition, couleurs). Aucun YAML n'est nécessaire, mais c'est possible :

```yaml
type: custom:matter-manager-card
title: Matter Manager         # vide ("") = aucun titre
# entry_id: abc123            # uniquement avec plusieurs entrées Matter Manager
show_devices: true
show_battery: true
show_updates: true
show_fabrics: true
show_bindings: true
show_network: true             # catégorie « Réseau » (carte du réseau)
show_functions: true
show_images: true             # images d'appareils (source : voir « Images d'appareils »)
# image_base: /local/appareils  # dossier d'images propre au lieu de zigbee2mqtt.io
show_bridge: true             # catégorie « Paramètres » (engrenage)
default_tab: devices          # devices | battery | updates | functions | fabrics | bindings | network | bridge
max_rows: 0                   # 0 = tout, sinon « afficher plus »
zoom: 1
show_stats: true
show_search: true
show_filter_bar: true         # sélection du tri
show_group_by: true           # sélection « Regrouper »
default_group_by: none        # none | vendor | model | class
show_filters: true            # zone de filtres (statut, batterie, signal, fabricant, …)
default_sort: name_asc        # name_asc | name_desc | battery_asc | signal_asc | last_seen_desc | last_seen_asc | ota
show_model: true
show_vendor: true
show_node_id: false
show_signal: true
show_battery_value: true
show_last_seen: true
read_only: false
show_pairing: true            # bouton « Ajouter un appareil »
```

Autres exemples : [`examples/`](examples/).

## Couleurs

Dans l'éditeur sous **Farben** (couleurs) ou via les clés `color_*`. Chaque valeur peut être hexadécimale (`#ff9800`), `rgb()`, `hsl()` ou `var(--...)`. Vide signifie valeur par défaut du thème. Les valeurs non valides sont ignorées. L'échantillon ouvre le sélecteur de couleur, le champ de texte accepte toute valeur CSS, « Réinitialiser toutes les couleurs » efface tout.

| Clé | Effet |
|---|---|
| `color_tab_active` | Onglet actif, boutons principaux |
| `color_success` | Bon : en ligne, bon signal, batterie pleine, à jour |
| `color_warning` | Avertissement : batterie faible, signal moyen, mise à jour en cours |
| `color_error` | Erreur : hors ligne, batterie critique, signal faible |
| `color_info` | Mise à jour disponible (firmware, nouvelle version de l'application) |
| `color_row_icon` | Toutes les icônes de liste (remplace les couleurs des catégories) |
| `color_live_banner` | Arrière-plan de la bannière (ajouter un appareil, tâche de firmware) |
| `color_icon_devices`, `_battery`, `_updates`, `_functions`, `_fabrics`, `_bindings`, `_bridge` | Icône de la catégorie – colore l'icône de l'onglet et les icônes des lignes |

Si `color_row_icon` est défini, cette couleur uniforme l'emporte.

## Services

Les deux services sont destinés aux automatisations. `entry_id` n'est nécessaire qu'en présence de plusieurs entrées.

```yaml
action: matter_manager.commission
data:
  code: "MT:Y.K9042C00KA0648G00"   # texte QR ou code à 11/21 chiffres
  network_only: false              # true = pas de Bluetooth
```

```yaml
action: matter_manager.check_updates
```

`check_updates` vérifie en arrière-plan les mises à jour de tous les appareils compatibles OTA, l'un après l'autre avec un intervalle.

## Événements pour les automatisations

Désactivable dans les options de l'intégration (« Déclencher les événements Home Assistant »). Au démarrage, seul l'état initial est enregistré, il n'y a donc pas de flot d'événements.

| Événement | Données |
|---|---|
| `matter_manager_device_offline` / `_device_online` | `name`, `node_id`, `id` |
| `matter_manager_battery_low` | `name`, `node_id`, `id`, `battery` – lors du passage sous le seuil (`battery` est vide si l'appareil ne signale qu'un état de charge) |
| `matter_manager_update_available` | `name`, `node_id`, `id`, `installed`, `latest` |
| `matter_manager_device_joined` / `_device_left` | `name`, `node_id` |

```yaml
triggers:
  - trigger: event
    event_type: matter_manager_battery_low
actions:
  - action: notify.mobile_app_handy
    data:
      message: "{{ trigger.event.data.name }} : batterie {{ trigger.event.data.battery }} %"
```

## Notification Center (optionnel)

Matter Manager peut envoyer des messages au **Notification Center**, un composant séparé qui les collecte, les trie par urgence et les distribue. La liaison est **optionnelle** : sans Notification Center, il ne se passe rien – ni erreur ni message dans le journal. Le transport est le bus d'événements de Home Assistant (interface « schéma 1 », pas de MQTT). Aucun identifiant n'est envoyé.

Tu règles cela sous **Paramètres (roue dentée) → Notification Center** ou dans la boîte de dialogue **Configurer** : un interrupteur principal et un interrupteur par type de message, triés par urgence (critique d'abord). Par défaut : depuis 1.3.0, l'interrupteur principal est **désactivé** – tu actives le Notification Center dans les paramètres. Les types de messages sont présélectionnés (tous activés). Les types désactivés ne sont pas envoyés ; le Notification Center ferme lui-même les messages ouverts de ce type. Si le Notification Center n'est pas installé, les interrupteurs restent utilisables et la carte l'indique. Avec `read_only: true`, les interrupteurs disparaissent.

| Type de message | Urgence | Quand | Se ferme |
|---|---|---|---|
| Serveur Matter injoignable | critique | connexion au serveur Matter perdue | quand il est de nouveau joignable |
| Batterie critique | critique | batterie sous le seuil critique | quand la valeur repasse au-dessus |
| Appareil hors ligne | avertissement | l'appareil est injoignable | quand il est de nouveau en ligne |
| Batterie faible | avertissement | batterie sous le seuil bas (mais pas critique) | quand la valeur repasse au-dessus |
| Mise à jour du firmware disponible | info | une mise à jour existe pour un appareil | quand il n'y en a plus |
| Nouvel appareil | info | appareil ajouté au serveur Matter | unique, reste jusqu'à acquittement |
| Appareil supprimé | info | appareil supprimé du serveur Matter | unique, reste jusqu'à acquittement |

À noter :

- Au démarrage, seul l'**état initial** est signalé (sans push), puis exactement un message par changement d'état. Les seuils de batterie existants des options s'appliquent ; il n'y a pas de nouveaux seuils.
- Chaque message porte l'appareil comme sujet (pour que le Notification Center puisse plus tard filtrer par appareil). L'intégration fournit les textes en sept langues (serbe cyrillique et latin, allemand, anglais, néerlandais, français, espagnol) une seule fois lors de l'enregistrement.
- Les événements Home Assistant `matter_manager_*` restent inchangés et indépendants.
- **État des tests :** La liaison a été testée avec un bus d'événements simulé et dans un navigateur sans interface, **pas avec un vrai Notification Center ni sur du matériel réel**.

## Capteurs

`Appareils`, `Appareils hors ligne`, `Appareils à batterie faible`, `Appareils à batterie critique`, `Mises à jour de firmware disponibles` et `Fabrics`. Les capteurs pour hors ligne, batterie et mises à jour portent la liste des appareils comme attribut.

## Affichage de la version et avis de mise à jour

La version installée figure à trois endroits : dans la carte sous **Paramètres (engrenage) → Version de l'application**, en haut de l'éditeur graphique de la carte et dans la boîte de dialogue **Configurer** de l'intégration. L'intégration interroge GitHub au démarrage puis toutes les 12 heures (`api.github.com`, dernière version publiée, à défaut le tag de version le plus élevé) pour savoir si une version plus récente a été publiée. Si c'est le cas, cela est mis en évidence par une couleur : bordure orange et avis dans la section, un « ↑ » orange sur l'icône d'engrenage, un encadré d'avertissement dans l'éditeur et un avis dans la boîte de dialogue Configurer. La mise à jour elle-même se fait comme d'habitude via HACS. **Vérifier maintenant** déclenche immédiatement l'interrogation. Si GitHub est inaccessible, « Vérification impossible » s'affiche ; la carte continue de fonctionner normalement.

Si les versions de la carte et de l'intégration diffèrent (cache de navigateur obsolète), cela est également signalé en orange.

## Paramètres de l'intégration

Sous **Configurer** (avec affichage de la version installée) : seuil « batterie faible », seuil « batterie critique » (doit être inférieur ou égal) et événements activés/désactivés, ainsi que **Afficher l'entrée dans la barre latérale** et **Nom dans la barre latérale** (40 caractères maximum, par défaut « Matter Manager »). **Reconfigurer** permet de modifier l'adresse du Matter Server.

La boîte de dialogue contient aussi **Envoyer des messages au Notification Center** (interrupteur principal) et **Types de messages à envoyer** (voir [Notification Center](#notification-center-optionnel)). Les modifications de ces deux réglages sont appliquées sans recharger l'intégration.

## Sécurité

Toutes les actions d'écriture (renommer, commentaires, supprimer, commuter des fonctions, firmware, bindings, fabrics, ajouter un appareil, reconnecter, vérification de version) et le chargement des détails de l'appareil sont limités aux **administrateurs** via WebSocket. Les saisies sont vérifiées par le backend (format du code d'installation, longueur du nom et du commentaire, appareils connus, impossibilité de supprimer son propre fabric). Lors de la création d'un binding, une entrée d'accès (ACL) n'est ajoutée sur l'appareil cible que si une entrée administrateur via CASE y existe déjà, afin que Home Assistant ne perde jamais l'accès. La carte échappe tous les textes ; les valeurs de couleur passent par une liste blanche. Le code d'installation affiché d'une fenêtre d'appairage ouverte n'est visible que par les administrateurs et n'est valable que cinq minutes. La commutation est limitée à marche/arrêt du cluster OnOff, la valeur doit être un booléen et l'appareil doit être joignable ; les serrures et toutes les autres fonctions sont en lecture seule. Les adresses d'image de `device_images` et `image_base` sont vérifiées contre les schémas dangereux (p. ex. `javascript:`). Le nom dans la barre latérale est affiché comme texte, jamais comme HTML, et limité à 40 caractères.

Les interrupteurs du Notification Center ne peuvent être modifiés par WebSocket que par un **administrateur** ; le type de message est vérifié par rapport à la liste des types connus. Les messages ne contiennent que des noms d'appareils et des valeurs comme le niveau de batterie.

## Fonctions expérimentelles et retours

Toutes les fonctions sont actives – tu n'as rien à activer d'abord. Ce qui n'est pas encore confirmé sur du matériel réel porte dans la carte le badge orange **« Expérimental »** avec une courte note. La liste complète avec des étapes de test concrètes se trouve dans **[EXPERIMENTELL.md](EXPERIMENTELL.md)** (en allemand) et dans la carte sous **Paramètres → Retour et souhaits**.

Quelque chose fonctionne chez toi (ou pas) ? Donne ton retour via **✓ / ✕** sur le badge, ouvre une [issue](https://github.com/Meine-smarte-Welt/matter_manager/issues) (avec la version de Home Assistant, l'appareil et la version de l'intégration, sans identifiants, adresses IP ni noms) ou utilise le [système de tickets](https://meinesmartewelt.de/meine-tickets) pour une aide individuelle. Un retour ne marque pas automatiquement une fonction comme « testée » – cela est décidé après le test.

## Confidentialité

- **Retours (depuis 1.3.0) :** la carte n'envoie rien d'elle-même. **✓** montre d'abord ce qui sera envoyé (projet, version, clé de la fonction, version de Home Assistant) et l'envoie après « Envoyer » à `https://feedback.meinesmartewelt.de/`. **✕**, « Donner un retour » et « Proposer une idée » ouvrent la page feedback.meinesmartewelt.de dans une fenêtre – **la page ne se charge qu'après un clic**, et rien n'est envoyé avant « Envoyer » sur la page. Aucun nom, ID d'entité, adresse ni journal n'est envoyé automatiquement.
- Les fonctions déjà évaluées dans cette version sont mémorisées dans tes **données utilisateur de Home Assistant** (clé `matter_manager_feedback`, par utilisateur, sur tous les appareils) – pas à l'extérieur.
- Les liens sous « Meine smarte Welt » (YouTube, Facebook, Instagram, TikTok, GitHub, blog, tickets, soutenir) ne s'ouvrent dans un nouvel onglet qu'après un clic.
- La vérification de version interroge `api.github.com` ; les images d'appareils viennent de `zigbee2mqtt.io` (désactivable, voir [Fonctionnalités](#fonctionnalités)).

## Limitations connues

- **La version 1.3.0 n'a été testée qu'avec des données simulées, un Matter Server simulé et une page de retour factice, pas sur du matériel réel.** Développée selon l'interface WebSocket documentée de python-matter-server. Ce qui n'est pas encore confirmé figure dans [EXPERIMENTELL.md](EXPERIMENTELL.md).
- **Boutons de retour :** la carte détecte qu'un signalement (✕) a été envoyé parce que la page de retour se recharge une seconde fois après l'envoi. Cela n'a pas été testé avec la vraie page feedback.meinesmartewelt.de.
- **Serbe :** traduction de la pull request #9, non vérifiée par moi. Les nouveaux textes de la 1.3.0 (expérimental, retours) et le README court ne sont pas relus par des locuteurs natifs.
- **Catégorie « Paramètres » :** l'apparence et l'affichage/masquage des catégories restent dans l'éditeur graphique de la carte, pas dans l'onglet lui-même.
- **Carte du réseau :** La structure est une **approximation** issue des tables de voisins (Thread) ou du point d'accès (Wi-Fi), pas un affichage exact des routes, et n'a été testée qu'avec des données simulées – **non testée sur du matériel réel**. Les routeurs apparaissent sur leur meilleur chemin vers le leader. Les routeurs externes (p. ex. border routers d'Apple ou de Google) n'apparaissent que s'ils figurent dans une table de voisins. Les appareils terminaux en veille sans table de voisins sont classés sous « Non attribués ». L'association d'un appareil à son adresse Thread suppose que le Matter Server fournisse l'adresse matérielle de l'interface (diagnostic général).
- **Notification Center :** La liaison n'a été testée qu'avec un bus d'événements simulé, pas avec un vrai Notification Center.
- **Barre latérale et champ de recherche :** le comportement du champ de recherche (le focus est conservé pendant la saisie, pas de raccourcis de Home Assistant) a été vérifié dans un Chromium sans interface, pas sur un téléphone ni dans l'application Home Assistant. L'entrée de la barre latérale n'a pas été testée sur un vrai Home Assistant.
- **Fabricant et nom de l'appareil** proviennent des données de base de l'appareil (nom du fabricant et nom du produit). Si le nom du produit commence par le nom du fabricant, celui-ci est retiré ; si le fabricant manque, il n'est reconnu que si un autre appareil indique le même nom de fabricant. Sans ces valeurs, l'appareil apparaît sous « Inconnu ». La classe d'appareil provient des types d'appareil des points de terminaison ; les appareils de type inconnu vont dans « Autres ». Les deux n'ont été vérifiés qu'avec des données simulées.
- **Les commandes Matter en écriture ne sont pas testées :** le format de `set_acl_entry`/`set_node_binding` (bindings), `commission_with_code`, `open_commissioning_window` et `remove_matter_fabric` peut varier selon la version du Matter Server. La fonction reste alors sans effet ou signale une erreur – les fonctions en lecture ne sont pas concernées.
- **Pas de groupes :** les groupes Zigbee n'ont pas d'équivalent Matter direct pour cette interface ; la catégorie s'appelle donc « Fabrics ».
- **Images d'appareils :** Le taux de réussite de la bibliothèque d'images pour les appareils Matter est inconnu ; les noms d'image sont des candidats, pas une correspondance garantie. Si une image manque, l'icône s'affiche. La récupération depuis `zigbee2mqtt.io` n'a pas pu être vérifiée dans l'environnement de développement.
- **Fonctions :** La lecture des attributs de fonction et la commande de commutation (`device_command` On/Off) n'ont été testées qu'avec des données simulées – **non testées sur du matériel réel**. Les valeurs des capteurs se rafraîchissent environ une fois par minute ; les appareils derrière un bridge peuvent désormais être commutés s'ils signalent OnOff. Avec `read_only: true`, interrupteurs et liste d'entités disparaissent.
- La force du signal n'existe que pour les appareils Wi-Fi et Thread (pour Thread : meilleur voisin). Les appareils derrière un bridge et les appareils Ethernet n'ont pas de valeur.
- Les appareils sur batterie (Thread, « en veille ») ne récupèrent souvent les mises à jour et les bindings qu'après plusieurs heures ou après un appui sur un bouton.
- L'aperçu des entités lors du renommage trouve les appareils via les identifiants de l'intégration Matter et peut rester vide dans certains cas particuliers.
- « Tout installer » attend jusqu'à deux heures par appareil la fin de la mise à jour.
- Les appareils récemment supprimés qui sont injoignables restent éventuellement enregistrés sur l'appareil et doivent être réinitialisés.

## Dépannage

- **Carte introuvable :** vider le cache du navigateur ; vérifier sous Paramètres → Tableaux de bord → Ressources si `/matter_manager/…` est présent (à ajouter manuellement en mode YAML).
- **« Matter Server non connecté » :** vérifier l'adresse sous **Reconfigurer**. La connexion est rétablie automatiquement ; avec **Paramètres → Maintenance → Reconnecter**, vous pouvez la forcer immédiatement.
- **« Version du Matter Server trop ancienne » :** mettre à jour le Matter Server (schéma d'API 8 ou plus récent).
- **Aucune valeur de signal :** seuls les appareils Wi-Fi et Thread la signalent ; certains appareils ne la fournissent pas.
- **« Aucune connexion à l'intégration » :** l'intégration est-elle chargée ? `entry_id` est-il correct ?
- **Deux entrées identiques dans la barre latérale :** avec plusieurs entrées Matter Manager, donnez à chacune un nom différent sous **Configurer → Nom dans la barre latérale**.
- Journaux : mettre `custom_components.matter_manager` sur `debug`.

## Historique des versions

| Version | Modification |
|---|---|
| **1.3.1** | Vérifiées : carte réseau, fonctions, images des appareils, suppression de fabric, Notification Center (plus expérimentales). |
| **1.3.0** | Nouveau : badge **« Expérimental »** avec ✓/✕ sur chaque fonction pas encore confirmée (disparaît après un retour jusqu'à la prochaine version), catégorie **« Paramètres »** (anciennement « Serveur ») avec « Donner un retour », « Proposer une idée », la liste des fonctions expérimentales et « Meine smarte Welt » ; **serbe** latin et cyrillique (pull request #9, avec le bon texte pour « Matter Server injoignable ») ; note abonnement et soutien dans la configuration et Configurer ; [EXPERIMENTELL.md](EXPERIMENTELL.md). Corrigé : `sr-Latn` était raccourci en `sr` dans la carte. Testé uniquement avec des données simulées et dans un navigateur headless, pas sur du matériel réel ; Notification Center désactivé par défaut. |
| **1.2.0** | Corrigé : **avec de nombreux appareils (testé avec 97), la liste remontait en haut chaque seconde**, ce qui empêchait de choisir un appareil en faisant défiler vers le bas. Cause : la carte se redessinait entièrement à chaque message du Matter Server et ramenait dans la vue, via `focus()`, un champ de sélection utilisé auparavant. La carte n'applique désormais que les différences (comme dans Zigbee2MQTT Manager 1.3.1), se redessine au plus toutes les 2 secondes et conserve la position de défilement et le focus. Nouveau : catégorie **Réseau** avec carte du réseau pour Thread, Wi-Fi et Ethernet (zoom, glisser, listes de connexions, `show_network`, `color_icon_network`) ; puces de statistiques **Thread** et **Wi-Fi** comme filtres. Testé uniquement avec des données simulées et dans un navigateur headless, pas sur du matériel réel |
| **1.1.1** | Nouveau : **entrée propre dans la barre latérale** avec un nom libre (par défaut « Matter Manager », 40 caractères maximum, désactivable) dans la boîte de dialogue Configurer ; avec plusieurs entrées, on n'obtient plus deux entrées identiques. **Espagnol** (intégration, carte, README). README avec drapeaux, captures d'écran et lien vers l'article de blog. Corrigé : dans le champ de recherche de la vue des appareils, la carte ne remplace plus le champ pendant la saisie – sur téléphone, le clavier ne se ferme plus après chaque lettre, sur ordinateur le champ garde le focus ; la lettre suivante n'atteint ainsi plus les raccourcis de Home Assistant (« e » = entités). Testé uniquement avec des données simulées et dans un navigateur sans interface, pas sur du matériel réel |
| **1.1.0** | Nouveau : **commentaires** dans la fenêtre de l'appareil (modifiables, interrogeables, modifiables uniquement par les administrateurs) ; liaison optionnelle avec le **Notification Center** (interface « schéma 1 » via le bus d'événements) : types de messages serveur injoignable, appareil hors ligne, batterie critique/faible, mise à jour du firmware, appareil nouveau/supprimé ; interrupteur principal et interrupteur par type de message dans la carte (Serveur → Notification Center) et dans la boîte de dialogue Configurer, triés par urgence. Corrigé : la saisie dans les champs de la carte (p. ex. « e » dans le champ du nom) ne déclenche plus les raccourcis clavier de Home Assistant comme la recherche d'entités. Modifié : le registre des appareils est interrogé sans `device_registry.devices`, supprimé à partir de Home Assistant 2027.9. Testé uniquement avec des données simulées, pas avec un vrai Notification Center ni sur du matériel réel |
| **1.0.3** | Nouveau : petites images d'appareils (candidats de la bibliothèque d'images Zigbee2MQTT, désactivables, dossier d'images propre possible), catégorie **Fonctions** avec interrupteurs marche/arrêt commutables et valeurs mesurées, sections Fonctions et Entités dans la fenêtre de l'appareil avec copie dans le presse-papiers. Nouvelles clés `show_functions`, `show_images`, `image_base`, `device_images`, `color_icon_functions`. Testé uniquement avec des données simulées et dans un navigateur headless, pas sur du matériel réel |
| **1.0.2** | Chemin de la ressource de la carte corrigé : `/matter_manager/matter-manager-card.js` au lieu de `/matter_manager_files/…` (les entrées existantes sont migrées automatiquement). Fabricant et nom de l'appareil sont lus dans la désignation du type. Nouveau : filtres et regroupement (fabricant, nom de l'appareil, classe d'appareil) comme dans le Zigbee2MQTT Manager. Français (pull request #1) |
| 1.0.1 | Première publication sur GitHub : nouvelle icône et logo, néerlandais (intégration et carte), README en trois langues |
| 1.0.0 | État interne avant la publication |

## Intégrité des fichiers (commentaires de hachage)

La première ligne de chaque fichier `.py`, `.js` et `.yaml` contient un hachage SHA-256 du reste du fichier. Cela permet de détecter une modification involontaire ou étrangère.

Les fichiers JSON n'ont pas de commentaires. Leurs hachages SHA-256 (sur le fichier complet, `sha256sum <fichier>`) :

| Fichier | SHA-256 |
|---|---|
| `hacs.json` | `e719b176c5b44ea120e0d895d0719225612e43ab3ca6f462f98793383909ff5a` |
| `custom_components/matter_manager/manifest.json` | `2b40557d8c8f679c1c3e845816fa318f2eb998f0b5f77b632b12a0a124505843` |
| `custom_components/matter_manager/strings.json` | `1d3ee393f334edcface7600ae5a149c79bc2e26389aca076a53acfecaa6ccbf2` |
| `custom_components/matter_manager/icons.json` | `6737652d58ff71ed9df9eecfde362f6a0f62d7b2b7243d985e1f06020e3c9eb5` |
| `custom_components/matter_manager/translations/de.json` | `1d3ee393f334edcface7600ae5a149c79bc2e26389aca076a53acfecaa6ccbf2` |
| `custom_components/matter_manager/translations/en.json` | `c6443c453232bba8004ef7600657ef43d4b700be1af229f93b1f5bd9a5807af4` |
| `custom_components/matter_manager/translations/nl.json` | `0971f5b1fe6281508a5658c77a2d535f10896281cf474f2560266ff84dd70e7d` |
| `custom_components/matter_manager/translations/fr.json` | `eebd5865a31f96464e56e853cc659ca88e7cba3a425bfea911f11796bdd26f16` |
| `custom_components/matter_manager/translations/es.json` | `f75a99ec006dfcf7d32a9754ef3e685115576bb97b7c907332870f712861e4d4` |
| `custom_components/matter_manager/translations/sr.json` | `d98bd80c91c5a69ca4de6c846a4c65d535035b96ca3b92e8d63db3031eba6c0f` |
| `custom_components/matter_manager/translations/sr-Latn.json` | `21b0179164efbd0dbedb72afb8c9f179c7087cb5abf015a5260f853f95ed0682` |

## Licence

MIT
