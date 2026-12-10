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
                    imagem = st.file_uploader("Imagem do produto", type=["png", "jpg", "jpeg", "webp"], key="produto_imagem_novo")
                    opcoes = {f"{c.get_id()} - {c.get_descricao()}": c.get_id() for c in categorias}
                    id_categoria = opcoes[st.selectbox("Categoria", opcoes)]
                    enviar = st.form_submit_button("Cadastrar")
                if enviar:
                    if not descricao.strip():
                        st.error("Informe a descrição do produto")
                    else:
                        try:
                            caminho = Service.produto_salvar_imagem(imagem) if imagem else ""
                            Service.produto_inserir(descricao.strip(), preco, estoque, id_categoria, caminho)
                            st.success("Produto cadastrado com sucesso")
                        except ValueError as erro:
                            st.error(str(erro))

        with aba_listar:
            ManterProdutoUI._listar()

        with aba_atualizar:
            produtos = Service.produto_listar()
            if produtos and categorias:
                opcoes = {f"{p.get_id()} - {p.get_descricao()}": p for p in produtos}
                produto = opcoes[st.selectbox("Produto", opcoes, key="produto_atualizar_id")]
                categoria_opcoes = {f"{c.get_id()} - {c.get_descricao()}": c.get_id() for c in categorias}
                ids = list(categoria_opcoes.values())
                atual = next((nome for nome, cid in categoria_opcoes.items() if cid == produto.get_id_categoria()), ids[0])
                with st.form("produto_atualizar"):
                    descricao = st.text_input("Descrição", value=produto.get_descricao())
                    preco = st.number_input("Preço (R$)", min_value=0.0, value=float(produto.get_preco()), step=0.01, format="%.2f")
                    estoque = st.number_input("Estoque", min_value=0, value=int(produto.get_estoque()), step=1)
                    imagem = st.file_uploader("Substituir imagem", type=["png", "jpg", "jpeg", "webp"], key=f"produto_imagem_{produto.get_id()}")
                    id_categoria = categoria_opcoes[st.selectbox("Categoria", categoria_opcoes, index=list(categoria_opcoes).index(atual))]
                    enviar = st.form_submit_button("Salvar alterações")
                if enviar:
                    try:
                        caminho = Service.produto_salvar_imagem(imagem) if imagem else produto.get_imagem()
                        Service.produto_atualizar(produto.get_id(), descricao.strip(), preco, estoque, id_categoria, caminho)
                        st.success("Produto atualizado")
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Cadastre produtos e categorias para usar esta opção")

        with aba_excluir:
            produtos = Service.produto_listar()
            if produtos:
                opcoes = {f"{p.get_id()} - {p.get_descricao()}": p for p in produtos}
                produto = opcoes[st.selectbox("Produto", opcoes, key="produto_excluir_id")]
                if st.button("Excluir produto", type="primary"):
                    try:
                        Service.produto_excluir(produto.get_id())
                        st.success("Produto excluído")
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Nenhum produto cadastrado")

    @staticmethod
    def _listar():
        produtos = Service.produto_listar()
        categorias = {c.get_id(): c.get_descricao() for c in Service.categoria_listar()}
        if produtos:
            for produto in produtos:
                if produto.get_imagem():
                    st.image(produto.get_imagem(), width=120, caption=produto.get_descricao())
            linhas = [{"id": p.get_id(), "descrição": p.get_descricao(), "preço": p.get_preco(),
                       "estoque": p.get_estoque(), "categoria": categorias.get(p.get_id_categoria(), f"ID {p.get_id_categoria()}")} for p in produtos]
            st.dataframe(pd.DataFrame(linhas), hide_index=True, use_container_width=True)
        else:
            st.info("Nenhum produto cadastrado.")
