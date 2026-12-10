import pandas as pd
import streamlit as st

from service import Service

class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu carrinho")
        carrinho=st.session_state.setdefault("carrinho",{})
        produtos={str(p.get_id()): p for p in Service.produto_listar()}
        itens_validos=[]
        for id_produto, quantidade in list (carrinho.items()):
            produto=produtos.get(str(id_produto))
            if produto:
                itens_validos.append((str(id_produto), produto, int(quantidade)))

        if not itens_validos:
            st.info("Carrinho vazio")
            return

        total=0.0
        linhas=[]
        for id_produto, produto, quantidade in itens_validos:
            if produto.get_imagem():
                st.image(produto.get_imagem(), width=100, caption=produto.get_descricao())
            subtotal=produto.get_preco()*quantidade
            total=total+subtotal
            linhas.append({"Produto":produto.get_descricao(), "Quantidade": quantidade, "Preço:":produto.get_preco(), "Subtotal:": subtotal})
        st.dataframe(pd.DataFrame(linhas),hide_index=True, use_container_width=True)
        st.subheader(f"Total: R$ {total:.2f}")

        opcoes={produtos[id_produto].get_descricao(): id_produto for id_produto, _, _ in itens_validos}
        escolhido = st.selectbox("Remover um item", opcoes)
        if st.button("Remover do carrinho"):
            carrinho.pop(opcoes[escolhido], None)
            st.rerun()

        if st.button("Confirmar compra", type="primary"):
            usuario = st.session_state.usuario
            try:
                venda = Service.comprar_carrinho(usuario["id"], carrinho)
                st.session_state.carrinho = {}
                st.success(f"Compra #{venda.get_id()} confirmada. Total: R$ {venda.get_total():.2f}.")
            except ValueError as erro:
                st.error(str(erro))
