from models.dao import JSONDAO
from models.venda import Venda

class VendaDAO(JSONDAO):
    def __init__(self):
        super().__init__("vendas.json", Venda)