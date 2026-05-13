from fastapi import FastAPI
from app.api.routers import clients, dashboard

def create_api()->FastAPI:
    app = FastAPI(title='AXIS 3D API')
    app.include_router(clients.router, prefix='/api/clients', tags=['clients'])
    app.include_router(dashboard.router, prefix='/api/dashboard', tags=['dashboard'])
    return app
