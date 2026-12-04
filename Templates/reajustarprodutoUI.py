import streamlit as st

from service import Service


class ReajustarProdutoUI:
    @staticmethod
    def main():
        st.header("Reajustar preço dos produtos")
        st.write("Use um percentual positivo para aumentar os preços e negativo para aplicar uma promoção")
        with st.form("reajustar_precos"):
            percentual = st.number_input("Percentual (%)", value=0.0, step=1.0, format="%.2f")
            enviar = st.form_submit_button("Aplicar reajuste")
        if enviar:
            if percentual <= -100:
                st.error("O percentual precisa ser maior que -100%")
            elif not Service.produto_listar():
                st.info("Não há produtos cadastrados para reajustar")
            else:
                try:
                    Service.produto_reajustar(percentual)
                    st.success(f"Preços reajustados em {percentual:.2f}%")
                except ValueError as erro:
                    st.error(str(erro))
