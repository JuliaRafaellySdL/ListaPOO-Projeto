import streamlit as st
from service import Service

class AutenticacaoUI:
    @staticmethod
    def main():
        st.subheader("Acesse sua conta ou abara uma conta.")
        entrar, cadastrar = st.tabs(["Entrar", "Abrir conta"])

        with entrar:
            with st.form("login"):
                email=st.text_input("E-mail")
                senha=st.text_input("Senha", type="password")
                enviar=st.form_submit_button("Entrar")

            if enviar:
                usuario=Service.cliente_autenticar(email, senha)
                if usuario:
                    st.session_state.usuario={
                        "id": usuario["id"],
                        "nome": usuario["nome"],
                        "email": usuario["email"],
                        "perfil":usuario["perfil"],
                    }
                    st.session_state.usuario_id = usuario["id"]
                    st.session_state.usuario_nome = usuario["nome"]
                    st.session_state.usuario_email = usuario["email"]
                    st.session_state.carrinho={}
                    st.rerun()
                else:
                    st.error("E-mail ou senha inválidos")

        with cadastrar:
            with st.form("abrir_conta", clear_on_submit=True):
                nome=st.text_input("Nome")
                email=st.text_input("E-mail")
                telefone=st.text_input("Telefone")
                perfil=st.selectbox("Tipo de conta", ["cliente", "entregador"])
                senha=st.text_input("Senha", type="password")
                enviar=st.form_submit_button("Criar conta")

            if enviar:
                try:
                    Service.cliente_cadastrar(nome,email,telefone,senha,perfil)
                    st.success("Conta criada com sucesso")
                except ValueError as erro:
                    st.error(str(erro))
