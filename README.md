# AxisFlow (local desktop)
Aplicación local de escritorio para AXIS 3D sin API/web.

## Ejecutar
```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python -m app.db.init_db
python -m app.db.seed
python main_desktop.py
```

## Windows
` .venv\Scripts\Activate.ps1 `

## Pruebas
`pytest -q`

## Notas PDF
WeasyPrint en Windows requiere runtimes GTK/Pango. Si falla, la app debe mostrar error claro y conservar HTML.

## Fase futura
Cualquier API/FastAPI queda aislada en `future_api/`.
