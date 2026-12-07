# Plateforme de Support Client Intelligent

**Machine Learning | IA Générative | MLOps | DevOps**

## 1. Présentation du projet

Ce projet consiste à développer une plateforme intelligente de support client pour une entreprise fictive proposant des services par abonnement (télécommunications et Internet).

L'objectif est d'automatiser le traitement des demandes clients grâce au Machine Learning et à l'intelligence artificielle générative, tout en assurant le suivi, le déploiement et la surveillance des modèles.

La plateforme permettra aux agents de support de traiter les tickets plus rapidement et d'améliorer la satisfaction des clients.

## 2. Objectifs du projet

- Automatiser la classification des tickets de support.
- Détecter automatiquement le niveau d'urgence des demandes.
- Prédire le risque de résiliation des clients (Customer Churn).
- Générer des réponses pertinentes à partir d'une FAQ grâce au RAG.
- Produire automatiquement des résumés des tickets.
- Industrialiser les modèles avec une approche MLOps et DevOps.

## 3. Fonctionnalités principales

| Module | Description |
|---|---|
| Classification des tickets | Prédiction de la catégorie du ticket. |
| Détection d'urgence | Identification du niveau de priorité. |
| Prédiction du Churn | Estimation du risque de départ du client. |
| Système RAG | Recherche dans la FAQ et suggestion de réponses avec sources. |
| Résumé automatique | Génération d'un résumé du ticket. |
| Interface utilisateur | Interface Streamlit pour les agents de support. |
| API REST | Exposition des fonctionnalités avec FastAPI. |
| Monitoring | Surveillance des performances et détection de dérive. |

## 4. Technologies utilisées

**Langage et Machine Learning :**
- Python 3.11
- Pandas, NumPy
- Scikit-learn
- XGBoost
- PyTorch
- Hugging Face Transformers

**IA générative et RAG :**
- LangChain
- ChromaDB
- Sentence Transformers
- Ollama

**Backend et interface :**
- FastAPI
- Streamlit
- PostgreSQL

**MLOps et DevOps :**
- MLflow
- DVC
- Docker et Docker Compose
- Git et GitHub
- GitHub Actions
- Pytest et Ruff
- Prometheus et Grafana
- Evidently

## 5. Sources de données

Les principales sources envisagées sont :

- **Telco Customer Churn (IBM)** : informations sur les clients et leur comportement de résiliation.
- **Bitext Customer Support Dataset** : demandes clients, catégories, intentions et réponses.
- **Customer Support on Twitter** : conversations clients pour tester la robustesse des modèles.
- **Banking77** : dataset complémentaire pour expérimenter la classification des intentions.

Les données seront vérifiées, nettoyées et préparées avant leur utilisation. La liaison entre les tickets et les profils clients sera simulée et documentée.

## 6. Architecture du projet

```text
support-client-intelligent/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── faq/
├── notebooks/
├── prompts/
│   ├── v1/
│   └── v2/
│
├── src/
│   ├── data/
│   ├── models/
│   ├── rag/
│   ├── api/
│   └── ui/
│
├── tests/
├── monitoring/
├── .github/
│   └── workflows/
│
├── Dockerfile
├── docker-compose.yml
├── dvc.yaml
├── params.yaml
├── Makefile
├── .gitignore
└── README.md
```

## 7. Installation et démarrage

Le projet utilise Python 3.11.

Cloner le dépôt :

```bash
git clone https://github.com/cellHiba/support-client-intelligent.git
cd support-client-intelligent
```

Créer un environnement virtuel :

```bash
python3 -m venv venv
source venv/bin/activate
```

Installer les dépendances (après création du fichier requirements.txt) :

```bash
pip install -r requirements.txt
```

Lancer la plateforme avec Docker Compose (après configuration des services) :

```bash
docker compose up --build
```

## 9. État du projet

🚧 Projet en cours de développement.

Les fonctionnalités seront développées progressivement selon les différentes phases du cahier des charges.
## Integration continue

Le projet utilise Jenkins pour automatiser
la verification du code et l'execution des tests.
