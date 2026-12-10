from datetime import datetime

from models.vendaitem import VendaItem

class Venda:
    def __init__(self, id, idCliente, itens, data, id_entregador=None, situacao="pedido realizado"):
        #id, quem comprou, o que comprou, quando
        self.set_id(id)
        self.set_id_cliente(idCliente)
        self.set_itens(itens)
        self.set_data(data)
        self.set_id_entregador(id_entregador)
        self.set_situacao(situacao)

    def get_id_entregador(self):
        return self.__id_entregador

    def set_id_entregador(self, valor):
        self.__id_entregador = None if valor in (None, "") else int(valor)

    def get_situacao(self):
        return self.__situacao

    def set_situacao(self, valor):
        valor = str(valor).strip().lower()
        if valor not in ("pedido realizado", "pedido enviado", "pedido entregue"):
            raise ValueError("Situação de entrega inválida.")
        self.__situacao = valor


    def get_id(self):
        return self.__id

    def set_id(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O id da venda não pode ser negativo.")
        self.__id = valor

    def get_id_cliente(self): 
        return self.__id_cliente
    
    def set_id_cliente(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O id do cliente da venda não pode ser negativo.")
        self.__id_cliente = valor

    def get_itens(self): 
        return tuple(self.__itens)
    
    def set_itens(self, valores):
        if not valores: raise ValueError("A venda precisa ter pelo menos um item.")
        self.__itens = [item if isinstance(item, VendaItem) else VendaItem.from_json(item)
                        for item in valores]

    def get_data(self): 
        return self.__data
    
    def set_data(self, valor):
        try: data = valor if isinstance(valor, datetime) else datetime.fromisoformat(str(valor))
        except (TypeError, ValueError) as erro:
            raise ValueError("A data da venda é inválida.") from erro
        agora = datetime.now(data.tzinfo) if data.tzinfo is not None else datetime.now()
        if data > agora: raise ValueError("A data da venda não pode estar no futuro.")
        self.__data = data.isoformat(timespec="seconds")

    def get_total(self):
        return sum(item.get_preco_unitario() * item.get_quantidade() for item in self.get_itens())

    def to_json(self):
        return {"id": self.get_id(), "idCliente": self.get_id_cliente(),
                "itens": [item.to_json() for item in self.get_itens()],
                "data": self.get_data(), "total": self.get_total(),
                "idEntregador": self.get_id_entregador(), "situacao": self.get_situacao()}

    @staticmethod
    def from_json(dados):
        return Venda(dados["id"], dados["idCliente"], dados["itens"], dados["data"],
                     dados.get("idEntregador"), dados.get("situacao", "pedido realizado"))
