from abc import ABC, abstractmethod
from .location import Location

class BaseProduct(ABC):
    def __init__(self, name: str, price: float, rack: str):
        self.name = name
        self.price = price
        self.loc = Location(rack)
        self._stock = 10

    @property
    def stock(self) -> int:
        return self._stock

    def dispatch(self, qty: int) -> bool:
        if qty <= 0 or qty > self._stock:
            raise ValueError(f'[Alert] Invalid dispatch ({qty}). Stock: {self._stock}')
        self._stock -= qty
        return True

    @abstractmethod
    def calc_fee(self, days: int) -> float:
        pass

class TechItem(BaseProduct):
    def calc_fee(self, days: int) -> float:
        return days * 2.50

class FreshItem(BaseProduct):
    def calc_fee(self, days: int) -> float:
        return days * 5.00