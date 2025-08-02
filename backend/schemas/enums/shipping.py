from enum import Enum


class Source(str, Enum):
    CACHE = 'cache'
    API = 'api'
    
    
class CacheType(str, Enum):
    POINTS = 'points'
    LOCALITIES = 'localities'
    
    
class Company(str, Enum):
    NOVA = 'nova'
    UKR = 'ukr'
    MEEST = 'meest'    
    
    
class CompanyPrefix(str, Enum):
    nova = 'nova'
    ukr = 'ukr'
    meest = 'meest'
