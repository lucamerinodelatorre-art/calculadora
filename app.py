import streamlit as st

# 1. Configuración de la página
st.set_page_config(page_title="Salud 3º ESO", page_icon="🏥")

# Título y Descripción
st.title("Calculadora De Rebajas 🛍️📱")
st.markdown("Bienvenido. Introduce tus datos para calcular tu precio final.")
st.write("---") # Línea separadora

# 2. Entrada de Datos (Barra Lateral)
st.sidebar.header("Tus Datos")
precio_original = st.sidebar.number_input("Precio Original (€)", min_value=0, max_value=200, value=60)
descuento = st.sidebar.slider("Descuento (%)", 0.00, 50.00, 100.0)

# 3. Botón de Cálculo y Lógica
if st.button("Calcular Precio Final"):
    
    # Fórmula Matemática: Peso entre altura al cuadrado
    ahorro = precio_original * (descuento / 100)
    precio_final = precio_original - ahorro
    
    # 4. Mostrar Resultado con Diseño
    col1, col2 = st.columns(2)
    
    with col1:
        # Usamos metric para que el número se vea grande
        st.metric(label="El precio final es:", value=f"{precio_final:.2f} €")
        
    with col2:
        # Usamos condicionales (if/elif/else) para el diagnóstico
        if descuento < 25.00:
            st.warning("Buen Descuento")
            
        elif 25.00 <= descuento < 50.00:
            st.success("Gran Descuento!!!")    
        
        elif 50.00 <= descuento < 99.00:
            st.success("¡Menudo Chollo!")
            st.balloons() # ¡Premio!

        else:
            st.success("REGALADO!")
                      
            
    # Extra: Mostrar la fórmula usada (LaTeX)

