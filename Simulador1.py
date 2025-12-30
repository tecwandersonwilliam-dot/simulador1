import streamlit as st
import math
import urllib.parse

# Configuração para Mobile
st.set_page_config(page_title="Subestação Pro", page_icon="⚡", layout="centered")

# Estilo para botões e métricas
st.markdown("""
    <style>
    div[data-testid="stMetricValue"] { font-size: 1.8rem !important; }
    .stButton button { width: 100%; height: 3.5rem; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

st.title("⚡ Monitor de Subestação")

v_fase_pri = st.number_input("TENSÃO FASE-NEUTRO NO PRIMÁRIO (V)", min_value=0.0, value=7967.0, step=1.0)

if v_fase_pri > 0:
    # --- CÁLCULOS ---
    v_linha_pri = v_fase_pri * math.sqrt(3)
    relacao = 36
    v_linha_sec = v_linha_pri / relacao
    v_fase_sec = v_linha_sec / math.sqrt(3)
    v_linha_qdc = v_linha_sec * 0.97
    v_fase_qdc = v_fase_sec * 0.97
    
    desvio = (v_linha_sec - 380) / 380 * 100
    abs_desvio = abs(desvio)

    # --- ALERTAS ---
    if abs_desvio > 10:
        st.error(f"🚨 **ALARME: DESVIO CRÍTICO** ({desvio:.1f}%)")
    elif abs_desvio >= 7:
        st.warning(f"⚠️ **NÍVEL CRÍTICO** ({desvio:.1f}%)")
    else:
        st.success(f"✅ **SISTEMA NORMAL** ({desvio:.1f}%)")

    # --- DISPLAYS ---
    col1, col2 = st.columns(2)
    col1.metric("TRAFO (L-L)", f"{v_linha_sec:.1f} V")
    col2.metric("TRAFO (F-N)", f"{v_fase_sec:.1f} V")

    st.subheader("📍 Tensão no Painel QDC (-3%)")
    col3, col4 = st.columns(2)
    col3.metric("Linha QDC", f"{v_linha_qdc:.1f} V")
    col4.metric("Fase QDC", f"{v_fase_qdc:.1f} V")

    # --- FUNÇÃO WHATSAPP ---
    # Montando a mensagem de texto
    mensagem = (
        f"*RELATÓRIO DE SUBESTAÇÃO*\n\n"
        f"🔹 *Primário:* {v_linha_pri:.0f}V (L-L)\n"
        f"🔹 *Saída Trafo:* {v_linha_sec:.1f}V (L-L)\n"
        f"🔹 *No Painel QDC:* {v_linha_qdc:.1f}V (L-L)\n"
        f"🔹 *Status:* {('OK' if abs_desvio < 7 else 'CRÍTICO')}\n\n"
        f"© Engenharia Wanderson William"
    )
    
    # Gerando o link de compartilhamento
    texto_url = urllib.parse.quote(mensagem)
    link_whatsapp = f"https://wa.me/?text={texto_url}"

    st.markdown(f"""
        <a href="{link_whatsapp}" target="_blank">
            <button style="width:100%; background-color:#25D366; color:white; border:none; padding:15px; border-radius:10px; font-weight:bold; cursor:pointer;">
                🟢 ENVIAR RESULTADO PELO WHATSAPP
            </button>
        </a>
    """, unsafe_allow_html=True)

st.markdown("---")
st.caption("© 2025 | Wanderson William")