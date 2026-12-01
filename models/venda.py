class Venda:
    def __init__(self, id, idCliente, itens, data):
        #id, quem comprou, o que comprou, quando
        self.id=id
        self.idCliente=idCliente
        self.itens=itens
        self.data=data
        self.total = sum(float(item["preco_unitario"]) * int(item["quantidade"]) for item in itens)

    def get_id(self):
        return self.id

    def set_id(self, id):
        self.id=id

    def to_json(self):
        return {"id":self.id, "idCliente": self.idCliente,
                "itens": self.itens, "data": self.data,
                "total": self.total}

    @staticmethod
    def from_json(dados):
        venda=Venda(dados["id"], dados["idCliente"], dados["itens"], dados["data"])
        venda.total=float(dados.get("total", venda.total))
        return venda
