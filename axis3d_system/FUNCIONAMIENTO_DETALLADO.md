# FUNCIONAMIENTO DETALLADO - AXIS 3D System

## 1) Visión general
AXIS 3D System separa presentación (desktop/web), lógica de negocio (services), persistencia (repositories/ORM) y utilidades (core).

## 2) Flujo principal
1. Inicializar DB/seed.
2. Alta de clientes, máquinas, conceptos.
3. Crear cotización manual o desde STL.
4. Calcular costo (auditable) y generar PDF.
5. Enviar por correo/compartir enlace WhatsApp.
6. Cambiar estado y convertir a pedido.
7. Seguir producción y mantenimiento.

## 3) Módulos
- Dashboard: resumen por estatus y accesos rápidos.
- Gadget: pendientes, vencidas, urgencias con auto-refresh.
- Clientes: datos comerciales + fiscales de referencia.
- Conceptos: catálogo editable y reutilizable.
- Máquinas: perfiles por tipo (FDM/Resina/CNC/Láser).
- Mantenimiento: preventivo/correctivo por fecha/uso.
- Cotizaciones: ciclo completo con estados y exportables.
- Pedidos: ejecución operativa tras aceptación.

## 4) STL sin slicer
`stl_analysis_service.py` calcula volumen, área y bounding box desde STL (ASCII/binario vía trimesh). Luego `stl_pricing_service.py` aplica heurística configurable de capas/tiempos para estimar costo SIN laminador (marcado explícitamente como estimación).

## 5) Motor de costeo
`pricing_service.py` normaliza porcentajes (`30`, `30%`, `0.30`) y calcula material, tiempo máquina, energía, mano de obra, contingencia, descuento, IVA, margen y total; devuelve trazabilidad intermedia.

## 6) API y móvil/web
FastAPI expone endpoints iniciales (`/api/clients`, `/api/dashboard/summary`). La arquitectura permite añadir auth, quotes/orders/machines/maintenance y front responsive/PWA.

## 7) Almacenamiento y respaldos
`app/storage` separa cotizaciones, pedidos, adjuntos, imágenes, exports y backups. Sin binarios de ejemplo en repo.

## 8) Configuración
`.env` controla DB, IVA, correo, rutas y comportamiento base.

## 9) Regeneración documental
La plantilla HTML/CSS en `app/templates/pdf` permite regenerar PDF a partir de datos persistidos.

## 10) Limitaciones actuales
- UI base profesional y modular, pero faltan formularios CRUD completos por cada módulo.
- API incluye base operativa y ejemplos de endpoints; falta cobertura total de recursos.
- Integración WhatsApp Cloud API queda preparada a nivel arquitectura.

## 11) Expansión futura
- Auth JWT + roles.
- repositorios dedicados por agregado.
- Cola de tareas para email/PDF.
- Front web responsive con React/Vue.
- Métricas reales para calibrar heurística STL vs G-code.
