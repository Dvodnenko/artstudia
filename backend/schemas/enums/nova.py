from enum import Enum

from backend.schemas.enums.shipping import Source, CacheType


class PayerType(Enum):
    Sender = 'Sender'
    Recipient = "Recipient"


class CargoType(Enum):
    Cargo = "Cargo"
    Parcel = "Parcel"
    Documents = "Documents"
    
    
class ServiceType(str, Enum):
    WarehouseWarehouse = "WarehouseWarehouse"
    WarehouseDoors = "WarehouseDoors"
    DoorsWarehouse = "DoorsWarehouse"
    DoorsDoors = "DoorsDoors"
    
    
class NewAddress(str, Enum):
    zero = "0"
    one = "1"
    
    
class PaymentMethod(str, Enum):
    Cash = "Cash"
    NonCash = "NonCash"
