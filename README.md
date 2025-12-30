
# 🔐 GitSafeScan

GitSafeScan est un **outil éducatif de sécurité** permettant d’analyser des dépôts GitHub publics afin de détecter des **secrets potentiellement exposés** tels que des API keys, mots de passe, tokens ou clés cloud.

Ce projet vise à **sensibiliser les développeurs** aux mauvaises pratiques de gestion des secrets et à encourager une meilleure architecture applicative.

---

## 🎯 Objectifs du projet

* Détecter automatiquement des secrets exposés dans du code public
* Comprendre les risques liés aux fuites de clés et de tokens
* Illustrer des erreurs courantes de sécurité applicative (AppSec)
* Fournir des pistes de correction simples et pédagogiques

> ⚠️ GitSafeScan est un outil **préventif et éducatif**.
> Il n’est pas destiné à l’exploitation ou à l’abus de vulnérabilités.

---

## 🔍 Types de secrets détectés

GitSafeScan recherche notamment :

* 🔑 API Keys
* 🔐 Passwords
* ☁️ AWS Access Keys
* 🎫 Tokens
* 🧩 Secrets génériques (`secret=...`)

Les détections sont basées sur des **expressions régulières** adaptées aux formats les plus courants.

---

## 🧠 Exemple de risque détecté

```txt
[!] Secrets trouvés dans github.js : Secret, API Key
```

### Impact potentiel :

* Usurpation d’identité d’application (OAuth)
* Abus d’API
* Fuite indirecte de données
* Dégradation de la sécurité globale du projet

---

## 🛠️ Installation

### Prérequis

* Python 3.8+
* pip

### Dépendances

```bash
pip install requests
```

---

## 🚀 Utilisation

```bash
python github_secret_scanner.py <owner> <repository>
```

### Exemple

```bash
python github_secret_scanner.py Karim-onward GithubFinder
```

---

## 📂 Fonctionnement

1. Connexion à l’API GitHub
2. Récupération des fichiers du dépôt public
3. Analyse du contenu fichier par fichier
4. Détection de patterns sensibles
5. Affichage des résultats dans le terminal

---

## 🛡️ Bonnes pratiques recommandées

* ❌ Ne jamais stocker de secrets dans le code source
* ✅ Utiliser des variables d’environnement
* ✅ Mettre les appels API sensibles côté backend
* ✅ Limiter les permissions OAuth (scopes minimaux)
* 🔁 Révoquer et régénérer toute clé exposée

---

## ⚖️ Cadre légal et éthique

GitSafeScan :

* analyse uniquement des **dépôts publics**
* n’exploite aucune vulnérabilité
* ne stocke aucune donnée
* respecte les conditions d’utilisation de GitHub

L’utilisateur est responsable de l’usage qu’il fait de l’outil.

---

## 🎓 Cas d’usage

* Étudiants en cybersécurité
* Développeurs juniors
* Audits de code open‑source
* Sensibilisation à la sécurité applicative
* Projets pédagogiques / portfolio

---

## 📌 Limitations

* Faux positifs possibles
* Ne remplace pas un audit de sécurité complet
* Analyse uniquement le contenu texte

---

## 🧩 Améliorations possibles

* Analyse récursive des dossiers
* Génération de rapports (JSON / Markdown)
* Score de gravité par secret
* Support des tokens GitHub
* Mode scan organisation / utilisateur

---

## 📄 Licence

MIT License

---

## 👤 Auteur

Projet développé à des fins **éducatives et pédagogiques**.
Toute contribution ou amélioration est bienvenue.
