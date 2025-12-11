# ClassificationComparator

[![CI/CD](https://github.com/TahiryRa/ClassificationComparator/workflows/CI/CD%20Pipeline/badge.svg)](https://github.com/TahiryRa/ClassificationComparator/actions)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

ClassificationComparator est un outil professionnel et production-ready permettant de comparer les performances de différents modèles de machine learning (classification et régression) sur un même jeu de données.

## ✨ Fonctionnalités

- 🎯 **Modèles multiples** : Support de 13+ algorithmes de classification et 10+ de régression
- 📊 **Visualisations avancées** : Matrices de confusion, courbes ROC, graphiques de performance
- 🖥️ **Interfaces multiples** : CLI, GUI (PyQt5) et Web (Streamlit)
- 📁 **Formats variés** : Support CSV, LIBSVM, et datasets sklearn intégrés
- ⚙️ **Configuration flexible** : Prétraitement, scaling, gestion des valeurs manquantes
- 🐳 **Déploiement Docker** : Containerisation complète pour production
- 📈 **Export des résultats** : Métriques exportables en CSV
- 🔒 **Production-ready** : Tests, CI/CD, monitoring, logging

## 🚀 Installation Rapide

### Option 1: Docker (Recommandé pour production)

```bash
# Cloner le dépôt
git clone https://github.com/TahiryRa/ClassificationComparator.git
cd ClassificationComparator

# Déployer avec Docker
./deploy.sh
```

L'application sera disponible sur http://localhost:8501

### Option 2: Installation Python

```bash
# Cloner le dépôt
git clone https://github.com/TahiryRa/ClassificationComparator.git
cd ClassificationComparator

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt

# Ou installer le package
pip install -e .
```

### Option 3: Installation pour développement

```bash
# Installation avec dépendances de développement
pip install -r requirements-dev.txt

# Installer les pre-commit hooks
pre-commit install
```

## Utilisation

### Interface Web (Streamlit) 🌐

L'interface web offre une expérience moderne et interactive directement dans votre navigateur :

```bash
python main.py --web
```

Ou directement :

```bash
streamlit run web_gui.py
```

**Fonctionnalités de l'interface web :**
- Sélection intuitive des datasets et modèles
- Configuration des paramètres en temps réel
- Upload de fichiers CSV et LIBSVM
- Visualisation interactive des résultats
- Export des métriques
- Interface responsive et moderne

### Interface Graphique (PyQt5) 🖥️

Pour lancer l'interface graphique de bureau :

```bash
python main.py --gui
```

### Interface en Ligne de Commande (CLI) ⌨️

Pour utiliser l'interface en ligne de commande :

```bash
python main.py --dataset iris --model logreg --scaling standard --test_size 0.2
```

Exemples supplémentaires :

```bash
# Classification avec Random Forest
python main.py --dataset wine --model rf --scaling minmax --params n_estimators=100 max_depth=5

# Avec fichier CSV personnalisé
python main.py --dataset csv_comma --csv_path mon_dataset.csv --model knn --params n_neighbors=7

# Régression
python main.py --task regression --dataset csv_comma --csv_path data.csv --model linear
```

## Format attendu pour les fichiers CSV personnalisés

Le fichier CSV doit respecter le format suivant :

- La première ligne contient les noms des colonnes (en-têtes).
- La colonne cible (à prédire) doit être la dernière colonne du fichier.
- Les valeurs manquantes peuvent être laissées vides ou notées `NaN`.
- Exemple :

```csv
feature1,feature2,feature3,target
5.1,3.5,1.4,0
4.9,3.0,1.4,0
6.2,3.4,5.4,2
...
```

Veillez à ce que toutes les colonnes (sauf la cible) soient des variables explicatives numériques ou catégorielles compatibles avec les modèles de classification utilisés.

## 🐳 Déploiement en Production

### Docker Compose

```bash
# Démarrer tous les services
docker-compose up -d

# Voir les logs
docker-compose logs -f web

# Arrêter les services
docker-compose down
```

### Configuration de production

1. Copier le fichier d'exemple de configuration :
```bash
cp .env.example .env
```

2. Éditer `.env` avec vos paramètres :
```bash
APP_ENV=production
LOG_LEVEL=INFO
STREAMLIT_SERVER_PORT=8501
ENABLE_CACHE=true
```

3. Déployer :
```bash
./deploy.sh
```

Pour plus de détails, consultez le [Guide de Déploiement](DEPLOYMENT.md).

## 🏗️ Architecture

```
ClassificationComparator/
├── classifier_models/    # Modèles de classification
├── regressor_models/     # Modèles de régression
├── tests/               # Tests unitaires et d'intégration
├── .github/workflows/   # CI/CD pipelines
├── config.py            # Configuration centralisée
├── core.py              # Logique métier principale
├── data_loader.py       # Chargement des données
├── preprocessing.py     # Prétraitement des données
├── evaluation.py        # Métriques et évaluation
├── main.py              # Point d'entrée CLI
├── gui.py               # Interface PyQt5
├── web_gui.py           # Interface Streamlit
├── Dockerfile           # Image Docker
├── docker-compose.yml   # Orchestration Docker
└── deploy.sh            # Script de déploiement
```

## 🧪 Tests

```bash
# Exécuter tous les tests
pytest

# Tests avec couverture
pytest --cov=. --cov-report=html

# Tests d'un module spécifique
pytest tests/test_core.py

# Tests avec rapport détaillé
pytest -v
```

## 📝 Modèles Disponibles

### Classification
- Régression Logistique
- K-Nearest Neighbors (KNN)
- Arbres de Décision
- Random Forest
- Gradient Boosting
- XGBoost
- LightGBM
- CatBoost
- SVM
- Naive Bayes
- AdaBoost
- MLP Classifier
- Neural Network (PyTorch)

### Régression
- Régression Linéaire
- Ridge Regression
- Lasso Regression
- ElasticNet
- SVR
- Gradient Boosting Regressor
- XGBoost Regressor
- LightGBM Regressor
- CatBoost Regressor
- MLP Regressor

## 🤝 Contribution

Les contributions sont les bienvenues ! Consultez notre [Guide de Contribution](CONTRIBUTING.md).

1. Fork le projet
2. Créer une branche (`git checkout -b feature/AmazingFeature`)
3. Commit les changements (`git commit -m 'feat: Add AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📋 Prérequis Système

- **Python** : 3.8 ou supérieur
- **RAM** : 4GB minimum, 8GB recommandé
- **CPU** : 2+ cores recommandé
- **Espace disque** : 5GB+ pour les dépendances

## 🔐 Sécurité

- Tests de sécurité automatiques avec Bandit
- Scan des dépendances avec Safety
- Validation des entrées utilisateur
- Logs structurés pour audit
- Support HTTPS avec nginx

## 📚 Documentation

- [Guide de Déploiement](DEPLOYMENT.md) - Instructions détaillées de déploiement
- [Guide de Contribution](CONTRIBUTING.md) - Comment contribuer au projet
- [Exemples](examples.md) - Exemples d'utilisation
- [Changelog](CHANGELOG.md) - Historique des versions

## 🔧 Configuration Avancée

### Variables d'environnement

Voir `.env.example` pour toutes les options de configuration disponibles.

### Scaling et Performance

Pour production avec haute charge :
- Utilisez le cache activé (`ENABLE_CACHE=true`)
- Configurez les limites de ressources Docker
- Utilisez un reverse proxy (nginx) pour le load balancing
- Activez le rate limiting

## 📊 Monitoring et Logs

```bash
# Logs Docker
docker-compose logs -f web

# Logs applicatifs
tail -f logs/app.log

# Health check
curl http://localhost:8501/_stcore/health
```

## 🐛 Dépannage

Consultez la section Troubleshooting dans le [Guide de Déploiement](DEPLOYMENT.md).

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier [LICENSE](LICENSE) pour plus de détails.

## 👥 Auteurs

- **TahiryRa** - [GitHub](https://github.com/TahiryRa)

## 🙏 Remerciements

- scikit-learn pour les algorithmes de base
- Streamlit pour l'interface web moderne
- Toute la communauté open source

## 📞 Support

- 🐛 [Issues GitHub](https://github.com/TahiryRa/ClassificationComparator/issues)
- 📧 Email: support@example.com
- 💬 Discussions: [GitHub Discussions](https://github.com/TahiryRa/ClassificationComparator/discussions)

---

⭐ N'oubliez pas de mettre une étoile si ce projet vous a été utile !
