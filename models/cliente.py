class Cliente:
    def __init__(self, id, nome, email, fone, senha):
        self.id = id
        self.nome = nome
        self.email = email
        self.fone = fone
        self.senha=senha

    def __str__(self):
        return f"{self.id} - {self.nome} - {self.email} - {self.fone}"
    def set_id(self, id):
        self.id = id
    def get_id(self):
        return self.id
    def get_senha(self):
        return self.senha
    def set_senha(self, senha):
        self.senha = senha
    def to_json(self):
        dic = {}
        dic["id"] = self.id
        dic["nome"] = self.nome
        dic["email"] = self.email
        dic["fone"] = self.fone
        dic["senha"] = self.senha
        return dic
    @staticmethod
    def from_json(dic):
        return Cliente(dic["id"], dic["nome"], dic["email"], dic["fone"], dic.get("senha",""))


""" 
x = Cliente(1, "Eduardo", "email", "fone")
print(x.to_json())
print(vars(x))

y = Cliente.from_json({"id":2, "nome":"Jorgiano", "email":"", "fone":""})
print(y)
"""
