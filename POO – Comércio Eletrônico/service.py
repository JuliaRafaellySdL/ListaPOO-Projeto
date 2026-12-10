from datetime import datetime
from pathlib import Path

from models.categoria import Categoria
from models.categoriadao import CategoriaDAO
from models.cliente import Cliente
from models.clientedao import ClienteDAO
from models.produto import Produto
from models.produtodao import ProdutoDAO
from models.vendadao import VendaDAO
from models.venda import Venda
from models.vendaitem import VendaItem

class Service:

    _carrinhos_ativos = {}

    @staticmethod
    def carrinho_atualizar(id_cliente, carrinho):
        id_cliente = int(id_cliente)
        if carrinho:
            Service._carrinhos_ativos[id_cliente] = dict(carrinho)
        else:
            Service._carrinhos_ativos.pop(id_cliente, None)

    @staticmethod
    def _produto_em_carrinho(id_produto, carrinho=None):
        if carrinho and str(id_produto) in carrinho:
            return True
        return any(str(id_produto) in itens
                   for itens in Service._carrinhos_ativos.values())


    @staticmethod
    def cliente_inserir(nome, email, fone, senha, perfil="cliente"):
        email=email.strip().lower()
        if not nome.strip() or not email or not senha:
            raise ValueError("Preencha todos os campos")
        if any(c.get_email().lower() == email for c in ClienteDAO().listar()):
            raise ValueError("Email já utilizado")
        return ClienteDAO().inserir(Cliente(0, nome, email, fone, senha, perfil))

    @staticmethod
    def cliente_cadastrar(nome, email, fone, senha, perfil="cliente"):
        email = email.strip().lower()
        if not nome.strip() or not email or not senha:
            raise ValueError("Preecha todos os campos")
        if email=="admin":
            raise ValueError("E-mail reservado")
        if perfil not in ("cliente", "entregador"):
            raise ValueError("Tipo de conta inválido")
        return Service.cliente_inserir(nome,email,fone,senha,perfil)

    @staticmethod
    def cliente_autenticar(email, senha):
        email=email.strip().lower()
        cliente=next((c for c in ClienteDAO().listar() if c.get_email().lower() == email), None)
        if cliente and senha and cliente.get_senha()==senha:
            return {"id": cliente.get_id(), "nome": cliente.get_nome(), "email": cliente.get_email(),
                    "perfil": cliente.get_perfil()}
        return None

    @staticmethod
    def cliente_criar_admin():
        admin = next((c for c in Service.cliente_listar()
                      if c.get_email().strip().lower() == "admin"), None)
        if admin is None:
            return Service.cliente_inserir("admin", "admin", "84988998899", "1234")
        if not admin.get_senha():
            Service.cliente_atualizar(admin.get_id(), "admin", "admin", "84988998899", "1234")
        return admin

    @staticmethod
    def cliente_listar():
        return ClienteDAO().listar()

    @staticmethod
    def cliente_listar_id(id):
        return ClienteDAO().listar_id(id)

    @staticmethod
    def cliente_atualizar(id, nome, email, fone, senha, perfil=None, imagem=None):
        dao = ClienteDAO()
        atual = dao.listar_id(id)
        if atual is None:
            return False
        if not nome.strip() or not email.strip() or not senha:
            raise ValueError("Preencha nome, e-mail e senha.")
        email = email.strip().lower()
        if atual.get_email().strip().lower() == "admin" and email != "admin":
            raise ValueError("O e-mail da conta administrativa não pode ser alterado.")
        if email == "admin" and atual.get_email().strip().lower() != "admin":
            raise ValueError("O e-mail admin é reservado para a conta administrativa.")
        duplicado = any(c.get_id() != id and c.get_email().lower() == email for c in dao.listar())
        if duplicado:
            raise ValueError("Já existe outro cliente com este e-mail.")
        return dao.atualizar(Cliente(id, nome.strip(), email, fone.strip(), senha,
                                     perfil or atual.get_perfil(),
                                     atual.get_imagem() if imagem is None else imagem))

    @staticmethod
    def cliente_salvar_imagem(arquivo):
        if arquivo is None:
            return ""
        extensao = Path(arquivo.name).suffix.lower()
        if extensao not in (".png", ".jpg", ".jpeg", ".webp"):
            raise ValueError("Use uma imagem PNG, JPG ou WEBP.")
        pasta = Path(__file__).resolve().parent / "imagens"
        pasta.mkdir(exist_ok=True)
        nome = f"perfil_{datetime.now().strftime('%Y%m%d%H%M%S%f')}{extensao}"
        (pasta / nome).write_bytes(arquivo.getbuffer())
        return str(Path("imagens") / nome)

    @staticmethod
    def imagem_local(caminho):
        caminho = Path(caminho)
        if not caminho.is_absolute():
            caminho = Path(__file__).resolve().parent / caminho
        return str(caminho)

    @staticmethod
    def cliente_excluir(id, carrinho=None):
        if any(v.get_id_entregador() == int(id) for v in Service.venda_listar()):
            raise ValueError("Não é possível excluir um entregador com pedidos atribuídos.")
        if Service.venda_listar_cliente(id):
            raise ValueError("Não é possível excluir um cliente com vendas cadastradas.")
        if carrinho or Service._carrinhos_ativos.get(int(id)):
            raise ValueError("Não é possível excluir um cliente com produtos no carrinho.")
        return ClienteDAO().excluir(id)

    @staticmethod
    def categoria_inserir(descricao):
        categoria = Categoria(0, descricao)
        chave = categoria.get_descricao().casefold()
        if any(c.get_descricao().casefold() == chave for c in CategoriaDAO().listar()):
            raise ValueError("Já existe uma categoria com essa descrição.")
        return CategoriaDAO().inserir(categoria)

    @staticmethod
    def categoria_listar():
        return CategoriaDAO().listar()

    @staticmethod
    def categoria_listar_id(id):
        return CategoriaDAO().listar_id(id)

    @staticmethod
    def categoria_atualizar(id, descricao):
        dao = CategoriaDAO()
        atual = dao.listar_id(id)
        if atual is None:
            return False
        nova_categoria = Categoria(id, descricao)
        chave = nova_categoria.get_descricao().casefold()
        if any(c.get_id() != id and c.get_descricao().casefold() == chave for c in dao.listar()):
            raise ValueError("Já existe uma categoria com essa descrição.")
        return dao.atualizar(nova_categoria)

    @staticmethod
    def categoria_excluir(id):
        if any(p.get_id_categoria() == id for p in ProdutoDAO().listar()):
            raise ValueError("Não é possível excluir uma categoria que possui produtos cadastrados.")
        return CategoriaDAO().excluir(id)

    @staticmethod
    def produto_inserir(descricao, preco, estoque, idCategoria, imagem=""):
        produto = Produto(0, descricao, preco, estoque, idCategoria, imagem)
        chave = produto.get_descricao().casefold()
        if any(p.get_descricao().casefold() == chave for p in ProdutoDAO().listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        return ProdutoDAO().inserir(produto)

    @staticmethod
    def produto_listar():
        return ProdutoDAO().listar()

    @staticmethod
    def produto_listar_id(id):
        return ProdutoDAO().listar_id(id)

    @staticmethod
    def produto_atualizar(id, descricao, preco, estoque, idCategoria, imagem=None):
        dao = ProdutoDAO()
        atual = dao.listar_id(id)
        if atual is None:
            return False
        novo_produto = Produto(id, descricao, preco, estoque, idCategoria,
                               atual.get_imagem() if imagem is None else imagem)
        chave = novo_produto.get_descricao().casefold()
        if any(p.get_id() != id and p.get_descricao().casefold() == chave for p in dao.listar()):
            raise ValueError("Já existe um produto com essa descrição.")
        return dao.atualizar(novo_produto)

    @staticmethod
    def produto_excluir(id, carrinho=None):
        if Service._produto_em_carrinho(id, carrinho):
            raise ValueError("Não é possível excluir um produto que está no carrinho.")
        for venda in Service.venda_listar():
            if any(item.get_id_produto() == id for item in venda.get_itens()):
                raise ValueError("Não é possível excluir um produto que já foi vendido.")
        return ProdutoDAO().excluir(id)

    @staticmethod
    def produto_reajustar(percentual):
        try:
            percentual = float(percentual)
        except (TypeError, ValueError) as erro:
            raise ValueError("O percentual de reajuste deve ser numérico.") from erro
        if percentual == 0:
            raise ValueError("O percentual de reajuste não pode ser zero.")
        if percentual <= -100:
            raise ValueError("O percentual de reajuste precisa ser maior que -100%.")
        dao = ProdutoDAO()
        for produto in dao.listar():
            produto.set_preco(produto.get_preco() * (1 + percentual / 100))
            dao.atualizar(produto)

    @staticmethod
    def produto_salvar_imagem(arquivo):
        if arquivo is None:
            return ""
        extensao = Path(arquivo.name).suffix.lower()
        if extensao not in (".png", ".jpg", ".jpeg", ".webp"):
            raise ValueError("Use uma imagem PNG, JPG ou WEBP.")
        pasta = Path(__file__).resolve().parent / "imagens"
        pasta.mkdir(exist_ok=True)
        nome = f"produto_{datetime.now().strftime('%Y%m%d%H%M%S%f')}{extensao}"
        (pasta / nome).write_bytes(arquivo.getbuffer())
        return str(Path("imagens") / nome)


    @staticmethod
    def venda_listar():
        return sorted(VendaDAO().listar(), key=lambda venda: venda.get_id(), reverse=True)

    @staticmethod
    def venda_listar_cliente(id_cliente):
        return [v for v in Service.venda_listar() if v.get_id_cliente() == int(id_cliente)]

    @staticmethod
    def venda_distribuir(id_venda, id_entregador):
        venda = VendaDAO().listar_id(int(id_venda))
        entregador = ClienteDAO().listar_id(int(id_entregador))
        if venda is None or entregador is None or entregador.get_perfil() != "entregador":
            raise ValueError("Selecione uma venda e um entregador válidos.")
        if venda.get_situacao() == "pedido entregue":
            raise ValueError("Essa venda já foi entregue.")
        venda.set_id_entregador(entregador.get_id())
        venda.set_situacao("pedido enviado")
        return VendaDAO().atualizar(venda)

    @staticmethod
    def venda_listar_entregador(id_entregador):
        return [v for v in Service.venda_listar()
                if v.get_id_entregador() == int(id_entregador)]

    @staticmethod
    def venda_confirmar_entrega(id_venda, id_entregador):
        venda = VendaDAO().listar_id(int(id_venda))
        if venda is None or venda.get_id_entregador() != int(id_entregador):
            raise ValueError("A venda não está atribuída a você.")
        if venda.get_situacao() != "pedido enviado":
            raise ValueError("Somente pedidos enviados podem ser confirmados.")
        venda.set_situacao("pedido entregue")
        return VendaDAO().atualizar(venda)

    @staticmethod
    def comprar_carrinho(id_cliente, carrinho):
        if not carrinho:
            raise ValueError("O carrinho está vazio.")

        produto_dao = ProdutoDAO()
        produtos = {p.get_id(): p for p in produto_dao.listar()}
        itens = []
        for id_produto, quantidade in carrinho.items():
            produto = produtos.get(int(id_produto))
            quantidade = int(quantidade)
            if produto is None:
                raise ValueError("Um produto do carrinho não está mais disponível.")
            if quantidade < 1 or produto.get_estoque() < quantidade:
                raise ValueError(f"Estoque insuficiente para {produto.get_descricao()}.")
            itens.append(VendaItem(produto.get_id(), produto.get_descricao(), quantidade, produto.get_preco()))

        venda = Venda(0, id_cliente, itens, datetime.now().astimezone().isoformat(timespec="seconds"))
        for item in itens:
            produto = produtos[item.get_id_produto()]
            produto.set_estoque(produto.get_estoque() - item.get_quantidade())
            produto_dao.atualizar(produto)
        return VendaDAO().inserir(venda)
