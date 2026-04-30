# AxisFlow

AxisFlow es una plataforma híbrida (desktop + API local + panel móvil PWA) para gestión integral de cotizaciones, pedidos, clientes, archivos técnicos, impresión 3D, pagos, inventario, mantenimiento y reportes.

## Estado actual

Este repositorio contiene la **Fase 0/Fase 1 inicial**:
- Arquitectura base modular.
- Estructura de carpetas y configuración.
- Base de datos SQLite inicial con SQLAlchemy.
- Esqueleto de FastAPI, app desktop PySide6 y PWA.
- Scripts de instalación y preparación de entorno.
- Documentación técnica preventiva y roadmap.

## Inicio rápido

```bash
python -m venv .venv
source .venv/bin/activate  # en Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python scripts/setup_environment.py
python scripts/create_database.py
uvicorn backend.app.main:app --reload
```

## Arquitectura

- `backend/`: API local FastAPI + capa de dominio.
- `desktop_app/`: Cliente principal en PySide6 con estilo premium.
- `mobile_web/`: PWA móvil para captura rápida y seguimiento.
- `shared/`: Constantes, DTOs y validadores compartidos.

Ver `docs/` para arquitectura, modelo de datos y estrategia de pruebas.
