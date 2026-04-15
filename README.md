# AkshayaThulir

A full-stack training institute web application with a polished React UI, FastAPI backend, and MongoDB data persistence. Designed for dynamic content, API-driven pages, and modern training institute workflows.

## Tech Stack

| Layer      | Technology                      |
|------------|---------------------------------|
| Frontend   | React, Vite, Material UI, Axios |
| Backend    | FastAPI, Python, Pydantic       |
| Database   | MongoDB                         |
| Dev Tools  | Node.js, npm, Uvicorn           |

## Project Structure

```
AkshayaThulir/
├── app/
│   ├── app/
│   │   ├── package.json
│   │   ├── public/
│   │   └── src/
│   │       ├── App.js
│   │       ├── index.js
│   │       └── pages/
│   │           ├── Dashboard.jsx
│   │           ├── Courses.jsx
│   │           ├── Trainers.jsx
│   │           ├── Placements.jsx
│   │           ├── Certificates.jsx
│   │           ├── Profile.jsx
│   │           └── Sidebar.jsx
│   └── ...
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── model.py
│   ├── seed.py
│   ├── requirements.txt
│   └── routes/
│       ├── courses.py
│       ├── trainers.py
│       ├── placements.py
│       ├── certificates.py
│       ├── startups.py
│       ├── dashboard_routes.py
n│       └── ads.py
└── README.md
```

## Features

- Dynamic training institute dashboard and analytics
- Course catalog with real data and CRUD operations
- Trainer management and profile listings
- Placement summary and company placement tracking
- Certificate issuance and verification workflow
- Responsive UI with Material UI design
- Backend API integration with FastAPI
- MongoDB database persistence
- Ad section across all pages for promotion

## Setup Instructions

### Prerequisites

- Node.js and npm
- Python 3.11+
- MongoDB running locally
- Git

### Backend Setup

```bash
cd app/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Start the backend server:

```bash
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

The backend API will run at:

```text
http://127.0.0.1:8000
```

### Frontend Setup

```bash
cd app/app
npm install
npm start
```

The frontend will run at:

```text
http://localhost:3000
```

## Environment

- MongoDB connection is configured in `backend/database.py`
- Default backend API base URL is configured in `app/app/src/pages/api.js`
- Default admin email and sample data seeding are handled via `backend/seed.py`


## Contributing

1. Fork the repository
2. Create a new branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a pull request

