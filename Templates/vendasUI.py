import pandas as pd
import streamlit as st

from service import Service

class VendasUI:
    @staticmethod
    def main(idCliente=None):
        admin=idCliente is None
        st.header("Vendas realizadas" if admin else "Minhas compras")
        vendas=Service.venda_listar() if admin else Service.venda_listar_cliente(idCliente)
        clientes={c.id: c.nome for c in Service.cliente_listar()}
        if not vendas:
            st.info("Nenhuma compra registrada")
            return

        resumo=[]
        for venda in vendas:
            resumo.append({
                "Venda":venda.id, "Cliente": clientes.get(venda.idCliente, f"ID {venda.idCliente}") if admin else None,
                "Data": venda. data,
                "Itens": sum(int(item["quantidade"]) for item in venda.itens),
                "Total: ": venda.total,
            })
        if not admin:
            resumo = [{chave: valor for chave, valor in linha.items() if chave != "Cliente"} for linha in resumo]
        st.dataframe(pd.DataFrame(resumo), hide_index=True, use_container_width=True)

        opcoes = {f"Compra #{v.id} — {v.data} — R$ {v.total:.2f}": v for v in vendas}
        venda = opcoes[st.selectbox("Ver itens da compra", opcoes)]
        st.dataframe(pd.DataFrame([
            {"Produto": item["descricao"], "Quantidade": item["quantidade"],
             "Preço unitário (R$)": item["preco_unitario"],
             "Subtotal (R$)": item["preco_unitario"] * item["quantidade"]}
            for item in venda.itens
        ]), hide_index=True, use_container_width=True)
