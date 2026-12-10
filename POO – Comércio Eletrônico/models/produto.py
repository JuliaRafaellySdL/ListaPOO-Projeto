import math

class Produto:
    def __init__(self, id, descricao, preco, estoque, idCategoria, imagem=""):
        self.set_id(id)
        self.set_descricao(descricao)
        self.set_preco(preco)
        self.set_estoque(estoque)
        self.set_id_categoria(idCategoria)
        self.set_imagem(imagem)

    def __str__(self):
        return (f"{self.get_id()} - {self.get_descricao()} - R$ {self.get_preco():.2f} - "
                f"Estoque: {self.get_estoque()} - Categoria: {self.get_id_categoria()}")

    def get_id(self):
        return self.__id

    def set_id(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O id deve ser maior que zero")
        self.__id = valor

    def get_descricao(self): 
        return self.__descricao
    
    def set_descricao(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("A descrição do produto não pode ficar vazia.")
        self.__descricao = valor.strip()

    def get_preco(self): 
        return self.__preco
    
    def set_preco(self, valor):
        try: valor = float(valor)
        except (TypeError, ValueError) as erro:
            raise ValueError("O preço do produto deve ser numérico.") from erro
        if not math.isfinite(valor) or valor < 0:
            raise ValueError("O preço do produto não pode ser negativo.")
        self.__preco = valor

    def get_estoque(self): 
        return self.__estoque
    
    def set_estoque(self, valor):
        try: convertido = int(valor)
        except (TypeError, ValueError) as erro:
            raise ValueError("O estoque deve ser um número inteiro.") from erro
        if isinstance(valor, float) and not valor.is_integer():
            raise ValueError("O estoque deve ser um número inteiro.")
        if convertido < 0: raise ValueError("O estoque do produto não pode ser negativo.")
        self.__estoque = convertido

    def get_id_categoria(self): 
        return self.__id_categoria
    
    def set_id_categoria(self, valor):
        valor = int(valor)
        if valor < 0: raise ValueError("O id da categoria não pode ser negativo.")
        self.__id_categoria = valor

    def get_imagem(self):
        return self.__imagem

    def set_imagem(self, valor):
        self.__imagem = str(valor or "").strip()

    def to_json(self):
        return {"id": self.get_id(), "descricao": self.get_descricao(),
                "preco": self.get_preco(), "estoque": self.get_estoque(),
                "idCategoria": self.get_id_categoria(), "imagem": self.get_imagem()}

    @staticmethod
    def from_json(dados):
        return Produto(dados["id"], dados["descricao"], dados["preco"],
                       dados["estoque"], dados["idCategoria"], dados.get("imagem", ""))
