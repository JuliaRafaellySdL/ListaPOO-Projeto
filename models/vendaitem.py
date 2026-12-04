import math

class VendaItem:
    def __init__(self, id_produto, descricao, quantidade, preco_unitario):
        self.set_id_produto(id_produto)
        self.set_descricao(descricao)
        self.set_quantidade(quantidade)
        self.set_preco_unitario(preco_unitario)

    def get_id_produto(self): 
        return self.__id_produto
    def set_id_produto(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O id do produto na venda não pode ser negativo.")
        self.__id_produto = valor

    def get_descricao(self): 
        return self.__descricao
    def set_descricao(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A descrição do item da venda não pode ficar vazia.")
        self.__descricao = valor.strip()

    def get_quantidade(self):
        return self.__quantidade
    def set_quantidade(self, valor):
        try: convertido = int(valor)
        except (TypeError, ValueError) as erro:
            raise ValueError("A quantidade do item deve ser um número inteiro.") from erro
        if isinstance(valor, float) and not valor.is_integer():
            raise ValueError("A quantidade do item deve ser um número inteiro.")
        if convertido < 0: raise ValueError("A quantidade do item não pode ser negativa.")
        self.__quantidade = convertido

    def get_preco_unitario(self): 
        return self.__preco_unitario
    def set_preco_unitario(self, valor):
        try: convertido = float(valor)
        except (TypeError, ValueError) as erro:
            raise ValueError("O preço do item deve ser numérico.") from erro
        if not math.isfinite(convertido) or convertido < 0:
            raise ValueError("O preço do item não pode ser negativo.")
        self.__preco_unitario = convertido

    def to_json(self):
        return {"id_produto": self.get_id_produto(), "descricao": self.get_descricao(),
                "quantidade": self.get_quantidade(), "preco_unitario": self.get_preco_unitario()}

    @staticmethod
    def from_json(dados):
        return VendaItem(dados["id_produto"], dados["descricao"],
                         dados["quantidade"], dados["preco_unitario"])
