import pandas as pd
import streamlit as st

from service import Service

class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos:")
        produtos=Service.produto_listar()
        categorias={c.id: c.descricao for c in Service.categoria_listar()}
        if not produtos:
            st.info("Sem produtos cadastrados")
            return

        st.dataframe(pd.DataFrame([
            {"Produto": p.descricao, "Preço: ":p.preco, "Estoque":p.estoque, "Categoria":categorias.get(p.idCategoria, "-")}
            for p in produtos
        ]), hide_index=True, use_container_width=True)

        disponiveis=[p for p in produtos if p.estoque>0]
        if not disponiveis:
            st.warning("Produtos sem estoque")
            return

        opcoes = {f"{p.descricao} — R$ {p.preco:.2f} (estoque: {p.estoque})": p for p in disponiveis}
        with st.form("adicionar_ao_carrinho"):
            produto = opcoes[st.selectbox("Produto", opcoes)]
            quantidade = st.number_input("Quantidade", min_value=1, max_value=produto.estoque, value=1, step=1)
            adicionar = st.form_submit_button("Adicionar ao carrinho")
        if adicionar:
            carrinho = st.session_state.setdefault("carrinho", {})
            id_produto = str(produto.id)
            quantidade_total = int(carrinho.get(id_produto, 0)) + int(quantidade)
            if quantidade_total > produto.estoque:
                st.error("A quantidade no carrinho ultrapassa o estoque disponível.")
            else:
                carrinho[id_produto] = quantidade_total
                st.success("Produto adicionado ao carrinho.")
