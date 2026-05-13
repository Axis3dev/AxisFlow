from enum import Enum

class QuoteStatus(str, Enum):
    NUEVA='nueva'; ENVIADA='enviada'; PENDIENTE='pendiente'; ACEPTADA='aceptada'; RECHAZADA='rechazada'; VENCIDA='vencida'; PRODUCCION='en_produccion'; TERMINADA='terminada'; CANCELADA='cancelada'
class OrderStatus(str, Enum):
    NUEVO='nuevo'; COLA='en_cola'; PROCESO='en_proceso'; PAUSADO='pausado'; TERMINADO='terminado'; ENTREGADO='entregado'; CANCELADO='cancelado'
class MachineType(str, Enum):
    FDM='fdm'; RESINA='resina'; CNC='cnc'; LASER='laser'; OTRO='otro'
