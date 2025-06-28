from enum import Enum


class OrderStatusEnum(Enum):
    forming = 'forming'
    waiting_for_accept = 'waiting for accept'
    accepted = 'accepted'
    
    
class Status(Enum):
    AwaitingAcceptance = "awaiting acceptance"
    AwaitingShipment = "awaiting shipment"
    InTransit = "in transit"
    Arrived = "arrived"
    Accepted = "accepted"
    
    Returned = "returned"
    
    
class Payment(str, Enum):
    COD = "cod"
    ONLINE = "online"
