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
                senha=st.text_input("Senha", type="password")
                enviar=st.form_submit_button("Cadastrar")
            if enviar:
                if not nome.strip() or not email.strip() or not senha:
                    st.error("Informe nome e email")
                else:
                    try:
                        Service.cliente_inserir(nome.strip(), email.strip(), fone.strip(), senha)
                        st.success("Cliente cadastrado com sucesso")
                    except ValueError as erro:
                        st.error(str(erro))

        with op_listar:
            ManterClienteUI._listar()

        with op_atualizar:
            clientes = [c for c in Service.cliente_listar() if c.get_perfil() != "entregador"]
            if clientes:
                opcoes = {f"{c.get_id()} - {c.get_nome()}": c for c in clientes}
                chave = st.selectbox("Cliente", opcoes, key="cliente_atualizar_id")
                cliente = opcoes[chave]
                with st.form("cliente_atualizar"):
                    nome = st.text_input("Nome", value=cliente.get_nome())
                    email = st.text_input("E-mail", value=cliente.get_email())
                    fone = st.text_input("Telefone", value=cliente.get_fone())
                    senha = st.text_input("Nova senha", value=cliente.get_senha(), type="password")
                    enviar = st.form_submit_button("Salvar alterações")
                if enviar:
                    try:
                        Service.cliente_atualizar(cliente.get_id(), nome.strip(), email.strip(), fone.strip(), senha)
                        st.success("Cliente atualizado.")
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Nenhum cliente cadastrado.")

        with op_excluir:
            clientes = [c for c in Service.cliente_listar() if c.get_perfil() != "entregador"]
            if clientes:
                opcoes = {f"{c.get_id()} - {c.get_nome()}": c for c in clientes}
                chave = st.selectbox("Cliente", opcoes, key="cliente_excluir_id")
                cliente = opcoes[chave]
                if st.button("Excluir cliente", type="primary"):
                    try:
                        Service.cliente_excluir(cliente.get_id())
                        st.success("Cliente excluído.")
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Nenhum cliente cadastrado.")

    @staticmethod
    def _listar():
        clientes = [c for c in Service.cliente_listar() if c.get_perfil() != "entregador"]
        if clientes:
            for cliente in clientes:
                foto, dados = st.columns([1, 4])
                with foto:
                    if cliente.get_imagem():
                        st.image(cliente.get_imagem(), width=90)
                    else:
                        st.caption("Sem foto")
                with dados:
                    st.write(f"**{cliente.get_nome()}**")
                    st.write(f"ID: {cliente.get_id()} · E-mail: {cliente.get_email()} · Telefone: {cliente.get_fone()}")
        else:
            st.info("Nenhum cliente cadastrado.")
