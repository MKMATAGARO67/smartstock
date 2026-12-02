# SmartStock — ML-Powered Inventory System

SWE2020-C Machine Learning & Big Data, Assignment 4.
Predicts each product's demand for the next 7 days and recommends how much to restock.

## Tech stack

| Layer       | Technology                       | Folder      | Port |
| ----------- | -------------------------------- | ----------- | ---- |
| ML service  | Python, scikit-learn, FastAPI    | `ml/`       | 8000 |
| Backend API | Node.js, Express, Prisma, SQLite | `backend/`  | 5000 |
| Frontend    | Next.js (React), Recharts        | `frontend/` | 3000 |

## Dataset

Kaggle — Store Item Demand Forecasting Challenge:
https://www.kaggle.com/c/demand-forecasting-kernels-only/data
Download `train.csv` into `ml/data/raw/` (it is git-ignored). A small sample is committed as `ml/data/sample.csv`.

## Team & branches

| Part                    | Owner                          | Branch                    |
| ----------------------- | ------------------------------ | ------------------------- |
| 1. Data & EDA           | Anne M. Magenta28                 | `feature/data-eda`        |
| 2. ML model & ML API    | _name_                         | `feature/ml-model`        |
| 3. Backend API          | _name_                         | `feature/backend-api`     |
| 4. Frontend             | _name_                         | `feature/frontend`        |
| 5. Testing & deployment | _name_                         | `feature/testing-deploy`  |
| 6. Integration Lead     | Michelle Matagaro MKMATAGARO67 | owns `develop` and `main` |

## Git workflow

1. `git clone <repo-url>` then `git checkout develop`
2. `git checkout -b feature/<your-part>`
3. Work only inside your own folder; commit often.
4. `git push -u origin feature/<your-part>`
5. Open a Pull Request into **develop** (never `main`). The Integration Lead reviews and merges.
6. Before opening a PR: `git fetch origin` then `git merge origin/develop` and fix any conflicts.

## Running locally

```bash
# ML service
cd ml && python -m venv venv && venv\Scripts\activate   # Mac: source venv/bin/activate
pip install -r requirements.txt
uvicorn api.main:app --port 8000

# Backend
cd backend && npm install && npm run dev

# Frontend
cd frontend && npm install && npm run dev
```

## Live demo

_Added by Part 5 after deployment._
