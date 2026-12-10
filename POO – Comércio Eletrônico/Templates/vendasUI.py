import pandas as pd
import streamlit as st

from service import Service

class VendasUI:
    @staticmethod
    def main(idCliente=None):
        admin=idCliente is None
        st.header("Vendas realizadas" if admin else "Minhas compras")
        vendas=Service.venda_listar() if admin else Service.venda_listar_cliente(idCliente)
        clientes={c.get_id(): c.get_nome() for c in Service.cliente_listar()}
        entregadores={c.get_id(): c.get_nome() for c in Service.cliente_listar() if c.get_perfil() == "entregador"}
        if not vendas:
            st.info("Nenhuma compra registrada")
            return

        resumo=[]
        for venda in vendas:
            resumo.append({
                "Venda":venda.get_id(), "Cliente": clientes.get(venda.get_id_cliente(), f"ID {venda.get_id_cliente()}") if admin else None,
                "Data": venda.get_data(),
                "Situação": venda.get_situacao(),
                "Entregador": entregadores.get(venda.get_id_entregador(), "Não atribuído"),
                "Itens": sum(int(item.get_quantidade()) for item in venda.get_itens()),
                "Total: ": venda.get_total(),
            })
        if not admin:
            resumo = [{chave: valor for chave, valor in linha.items() if chave != "Cliente"} for linha in resumo]
        st.dataframe(pd.DataFrame(resumo), hide_index=True, use_container_width=True)

        opcoes = {f"Compra #{v.get_id()} — {v.get_data()} — R$ {v.get_total():.2f}": v for v in vendas}
        venda = opcoes[st.selectbox("Ver itens da compra", opcoes)]
        st.dataframe(pd.DataFrame([
            {"Produto": item.get_descricao(), "Quantidade": item.get_quantidade(),
             "Preço unitário (R$)": item.get_preco_unitario(),
             "Subtotal (R$)": item.get_preco_unitario() * item.get_quantidade()}
            for item in venda.get_itens()
        ]), hide_index=True, use_container_width=True)
        produtos = {p.get_id(): p for p in Service.produto_listar()}
        for item in venda.get_itens():
            produto = produtos.get(item.get_id_produto())
            if produto and produto.get_imagem():
                st.image(produto.get_imagem(), width=140, caption=item.get_descricao())
        st.write(f"Situação da entrega: **{venda.get_situacao()}**")
        if admin and venda.get_situacao() != "pedido entregue":
            if entregadores:
                nomes = {f"{nome} (ID {id_entregador})": id_entregador for id_entregador, nome in entregadores.items()}
                selecionado = st.selectbox("Atribuir entregador", nomes)
                if st.button("Distribuir pedido", key=f"distribuir_{venda.get_id()}"):
                    try:
                        Service.venda_distribuir(venda.get_id(), nomes[selecionado])
                        st.success("Pedido enviado ao entregador.")
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))
            else:
                st.info("Cadastre um entregador para distribuir este pedido.")
