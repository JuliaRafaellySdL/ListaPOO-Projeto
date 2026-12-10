import pandas as pd
import streamlit as st

from service import Service


class EntregasUI:
    @staticmethod
    def minhas_entregas():
        st.header("Minhas entregas")
        id_entregador = st.session_state.usuario["id"]
        vendas = Service.venda_listar_entregador(id_entregador)
        clientes = {c.get_id(): c.get_nome() for c in Service.cliente_listar()}
        if not vendas:
            st.info("Você ainda não tem pedidos atribuídos.")
            return
        st.dataframe(pd.DataFrame([{
            "Pedido": venda.get_id(), "Cliente": clientes.get(venda.get_id_cliente(), ""),
            "Data": venda.get_data(), "Total (R$)": venda.get_total(),
            "Situação": venda.get_situacao()
        } for venda in vendas]), hide_index=True, use_container_width=True)
        opcoes = {f"Pedido #{v.get_id()} — {v.get_situacao()}": v for v in vendas}
        venda = opcoes[st.selectbox("Pedido", opcoes)]
        for item in venda.get_itens():
            st.write(f"{item.get_quantidade()} × {item.get_descricao()} — R$ {item.get_preco_unitario():.2f}")
            produto = Service.produto_listar_id(item.get_id_produto())
            if produto and produto.get_imagem():
                st.image(Service.imagem_local(produto.get_imagem()), width=140)
        if venda.get_situacao() == "pedido enviado":
            if st.button("Confirmar entrega", type="primary"):
                try:
                    Service.venda_confirmar_entrega(venda.get_id(), id_entregador)
                    st.success("Entrega confirmada.")
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))

    @staticmethod
    def manter_entregadores():
        st.header("Manter cadastro de entregadores")
        inserir, listar, atualizar, excluir = st.tabs(["Inserir", "Listar", "Atualizar", "Excluir"])
        with inserir:
            with st.form("entregador_inserir", clear_on_submit=True):
                nome = st.text_input("Nome")
                email = st.text_input("E-mail")
                fone = st.text_input("Telefone")
                senha = st.text_input("Senha", type="password")
                enviar = st.form_submit_button("Cadastrar entregador")
            if enviar:
                try:
                    Service.cliente_cadastrar(nome, email, fone, senha, "entregador")
                    st.success("Entregador cadastrado.")
                except ValueError as erro:
                    st.error(str(erro))
        entregadores = [c for c in Service.cliente_listar() if c.get_perfil() == "entregador"]
        with listar:
            if entregadores:
                for entregador in entregadores:
                    foto, dados = st.columns([1, 4])
                    with foto:
                        if entregador.get_imagem():
                            st.image(Service.imagem_local(entregador.get_imagem()), width=90)
                        else:
                            st.caption("Sem foto")
                    with dados:
                        st.write(f"**{entregador.get_nome()}**")
                        st.write(f"ID: {entregador.get_id()} · E-mail: {entregador.get_email()} · Telefone: {entregador.get_fone()}")
            else:
                st.info("Nenhum entregador cadastrado.")
        opcoes = {f"{c.get_id()} — {c.get_nome()}": c for c in entregadores}
        with atualizar:
            if opcoes:
                selecionado = opcoes[st.selectbox("Entregador para atualizar", opcoes, key="entregador_atualizar")]
                with st.form("entregador_atualizar_form"):
                    nome = st.text_input("Nome", value=selecionado.get_nome())
                    email = st.text_input("E-mail", value=selecionado.get_email())
                    fone = st.text_input("Telefone", value=selecionado.get_fone())
                    senha = st.text_input("Senha", value=selecionado.get_senha(), type="password")
                    enviar = st.form_submit_button("Salvar")
                if enviar:
                    try:
                        Service.cliente_atualizar(selecionado.get_id(), nome, email, fone, senha, "entregador")
                        st.success("Cadastro atualizado.")
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Nenhum entregador cadastrado.")
        with excluir:
            if opcoes:
                selecionado = opcoes[st.selectbox("Entregador para excluir", opcoes, key="entregador_excluir")]
                if st.button("Excluir entregador", type="primary"):
                    try:
                        Service.cliente_excluir(selecionado.get_id())
                        st.success("Entregador excluído.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Nenhum entregador cadastrado.")
