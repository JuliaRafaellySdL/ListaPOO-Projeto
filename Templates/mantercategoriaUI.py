import pandas as pd
import streamlit as st

from service import Service

class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Manter cadastro de categorias")
        op_inserir, op_listar, op_atualizar, op_excluir=st.tabs(
            ["Inserir", "Listar", "Atualizar", "Excluir"]
        )

        with op_inserir:
            with st.form("categoria_inserir", clear_on_submit=True):
                descricao=st.text_input("Descrição")
                enviar=st.form_submit_button("Cadastrar")
            if enviar:
                if not descricao.strip():
                    st.error("Informe a descrição")
                else:
                    Service.categoria_inserir(descricao.strip())
                    st.success("Categoria cadastrada")

        with op_listar:
            ManterCategoriaUI._listar()

        with op_atualizar:
            categorias=Service.categoria_listar()
            if categorias:
                opcoes={f"{c.id} - {c.descricao}": c for c in categorias}
                categoria=opcoes[st.selectbox("Categoria", opcoes, key="categoria_atualizar_id")]
                with st.form("categoria_atualizar"):
                    descricao=st.text_input("Descrição", value=categoria.descricao)
                    enviar=st.form_submit_button("Salvar alterações")
                if enviar:
                    Service.categoria_atualizar(categoria.id, descricao.strip())
                    st.success("Categoria atualizada")
            else:
                st.info("Nenhuma categoria cadastrada")

        with op_excluir:
            categorias = Service.categoria_listar()
            if categorias:
                opcoes = {f"{c.id} - {c.descricao}": c for c in categorias}
                categoria = opcoes[st.selectbox("Categoria", opcoes, key="categoria_excluir_id")]
                if st.button("Excluir categoria", type="primary"):
                    Service.categoria_excluir(categoria.id)
                    st.success("Categoria excluída")
            else:
                st.info("Nenhuma categoria cadastrada")

    @staticmethod
    def _listar():
        categorias=Service.categoria_listar()
        if categorias:
            st.dataframe(pd.DataFrame([vars(c) for c in categorias]), hide_index=True, use_container_width=True)
        else:
            st.info("Nenhuma categoria cadastrada")
