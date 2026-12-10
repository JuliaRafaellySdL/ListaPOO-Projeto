import pandas as pd
import streamlit as st

from service import Service

class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos:")
        produtos=Service.produto_listar()
        categorias={c.get_id(): c.get_descricao() for c in Service.categoria_listar()}
        if not produtos:
            st.info("Sem produtos cadastrados")
            return

        colunas = st.columns(3)
        for indice, produto in enumerate(produtos):
            with colunas[indice % 3]:
                if produto.get_imagem():
                    st.image(produto.get_imagem(), use_container_width=True)
                st.subheader(produto.get_descricao())
                st.write(f"R$ {produto.get_preco():.2f} · Estoque: {produto.get_estoque()}")

        st.dataframe(pd.DataFrame([
            {"Produto": p.get_descricao(), "Preço: ":p.get_preco(), "Estoque":p.get_estoque(), "Categoria":categorias.get(p.get_id_categoria(), "-")}
            for p in produtos
        ]), hide_index=True, use_container_width=True)

        disponiveis=[p for p in produtos if p.get_estoque()>0]
        if not disponiveis:
            st.warning("Produtos sem estoque")
            return

        opcoes = {f"{p.get_descricao()} — R$ {p.get_preco():.2f} (estoque: {p.get_estoque()})": p for p in disponiveis}
        produto = opcoes[st.selectbox("Produto", opcoes, key="produto_carrinho")]
        with st.form("adicionar_ao_carrinho"):
            quantidade = st.number_input(
                "Quantidade", min_value=1, max_value=produto.get_estoque(), value=1,
                step=1, key=f"quantidade_{produto.get_id()}"
            )
            adicionar = st.form_submit_button("Adicionar ao carrinho")
        if adicionar:
            carrinho = st.session_state.setdefault("carrinho", {})
            id_produto = str(produto.get_id())
            quantidade_total = int(carrinho.get(id_produto, 0)) + int(quantidade)
            if quantidade_total > produto.get_estoque():
                st.error("A quantidade no carrinho ultrapassa o estoque disponível.")
            else:
                carrinho[id_produto] = quantidade_total
                st.success("Produto adicionado ao carrinho.")
