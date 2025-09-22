from sqlalchemy import Table, Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from database import metadata

notes = Table(
    "notes",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("title", String(200), nullable=False),
    Column("content", String, nullable=True),
    Column("completed", Boolean, default=False),
    Column("created_at", DateTime, server_default=func.now())
)
