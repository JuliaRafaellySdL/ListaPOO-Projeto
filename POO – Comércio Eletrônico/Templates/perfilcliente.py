import streamlit as st

from service import Service

class PerfilClienteUI:
    @staticmethod
    def main():
        st.header("Meu perfil")
        cliente = Service.cliente_listar_id(st.session_state["usuario_id"])
        if cliente is None:
            st.error("Não foi possível localizar seu cadastro. Saia e entre novamente.")
            return

        if cliente.get_imagem():
            st.image(cliente.get_imagem(), width=160, caption="Foto de perfil atual")
        imagem = st.file_uploader("Adicionar ou trocar foto de perfil", type=["png", "jpg", "jpeg", "webp"])

        nome = st.text_input("Informe o novo nome", value=cliente.get_nome())
        email = st.text_input("Informe o novo e-mail", value=cliente.get_email())
        fone = st.text_input("Informe o novo fone", value=cliente.get_fone())
        senha = st.text_input("Informe a nova senha", value=cliente.get_senha(), type="password")
        if st.button("Atualizar meu perfil"):
            try:
                caminho_imagem = Service.cliente_salvar_imagem(imagem) if imagem else cliente.get_imagem()
                Service.cliente_atualizar(cliente.get_id(), nome, email, fone, senha, imagem=caminho_imagem)
                st.session_state.usuario.update({"nome": nome.strip(), "email": email.strip().lower()})
                st.session_state["usuario_nome"] = nome.strip()
                st.session_state["usuario_email"] = email.strip().lower()
                st.success("Perfil atualizado com sucesso.")
            except ValueError as erro:
                st.error(str(erro))
