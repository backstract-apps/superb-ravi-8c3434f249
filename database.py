

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-0e76be790abd44978d91c58569435173-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ4NTA5NzksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQzZDVjLTk4MDEtNzY5Mi05MWE4LTc0MjcxMTFjMWRhMiJdfSwicnciOnsibnMiOlsiMDE5ZDNkNWMtOTgwMS03NjkyLTkxYTgtNzQyNzExMWMxZGEyIl19fSwicmlkIjoiNzhiZmI2ZGQtYjNkYS00YjQ4LTkyNmYtNTk4NDA2M2NhZTQxIn0.RDUs3U8pJphSA8uh7NKGZJvf_SDoSwKb5vQYTtYfFSmOhVMAKEJIqlGzNeMiOO9cu0aKyIWkAtWoWE6uwJSVDw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

