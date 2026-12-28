
import streamlit as st

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Klar | Finanças",
    page_icon="💰",
    layout="wide"
)

# ==========================================
# IDENTIDADE VISUAL
# ==========================================

st.markdown("""
    <style>
        .block-container {
            padding-top: 2rem;
        }

        h1 {
            font-weight: 600;
            letter-spacing: -1px;
        }

        [data-testid="stMetric"] {
            background-color: rgba(128, 128, 128, 0.08);
            padding: 20px;
            border-radius: 12px;
        }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# CABEÇALHO
# ==========================================

st.title("Klar")
st.caption("Seu banco, seu jeito!")

st.divider()

# ==========================================
# NAVEGAÇÃO
# ==========================================

st.sidebar.title("Klar")

pagina = st.sidebar.radio(
    "Navegação",
    [
        "Visão geral",
        "Pessoa Física",
        "Pessoa Jurídica",
        "Movimentações",
        "Investimentos"
    ]
)

# ==========================================
# VISÃO GERAL
# ==========================================

if pagina == "Visão geral":

    st.subheader("Visão geral financeira")

    col1, col2, col3 = st.columns(3)

    col1.metric("Saldo total", "R$ 0,00")
    col2.metric("Receitas", "R$ 0,00")
    col3.metric("Despesas", "R$ 0,00")

    st.divider()

    st.subheader("Suas contas")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Pessoa Física")
        st.metric("Nubank PF", "R$ 0,00")

    with col2:
        st.markdown("### Pessoa Jurídica")
        st.metric("Nubank PJ", "R$ 0,00")

# ==========================================
# PESSOA FÍSICA
# ==========================================

elif pagina == "Pessoa Física":

    st.subheader("Pessoa Física")
    st.info("Área financeira pessoal em desenvolvimento.")

# ==========================================
# PESSOA JURÍDICA
# ==========================================

elif pagina == "Pessoa Jurídica":

    st.subheader("Pessoa Jurídica")
    st.info("Área financeira empresarial em desenvolvimento.")

# ==========================================
# MOVIMENTAÇÕES
# ==========================================

elif pagina == "Movimentações":

    st.subheader("Movimentações")
    st.info("Cadastro de receitas e despesas em desenvolvimento.")

# ==========================================
# INVESTIMENTOS
# ==========================================

elif pagina == "Investimentos":

    st.subheader("Investimentos")
    st.info("Controle de investimentos em desenvolvimento.")
