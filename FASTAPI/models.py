from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    price: float

#    def __init__(self, id, name, price):
#        self.id = id
#        self.name = name
#        self.price = price
