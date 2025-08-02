from abc import ABC, abstractmethod


class ShippingUtil(ABC):
    @abstractmethod
    def __init__(self):
        raise NotImplementedError
    
    @abstractmethod
    def process_locality_data(self):
        raise NotImplementedError
    
    @abstractmethod
    def process_point_data(self):
        raise NotImplementedError
