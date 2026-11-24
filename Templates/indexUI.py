import streamlit as st

from Templates.mantercategoriaUI import ManterCategoriaUI
from Templates.manterclienteUI import ManterClienteUI
from Templates.manterprodutoUI import ManterProdutoUI
from Templates.reajustarprodutoUI import ReajustarProdutoUI

class IndexUI:
    @staticmethod
    def main():
        st.set_page_config(page_title="Comércio eletrônico")
        st.title("Sistema de Comércio Eletrônico")

        paginas={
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

if __name__=="__main__":
    IndexUI.main()