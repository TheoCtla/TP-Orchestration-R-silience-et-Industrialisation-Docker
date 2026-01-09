# Student Dashboard - Docker Stack

## Pré-requis

-  Docker
-  Docker Compose

## Installation

1. Cloner le dépôt :

```bash
git clone <url-du-depot>
cd dev_avec_docker-main
```

2. Créer le fichier d'environnement :

```bash
cp .env.example .env
```

3. Modifier le fichier `.env` avec un mot de passe sécurisé :

```
POSTGRES_PASSWORD=votre_mot_de_passe
POSTGRES_DB=postgres
```

## Lancement

```bash
docker compose up -d --build
```

## Accès

-  **Frontend** : http://localhost:8080
-  **API** : http://localhost:8000

## Architecture

```
┌─────────────┐     ┌─────────────┐
│   Frontend  │     │     API     │
│   (Nginx)   │     │  (FastAPI)  │
│   :8080     │     │   :8000     │
└─────────────┘     └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
        ┌─────▼─────┐ ┌────▼────┐
        │  Postgres │ │  Redis  │
        │   (DB)    │ │ (Cache) │
        └───────────┘ └─────────┘
```

## Services

| Service  | Port externe | Description                  |
| -------- | ------------ | ---------------------------- |
| frontend | 8080         | Serveur Nginx (SPA statique) |
| api      | 8000         | API FastAPI                  |
| db       | -            | PostgreSQL (réseau interne)  |
| redis    | -            | Redis (réseau interne)       |

## Arrêt

```bash
docker compose down
```

Pour supprimer les volumes (données) :

```bash
docker compose down -v
```

## Test de résilience

Couper Redis et vérifier que le dashboard fonctionne toujours :

```bash
docker compose stop redis
```

Le dashboard affiche les étudiants avec `views: null` en mode dégradé.
