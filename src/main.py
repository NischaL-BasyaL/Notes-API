from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from database import engine, SessionLocal, metadata
from models import notes
from sqlalchemy import select, insert, update, delete
import databases

DATABASE_URL = "sqlite:///./notes.db"
db = databases.Database(DATABASE_URL)

app = FastAPI(title="Notes API")


class NoteCreate(BaseModel):
    title: str
    content: str | None = None


class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None
    completed: bool | None = None


@app.on_event("startup")
async def startup():
    await db.connect()
    metadata.create_all(bind=engine)


@app.on_event("shutdown")
async def shutdown():
    await db.disconnect()


@app.get("/notes")
async def read_notes():
    query = select(notes)
    return await db.fetch_all(query)


@app.post("/notes", status_code=201)
async def create_note(payload: NoteCreate):
    query = insert(notes).values(title=payload.title, content=payload.content)
    result = await db.execute(query)
    return {"id": result}


@app.get("/notes/{note_id}")
async def get_note(note_id: int):
    query = select(notes).where(notes.c.id == note_id)
    row = await db.fetch_one(query)
    if not row:
        raise HTTPException(status_code=404, detail="Note not found")
    return row


@app.put("/notes/{note_id}")
async def update_note(note_id: int, payload: NoteUpdate):
    query = update(notes).where(notes.c.id == note_id).values(
        **{k: v for k, v in payload.dict().items() if v is not None})
    await db.execute(query)
    return {"message": "updated"}


@app.delete("/notes/{note_id}")
async def delete_note(note_id: int):
    query = delete(notes).where(notes.c.id == note_id)
    await db.execute(query)
    return {"message": "deleted"}
