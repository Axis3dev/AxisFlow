from enum import StrEnum

class QuoteStatus(StrEnum):
    NUEVA = "nueva"
    ENVIADA = "enviada"
    PENDIENTE = "pendiente"
    ACEPTADA = "aceptada"
    RECHAZADA = "rechazada"
    VENCIDA = "vencida"
    EN_PRODUCCION = "en_produccion"
    TERMINADA = "terminada"
    CANCELADA = "cancelada"

class OrderStatus(StrEnum):
    NUEVO = "nuevo"
    EN_COLA = "en_cola"
    EN_PROCESO = "en_proceso"
    PAUSADO = "pausado"
    TERMINADO = "terminado"
    ENTREGADO = "entregado"
    CANCELADO = "cancelado"

class MaintenanceStatus(StrEnum):
    PENDIENTE = "pendiente"
    VENCIDO = "vencido"
    REALIZADO = "realizado"
    CANCELADO = "cancelado"
