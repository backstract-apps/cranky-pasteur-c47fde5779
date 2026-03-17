

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-4b81795cbd584184b23405f2b15b817b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzM3NDkxMjMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWNmYmFmLTlhMDEtN2Y2Zi1iZjI3LWI0YzRkNDEzYjZlMCJdfSwicnciOnsibnMiOlsiMDE5Y2ZiYWYtOWEwMS03ZjZmLWJmMjctYjRjNGQ0MTNiNmUwIl19fSwicmlkIjoiZmYxOTU5ZDUtY2RlYS00YmI3LWJkMmUtMzg4NDNmMTMyMWRmIn0.RgxnRcIX2NspttjrFSs-0V_kUKVBdxsAzxmGWT4FXSFrCP_xy7ZwcNteYxAxSHuLQu_ka9Iqb6V8g0H3MY0_Bw",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

