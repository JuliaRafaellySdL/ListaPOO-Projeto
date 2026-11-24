import pandas as pd
import streamlit as st

from service import Service

class ManterClienteUI:
    @staticmethod
    def main():
        st.header("Manter cadastro de clientes")
        op_inserir, op_listar, op_atualizar, op_excluir=st.tabs(
            ["Inserir","Listar","Atualizar","Excluir"]
        )

        with op_inserir:
            with st.form("cliente_inserir", clear_on_submit=True):
                nome=st.text_input("Nome")
                email=st.text_input("E-mail")
                fone=st.text_input("Telefone")
                enviar=st.form_submit_button("Cadastrar")
            if enviar:
                if not nome.strip() or not email.strip():
                    st.error("Informe nome e email")
                else:
                    Service.cliente_inserir(nome.strip(), email.strip(), fone.strip())
                    st.success("Cliente cadastrado com sucesso")

        with op_listar:
            ManterClienteUI._listar()

        with op_atualizar:
            clientes = Service.cliente_listar()
            if clientes:
                opcoes = {f"{c.id} - {c.nome}": c for c in clientes}
                chave = st.selectbox("Cliente", opcoes, key="cliente_atualizar_id")
                cliente = opcoes[chave]
                with st.form("cliente_atualizar"):
                    nome = st.text_input("Nome", value=cliente.nome)
                    email = st.text_input("E-mail", value=cliente.email)
                    fone = st.text_input("Telefone", value=cliente.fone)
                    enviar = st.form_submit_button("Salvar alterações")
                if enviar:
                    Service.cliente_atualizar(cliente.id, nome.strip(), email.strip(), fone.strip())
                    st.success("Cliente atualizado.")
            else:
                st.info("Nenhum cliente cadastrado.")

        with op_excluir:
            clientes = Service.cliente_listar()
            if clientes:
                opcoes = {f"{c.id} - {c.nome}": c for c in clientes}
                chave = st.selectbox("Cliente", opcoes, key="cliente_excluir_id")
                cliente = opcoes[chave]
                if st.button("Excluir cliente", type="primary"):
                    Service.cliente_excluir(cliente.id)
                    st.success("Cliente excluído.")
            else:
                st.info("Nenhum cliente cadastrado.")

    @staticmethod
    def _listar():
        clientes = Service.cliente_listar()
        if clientes:
            st.dataframe(pd.DataFrame([vars(c) for c in clientes]), hide_index=True, use_container_width=True)
        else:
            st.info("Nenhum cliente cadastrado.")
