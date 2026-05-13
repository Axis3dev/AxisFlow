# Funcionamiento detallado
- Arquitectura local: UI PySide6 -> servicios -> repositorios/modelos SQLAlchemy -> SQLite.
- Base local: `python -m app.db.init_db` crea tablas; `python -m app.db.seed` inserta demo.
- Dashboard y gadget: acceso local a pendientes.
- Cotización: se genera folio AX-###### y calcula subtotal+IVA.
- STL sin slicer: `stl_analysis_service` usa trimesh para bbox, volumen y área.
- Costeo: `pricing_service` normaliza porcentajes (30, 30%, 0.30).
- PDF: plantilla HTML/CSS + WeasyPrint (documentar deps en Windows).
- Respaldos y adjuntos: carpetas en `app/storage/`.
- Expansión futura: API fuera del flujo local en `future_api/`.
