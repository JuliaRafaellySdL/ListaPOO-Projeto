import pandas as pd
import streamlit as st

from service import Service


class ManterProdutoUI:
    @staticmethod
    def main():
        st.header("Manter cadastro de produtos")
        aba_inserir, aba_listar, aba_atualizar, aba_excluir = st.tabs(
            ["Inserir", "Listar", "Atualizar", "Excluir"]
        )
        categorias = Service.categoria_listar()

        with aba_inserir:
            if not categorias:
                st.info("Cadastre uma categoria antes de inserir produtos")
            else:
                with st.form("produto_inserir", clear_on_submit=True):
                    descricao = st.text_input("Descrição")
                    preco = st.number_input("Preço (R$)", min_value=0.0, step=0.01, format="%.2f")
                    estoque = st.number_input("Estoque", min_value=0, step=1)
                    opcoes = {f"{c.id} - {c.descricao}": c.id for c in categorias}
                    id_categoria = opcoes[st.selectbox("Categoria", opcoes)]
                    enviar = st.form_submit_button("Cadastrar")
                if enviar:
                    if not descricao.strip():
                        st.error("Informe a descrição do produto")
                    else:
                        Service.produto_inserir(descricao.strip(), preco, estoque, id_categoria)
                        st.success("Produto cadastrado com sucesso")

        with aba_listar:
            ManterProdutoUI._listar()

        with aba_atualizar:
            produtos = Service.produto_listar()
            if produtos and categorias:
                opcoes = {f"{p.id} - {p.descricao}": p for p in produtos}
                produto = opcoes[st.selectbox("Produto", opcoes, key="produto_atualizar_id")]
                categoria_opcoes = {f"{c.id} - {c.descricao}": c.id for c in categorias}
                ids = list(categoria_opcoes.values())
                atual = next((nome for nome, cid in categoria_opcoes.items() if cid == produto.idCategoria), ids[0])
                with st.form("produto_atualizar"):
                    descricao = st.text_input("Descrição", value=produto.descricao)
                    preco = st.number_input("Preço (R$)", min_value=0.0, value=float(produto.preco), step=0.01, format="%.2f")
                    estoque = st.number_input("Estoque", min_value=0, value=int(produto.estoque), step=1)
                    id_categoria = categoria_opcoes[st.selectbox("Categoria", categoria_opcoes, index=list(categoria_opcoes).index(atual))]
                    enviar = st.form_submit_button("Salvar alterações")
                if enviar:
                    Service.produto_atualizar(produto.id, descricao.strip(), preco, estoque, id_categoria)
                    st.success("Produto atualizado")
            else:
                st.info("Cadastre produtos e categorias para usar esta opção")

        with aba_excluir:
            produtos = Service.produto_listar()
            if produtos:
                opcoes = {f"{p.id} - {p.descricao}": p for p in produtos}
                produto = opcoes[st.selectbox("Produto", opcoes, key="produto_excluir_id")]
                if st.button("Excluir produto", type="primary"):
                    Service.produto_excluir(produto.id)
                    st.success("Produto excluído")
            else:
                st.info("Nenhum produto cadastrado")

    @staticmethod
    def _listar():
        produtos = Service.produto_listar()
        categorias = {c.id: c.descricao for c in Service.categoria_listar()}
        if produtos:
            linhas = [{"id": p.id, "descrição": p.descricao, "preço": p.preco,
                       "estoque": p.estoque, "categoria": categorias.get(p.idCategoria, f"ID {p.idCategoria}")} for p in produtos]
            st.dataframe(pd.DataFrame(linhas), hide_index=True, use_container_width=True)
        else:
            st.info("Nenhum produto cadastrado.")
