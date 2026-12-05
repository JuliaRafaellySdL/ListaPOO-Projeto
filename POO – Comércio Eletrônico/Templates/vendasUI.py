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
        if not vendas:
            st.info("Nenhuma compra registrada")
            return

        resumo=[]
        for venda in vendas:
            resumo.append({
                "Venda":venda.get_id(), "Cliente": clientes.get(venda.get_id_cliente(), f"ID {venda.get_id_cliente()}") if admin else None,
                "Data": venda.get_data(),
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
