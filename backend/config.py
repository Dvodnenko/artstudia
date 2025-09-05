import os

from dotenv import load_dotenv
from pydantic_settings import BaseSettings, SettingsConfigDict


load_dotenv(override=True)


# DATABASEs DATA

PG_CONFIG: str = 'postgresql+asyncpg://{PG_USER}:{PG_PASSWORD}@{PG_HOST}:{PG_PORT}/{PG_NAME}'.format(
    PG_USER=os.getenv('PG_USER'),
    PG_PASSWORD=os.getenv('PG_PASSWORD'),
    PG_HOST=os.getenv('PG_HOST'),
    PG_NAME=os.getenv('PG_NAME'),
    PG_PORT=os.getenv('PG_PORT')
)
# JWT TOKEN DATA

TOKEN_ALG = os.getenv('JWT_ALG')
TOKEN_TYPE = os.getenv('JWT_TYPE')
TOKEN_SECRET_KEY = os.getenv('JWT_SECRET_KEY')
TOKEN_TTL_SECONDS = 3600

# ADMIN DATA

ADMIN_USERNAME = os.getenv('ADMIN_USERNAME')
ADMIN_EMAIL = os.getenv('ADMIN_EMAIL')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD')

# SESSION DATA

SESSION_MIDDLEWARE_SECRET_KEY = os.getenv('SESSION_MIDDLEWARE_SECRET_KEY')

# API KEY

API_KEY = os.getenv('API_KEY')


class Settings(BaseSettings):
    # SHIPPING
    
    NOVA_API_KEY: str
    NOVA_CITY_SENDER: str
    NOVA_SENDER_ADDRESS: str
    NOVA_PHONE_NUMBER: str
    NOVA_BANK_CARD: str
    # NOVA_FIRST_NAME: str
    # NOVA_LAST_NAME: str
    NOVA_SENDER_COUNTERPARTY_REF: str
    NOVA_SENDER_CONTACT_REF: str
    
    # ReCAPTCHA V3
    ReCAPTCHA_SECRET_KEY: str
    ReCAPTCHA_SITE_KEY: str
    
    
    model_config = SettingsConfigDict(env_file='.env', extra="allow")


settings = Settings()
