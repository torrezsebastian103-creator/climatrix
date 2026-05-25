import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Configuración de página estilo Dashboard Profesional
st.set_page_config(page_title="CLIMATRIX - Predicción Climática", layout="wide")

# Estilo personalizado para replicar la interfaz de tu imagen
st.markdown("""
    <style>
        [data-testid="stSidebar"] {
            background-color: #0E1E38 !important;
        }
        [data-testid="stSidebar"] * {
            color: white !important;
        }
        .stButton>button {
            background-color: #4361EE !important;
            color: white !important;
            font-weight: bold;
            width: 100%;
            border-radius: 8px;
        }
        .card {
            background-color: #F8F9FA;
            padding: 15px;
            border-radius: 10px;
            text-align: center;
            box-shadow: 1px 1px 5px rgba(0,0,0,0.05);
            border: 1px solid #E2E8F0;
        }
    </style>
""", unsafe_allow_html=True)

# --- MENÚ LATERAL (SIDEBAR) ---
with st.sidebar:
    st.title("❄️ CLIMATRIX")
    st.caption("Sistema Inteligente de Predicción Climática")
    st.write("---")
    st.markdown("🔹 **Inicio**")
    st.markdown("📈 **Predicción**")
    st.markdown("📊 **Gráficas**")
    st.markdown("🗂️ **Datos**")
    st.markdown("∑ **Modelo Matemático**")
    st.markdown("ℹ️ **Acerca de**")

# --- CUERPO PRINCIPAL ---
st.title("¡Bienvenido a CLIMATRIX!")
st.caption("Ingresa los datos climáticos para generar una predicción.")

st.write("##")
st.markdown("##### 💧 INGRESO DE DATOS CLIMÁTICOS")

# Fila de controles (Sliders) igual a tu imagen
col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 0.8])

with col1:
    t_inicial = st.slider("🌡️ Temperatura Inicial (°C)", -10, 50, 30)
with col2:
    humedad = st.slider("💧 Humedad (%)", 0, 100, 70)
with col3:
    viento = st.slider("💨 Velocidad del viento (km/h)", 0, 100, 15)
with col4:
    t_simulacion = st.slider("🕒 Tiempo de simulación (horas)", 1, 48, 12)
with col5:
    st.write("##") 
    btn_generar = st.button("Generar Predicción")

# Definición de la EDO de tu imagen: d²T/dt² + a(dT/dt) + bT = 0
def edo_clima(t, y, v_viento, h_humedad):
    T, v = y
    a = v_viento * 0.015 
    b = h_humedad * 0.001
    return [v, -a * v - b * T]

# Resolver EDO
t_span = (0, t_simulacion)
t_eval = np.linspace(0, t_simulacion, 100)
v0 = -0.32 

sol = solve_ivp(edo_clima, t_span, [t_inicial, v0], args=(viento, humedad), t_eval=t_eval)
temp_final = sol.y[0][-1]

st.write("---")
st.markdown("##### 📈 RESULTADOS DE LA PREDICCIÓN")

# Fila de tarjetas de resultados
card1, card2, card3, card4, card5 = st.columns(5)
with card1:
    st.markdown(f"<div class='card'><h6>Temperatura Inicial</h6><h3 style='color:#4A5568;'>{t_inicial} °C</h3></div>", unsafe_allow_html=True)
with card2:
    st.markdown(f"<div class='card'><h6>Humedad</h6><h3 style='color:#3182CE;'>{humedad} %</h3></div>", unsafe_allow_html=True)
with card3:
    st.markdown(f"<div class='card'><h6>Viento</h6><h3 style='color:#319795;'>{viento} km/h</h3></div>", unsafe_allow_html=True)
with card4:
    st.markdown(f"<div class='card'><h6>Temperatura Final (Estimada)</h6><h3 style='color:#DD6B20;'>{temp_final:.1f} °C</h3></div>", unsafe_allow_html=True)
with card5:
    st.markdown("<div class='card'><h6>Tendencia</h6><h6 style='color:#38A169;'>📉 La temperatura disminuirá con el tiempo.</h6></div>", unsafe_allow_html=True)

st.write("---")

# Fila Inferior: Gráfica (Izquierda) y Tabla (Derecha)
col_grafica, col_tabla = st.columns([1.2, 0.8])

with col_grafica:
    st.write("📊 **GRÁFICA DE PREDICCIÓN CLIMÁTICA**")
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(sol.t, sol.y[0], color="#2B6CB0", marker="o", markevery=8, linewidth=2)
    ax.set_xlabel("Tiempo (horas)", fontsize=9)
    ax.set_ylabel("Temperatura (°C)", fontsize=9)
    ax.set_ylim(10, 35)
    ax.grid(True, linestyle="--", alpha=0.4)
    st.pyplot(fig)
    
with col_tabla:
    st.write("🗂️ **TABLA DE DATOS**")
    horas_filtradas = np.arange(0, t_simulacion + 1, 2)
    horas_filtradas = horas_filtradas[horas_filtradas <= t_simulacion]
    temps_filtradas = np.interp(horas_filtradas, sol.t, sol.y[0])
    
    datos_tabla = []
    for h, temp in zip(horas_filtradas, temps_filtradas):
        datos_tabla.append({"Hora (h)": int(h), "Temperatura (°C)": f"{temp:.2f}"})
        
    st.dataframe(datos_tabla, use_container_width=True, hide_index=True)

st.write("---")
col_inf1, col_inf2 = st.columns(2)
with col_inf1:
    st.info("**MODELO MATEMÁTICO UTILIZADO:** Se utilizó una ecuación diferencial de segundo orden para modelar el comportamiento de la temperatura con respecto al tiempo: $\\frac{d^2T}{dt^2} + a\\frac{dT}{dt} + bT = 0$")
with col_inf2:
    st.success("**CONCLUSIÓN:** Gracias a las matemáticas y la programación, podemos simular y comprender mejor el comportamiento del clima, lo que permite tomar decisiones informadas para el cuidado del medio ambiente.")