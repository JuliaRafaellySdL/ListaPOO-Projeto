from datetime import datetime

from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.vendadao import VendaDAO
from models.venda import Venda


class Service:
    @staticmethod
    def cliente_inserir(nome, email, fone, senha):
        email=email.strip().lower()
        if not nome.strip() or not email or not senha:
            raise ValueError("Preencha todos os campos")
        if any(c.email.lower() == email for c in ClienteDAO().listar()):
            raise ValueError("Email já utilizado")
        return ClienteDAO().inserir(Cliente(0, nome, email, fone, senha))

    @staticmethod
    def cliente_cadastrar(nome, email, fone, senha):
        email = email.strip().lower()
        if not nome.strip() or not email or not senha:
            raise ValueError("Preecha todos os campos")
        if email=="admin":
            raise ValueError("E-mail reservado")
        return Service.cliente_inserir(nome,email,fone,senha)

    @staticmethod
    def cliente_autenticar(email, senha):
        email=email.strip().lower()
        cliente=next((c for c in ClienteDAO().listar() if c.email.lower() == email), None)
        if cliente and senha and cliente.get_senha()==senha:
            return {"id": cliente.id, "nome": cliente.nome, "email": cliente.email}
        return None

    @staticmethod
    def cliente_criar_admin():
        admin = next((c for c in Service.cliente_listar()
                      if c.email.strip().lower() == "admin"), None)
        if admin is None:
            return Service.cliente_inserir("admin", "admin", "fone", "1234")
        if not admin.get_senha():
            Service.cliente_atualizar(admin.id, "admin", "admin", "fone", "1234")
        return admin

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha):
        dao = ClienteDAO()
        atual = dao.listar_id(id)
        if atual is None:
            return False
        if not nome.strip() or not email.strip() or not senha:
            raise ValueError("Preencha nome, e-mail e senha.")
        email = email.strip().lower()
        if atual.email.strip().lower() == "admin" and email != "admin":
            raise ValueError("O e-mail da conta administrativa não pode ser alterado.")
        if email == "admin" and atual.email.strip().lower() != "admin":
            raise ValueError("O e-mail admin é reservado para a conta administrativa.")
        duplicado = any(c.id != id and c.email.lower() == email for c in dao.listar())
        if duplicado:
            raise ValueError("Já existe outro cliente com este e-mail.")
        return dao.atualizar(Cliente(id, nome.strip(), email, fone.strip(), senha))

    @staticmethod
    def cliente_excluir(id):
        return ClienteDAO().excluir(id)

    @staticmethod
    def categoria_inserir(descricao):
        return CategoriaDAO().inserir(Categoria(0, descricao))

    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        return CategoriaDAO().atualizar(Categoria(id, descricao))

    @staticmethod
    def categoria_excluir(id):
        return CategoriaDAO().excluir(id)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, idCategoria):
        return ProdutoDAO().inserir(Produto(0, descricao, preco, estoque, idCategoria))

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, idCategoria):
        return ProdutoDAO().atualizar(Produto(id, descricao, preco, estoque, idCategoria))

    @staticmethod
    def produto_excluir(id):
        return ProdutoDAO().excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        dao = ProdutoDAO()
        for produto in dao.listar():
            produto.preco *= 1 + percentual / 100
            dao.atualizar(produto)


    @staticmethod
    def venda_listar():
        return sorted(VendaDAO().listar(), key=lambda venda: venda.id, reverse=True)

    @staticmethod
    def venda_listar_cliente(id_cliente):
        return [v for v in Service.venda_listar() if v.idCliente == int(id_cliente)]

    @staticmethod
    def comprar_carrinho(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio.")

        produto_dao = ProdutoDAO()
        produtos = {p.id: p for p in produto_dao.listar()}
        itens = []
        for id_produto, quantidade in carrinho.items():
            produto = produtos.get(int(id_produto))
            quantidade = int(quantidade)
            if produto is None:
                raise ValueError("Um produto do carrinho não está mais disponível.")
            if quantidade < 1 or produto.estoque < quantidade:
                raise ValueError(f"Estoque insuficiente para {produto.descricao}.")
            itens.append({"id_produto": produto.id, "descricao": produto.descricao,
                          "quantidade": quantidade, "preco_unitario": produto.preco})

        venda = Venda(0, id_cliente, itens, datetime.now().astimezone().isoformat(timespec="seconds"))
        for item in itens:
            produto = produtos[item["id_produto"]]
            produto.estoque -= item["quantidade"]
            produto_dao.atualizar(produto)
        return VendaDAO().inserir(venda)
