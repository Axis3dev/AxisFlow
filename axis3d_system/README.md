# AXIS 3D System

Sistema híbrido (escritorio + API) para gestión operativa y comercial de taller técnico/fabricación.

## Arquitectura
- `main_desktop.py`: entrada app PySide6.
- `main_api.py`: entrada FastAPI.
- `app/core`: configuración, enums, folios, tema visual.
- `app/db`: ORM SQLAlchemy, sesión, init y seed.
- `app/services`: costeo auditable, análisis STL, costeo STL.
- `app/api`: routers REST listos para crecer.
- `app/desktop`: shell UI moderna con navegación modular + gadget flotante.
- `app/templates`: plantillas HTML/CSS para PDF.
- `app/storage`: rutas para adjuntos/exportaciones/backups.
- `app/tests`: pruebas unitarias.

## Instalación
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
```

## Inicializar DB
```bash
python -m app.db.init_db
python -m app.db.seed
```

## Ejecutar escritorio
```bash
python main_desktop.py
```

## Ejecutar API
```bash
uvicorn main_api:app --reload
```

## Pruebas
```bash
pytest -q
```

## PDF
Usar `app/templates/pdf/quote_template.html` con Jinja2 + WeasyPrint. Requiere dependencias del SO (Pango/Cairo) para render PDF.

## Dependencias del sistema (Windows)
- **WeasyPrint**: requiere GTK runtime (Cairo/Pango). Obligatoria para PDF.
- Instalar GTK3 Runtime y validar `weasyprint --info`.

## Gadget
Desde Dashboard: botón **Abrir Gadget**. Ventana siempre visible y refresco automático.

## Import/Export
- Base preparada para JSON/Excel mediante `openpyxl` y servicios.
- `app/storage/exports` reservado para salidas.

## Empaquetado Windows
Recomendado PyInstaller (opcional):
```bash
pip install pyinstaller
pyinstaller --name Axis3D --windowed main_desktop.py
```
