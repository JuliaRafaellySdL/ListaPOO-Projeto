class Categoria:
    def __init__(self, id, descricao):
        self.set_id(id)
        self.set_descricao(descricao)

    def __str__(self):
        return f"{self.get_id()} - {self.get_descricao()}"

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O id deve ser maior que zero.")
        self.__id = valor

    def get_descricao(self):
        return self.__descricao

    def set_descricao(self,valor):
        if not isinstance(valor,str) or not valor.strip():
            raise ValueError("A descriçaõ deve ser informada")
        self.__descricao=valor.strip()

    def to_json(self):
        return {"id": self.get_id(), "descricao": self.get_descricao()}

    @staticmethod
    def from_json(dados):
        return Categoria(dados["id"], dados["descricao"])
