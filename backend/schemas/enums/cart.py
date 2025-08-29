from enum import StrEnum


class CartStatusEnum(StrEnum):
    forming = 'forming'
    waiting_for_accept = 'waiting for accept'
    accepted = 'accepted'
