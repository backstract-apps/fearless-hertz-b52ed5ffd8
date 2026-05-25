

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-be210ea4513749a8be44192ad67566ed-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzk3MDQ2NjEsInAiOnsicm9hIjp7Im5zIjpbIjAxOWU1ZWE5LWZhMDEtN2FkOC1iMzIxLTNiNjNmNjYxZTY4YSJdfSwicnciOnsibnMiOlsiMDE5ZTVlYTktZmEwMS03YWQ4LWIzMjEtM2I2M2Y2NjFlNjhhIl19fSwicmlkIjoiYTczZmI1MTctODk0MC00NjJiLTg0ZTAtMzRlNDVlNDRmOGFkIn0.eiLd4wVt2wo2SUlOhSE-PHB4hiQRUx8uelYlVa9V0tVmu9yPaV23EClpU_agkg-_c4Db-Hx5Xug2urmv38ZrDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

