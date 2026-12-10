import streamlit as st

from Templates.autenticacaoUI import AutenticacaoUI
from Templates.carrinhoUI import CarrinhoUI
from Templates.listarprodutosUI import ListarProdutosUI
from Templates.mantercategoriaUI import ManterCategoriaUI
from Templates.manterclienteUI import ManterClienteUI
from Templates.manterprodutoUI import ManterProdutoUI
from Templates.perfilcliente import PerfilClienteUI
from Templates.reajustarprodutoUI import ReajustarProdutoUI
from Templates.vendasUI import VendasUI
from Templates.entregasUI import EntregasUI
from service import Service

class IndexUI:
    @staticmethod
    def main():
        st.set_page_config(page_title="Comércio eletrônico")
        st.title("Sistema de Comércio Eletrônico")

        Service.cliente_criar_admin()
        if "usuario" not in st.session_state:
            AutenticacaoUI.main()
            return

        usuario=st.session_state.usuario
        st.sidebar.write(f"Olá {usuario['nome']}")
        st.sidebar.caption(f"Perfil: {usuario['perfil'].capitalize()}")

        if st.sidebar.button("Sair"):
            st.session_state.pop("usuario", None)
            st.session_state.pop("carrinho", None)
            st.rerun()

        if usuario["perfil"] == "admin":
            paginas={
                "Início":None,
                "Manter Clientes":ManterClienteUI.main,
                "Manter Entregadores":EntregasUI.manter_entregadores,
                "Manter Categorias":ManterCategoriaUI.main,
                "Manter Produtos":ManterProdutoUI.main,
                "Reajustar preços":ReajustarProdutoUI.main,
                "Listar vendas": lambda: VendasUI.main(idCliente=None),
            }
        else:
            paginas = {
                "Início": None,
                "Listar produtos": ListarProdutosUI.main,
                "Carrinho": CarrinhoUI.main,
                "Minhas compras": lambda: VendasUI.main(idCliente=usuario["id"]),
                "Meu perfil": PerfilClienteUI.main,
            }
            if usuario["perfil"] == "entregador":
                paginas = {"Início": None, "Minhas entregas": EntregasUI.minhas_entregas,
                           "Meu perfil": PerfilClienteUI.main}
        pagina=st.sidebar.selectbox("Menu:", paginas.keys())
        if paginas[pagina] is None:
            st.info("Selecione um menu para começar")
        else:
            paginas[pagina]()
            
if __name__=="__main__":
    IndexUI.main()    


'''        paginas={
            "Início":None,
            "Manter Clientes":ManterClienteUI.main,
            "Manter Categorias":ManterCategoriaUI.main,
            "Manter Produtos":ManterProdutoUI.main,
            "Reajustar preços":ReajustarProdutoUI.main,
        }

        pagina=st.sidebar.selectbox("Menu:", paginas.keys())
        if paginas[pagina] is None:
            st.info("Selecione um menu para começar")
        else:
            paginas[pagina]()
'''
