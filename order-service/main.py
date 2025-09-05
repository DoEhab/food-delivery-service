# main.py
from fastapi import FastAPI
import models, database
from routes import orders  # 👈 import your new router

app = FastAPI()


# Create tables on startup
@app.on_event("startup")
def startup():
    models.Base.metadata.create_all(bind=database.engine)


# Register routes
app.include_router(orders.router)
