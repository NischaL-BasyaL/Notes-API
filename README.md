**Overview**

A lightweight FastAPI app for managing notes. Provides CRUD functionality with automatic Swagger documentation.

**Features**

-CRUD endpoints for notes

-SQLite database (via SQLAlchemy)

-Auto-generated docs at /docs

**Tech Stack**

-Python, FastAPI

-SQLAlchemy

-SQLite

**Installation**

git clone <repo-url>
cd notes-api
pip install -r requirements.txt
uvicorn src.main:app --reload

<details>
  <summary>API Endpoints</summary>

GET     /notes                → List all notes  
POST    /notes                → Create a note  
GET     /notes/{id}           → Retrieve a note  
PUT     /notes/{id}           → Update a note  
DELETE  /notes/{id}           → Delete a note  

</details>
