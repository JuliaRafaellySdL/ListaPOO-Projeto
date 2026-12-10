class Cliente:
    def __init__(self, id, nome, email, fone, senha, perfil="cliente", imagem=""):
        self.set_id(id)
        self.set_nome(nome)
        self.set_email(email)
        self.set_fone(fone)
        self.set_senha(senha)
        self.set_perfil(perfil)
        self.set_imagem(imagem)

    def __str__(self):
        return f"{self.get_id()} - {self.get_nome()} - {self.get_email()} - {self.get_fone()}"
    
    def set_id(self, id):
        id=int(id)
        if id <0:raise ValueError("O id deve ser maior que zero")
        self.__id=id

    def get_nome(self): 
        return self.__nome
    def set_nome(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O nome do cliente não pode ficar vazio.")
        self.__nome = valor.strip()

    def get_id(self):
        return self.__id

    def get_fone(self): 
        return self.__fone
    def set_fone(self, valor): 
        fone = str(valor).strip()
        digitos = "".join(caractere for caractere in fone if caractere.isdigit())
        if len(digitos) > 11 or len(digitos) < 11:
            raise ValueError("O telefone deve ter 11 dígitos (contando o DDD)")
        self.__fone = fone

    def get_email(self):
        return self.__email
    def set_email(self, valor):
        if not isinstance(valor, str) or not valor.strip():
            raise ValueError("O email deve ser informado")
        self.__email = valor.strip()
    
    def get_senha(self):
        return self.__senha
    
    def set_senha(self, senha):
        if not isinstance (senha, str) or not senha:
            raise ValueError("A senha deve ser informada")
        self.__senha=senha

    def get_perfil(self):
        return self.__perfil

    def set_perfil(self, valor):
        valor = str(valor or "cliente").strip().lower()
        if valor not in ("admin", "cliente", "entregador"):
            raise ValueError("Perfil inválido.")
        self.__perfil = valor

    def get_imagem(self):
        return self.__imagem

    def set_imagem(self, valor):
        self.__imagem = str(valor or "").strip()

    def to_json(self):
        return {"id": self.get_id(), "nome": self.get_nome(), "email": self.get_email(),
                "fone": self.get_fone(), "senha": self.get_senha(), "perfil": self.get_perfil(),
                "imagem": self.get_imagem()}

    @staticmethod
    def from_json(dados):
        return Cliente(dados["id"], dados["nome"], dados["email"],
                       dados.get("fone", ""), dados.get("senha", ""),
                       dados.get("perfil", "admin" if dados.get("email", "").lower() == "admin" else "cliente"),
                       dados.get("imagem", ""))


""" 
x = Cliente(1, "Eduardo", "email", "fone")
print(x.to_json())
print(vars(x))

y = Cliente.from_json({"id":2, "nome":"Jorgiano", "email":"", "fone":""})
print(y)
"""
