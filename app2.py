import streamlit as st
import random

# Página

st.set_page_config(
    page_title="Calculadora STF 2.0",
    page_icon="🖨️",
    layout="centered"
)

cola, colb = st.columns(2)
with cola: 
    st.title("🖨️ Calculadora de costos 2.0")


with colb:
    st.image("https://acdn-us.mitiendanube.com/stores/005/964/772/themes/common/logo-1408711030-1743521384-8533f0e34247b8ac6d968963cc4cb8fb1743521384-480-0.webp")


st.caption("Calculá el costo real de cada impresión y definí tu precio de venta.")


st.divider()

tab1, tab2 = st.tabs(["Modo Simple", "Modo Multicolor"])


with tab1:
    st.header("Modo Simple")
    # Filamento
    st.subheader("🧵 Filamento")
    col1, col2, col3= st.columns(3)
    with col1:
        peso_gramos = st.number_input(
            "Peso de la impresión (gramos)",
            min_value=0.0,
            value=20.0,
            step=1.0,
            help="El dato lo sacás del Slicer",
        )
    with col2:
        precio_filamento_kg = st.number_input(
            "Precio del filamento ($/kg)",
            min_value=0.0,
            value=15500.0,
            step=100.0,
            help="Precio que pagaste por el rollo de 1 kg.",
        )
    with col3:
        serie = st.number_input(
            "Cantidad de piezas",
            min_value=1,
            value=1,
            step=1,
            help="Cantidad de piezas a imprimir"
        )
    # Cálculo del costo de filamento
    costo_filamento = (peso_gramos / 1000) * precio_filamento_kg * serie
    st.metric("Costo de filamento", f"${costo_filamento:,.2f}")
    st.divider()
    # Cálculo de Electricidad
    st.subheader("⚡ Electricidad")
    col3, col4, col5 = st.columns(3)
    with col3:
        potencia_watts = st.number_input(
            "Potencia de la impresora (W)",
            min_value=0.0,
            value=120.0,
            step=10.0,
            help="Consumo promedio de tu impresora. Lo sacás de las especificaciones de tu máquina. Las FDM suelen estar entre 100-300W.",
        )
    with col4:
        horas_impresion = st.number_input(
            "Horas de impresión",
            min_value=0.0,
            value=2.0,
            step=0.5,
            help="Tiempo total de impresión en horas.",
        )
    with col5:
        precio_kwh = st.number_input(
            "Precio del kWh ($)",
            min_value=0.0,
            value=100.0,
            step=1.0,
            help="Revisá tu factura de luz o en la página de tu proveedor.",
        )
    costo_electricidad = (potencia_watts / 1000) * horas_impresion * precio_kwh
    st.metric("Costo de electricidad", f"${costo_electricidad:,.2f}")
    st.divider()
    # Costo adicionales
    with st.expander("➕ Costos adicionales (opcional)"):
        st.caption("Podés sumar otros costos como diseño propio, prototipos, fallas, desgaste de la impresora, postprocesado, etc.")
        costo_extra = st.number_input(
            "Costos extra ($)",
            min_value=0.0,
            value=0.0,
            step=100.0,
        )
    st.divider()
    # Margen de ganancia
    st.subheader("📈 Margen de ganancia")
    margen = st.slider(
        "Margen de ganancia (%)",
        min_value=0,
        max_value=500,
        value=30,
        step=5,
        help="Porcentaje de ganancia sobre el costo total.",
    )
    st.divider()
    # Resultados
    st.subheader("💰 Resumen de costos")
    costo_total = costo_filamento + costo_electricidad + costo_extra
    ganancia = costo_total * (margen / 100)
    precio_venta = costo_total + ganancia
    col6, col7, col8 = st.columns(3)
    with col6:
        st.metric(
            label="Costo total",
            value=f"${costo_total:,.2f}",
            help="Filamento + electricidad + extras",
        )
    with col7:
        st.metric(
            label="Ganancia",
            value=f"${ganancia:,.2f}",
            delta=f"{margen}% de margen",
        )
    with col8:
        st.metric(
            label="💵 Precio de venta",
            value=f"${precio_venta:,.2f}",
        )
    # Desglose visual
    st.divider()
    st.caption("📊 Porcentajes sobre el costo total")
    if costo_total > 0:
        desglose = {
            "🧵 Filamento": costo_filamento,
            "⚡ Electricidad": costo_electricidad,
            "➕ Extras": costo_extra,
        }
        # Barras de progreso
        for nombre, valor in desglose.items():
            porcentaje = (valor / costo_total) * 100 if costo_total > 0 else 0
            st.write(f"{nombre}: **${valor:,.2f}** ({porcentaje:.1f}%)")
            st.progress(porcentaje / 100)
    else:
        st.info("Ingresá valores para ver el desglose.")
    st.divider()
    st.caption(
        "💡 Tip: Este precio no incluye tu tiempo de trabajo ni el desgaste de tu máquina "
        "de las boquillas o la cama. Tampoco si hiciste el diseño ¡Consideralo en 'Costos adicionales'!"
    )
        
with tab2:

    # Filamentos
    # Funciones
    def colornuevo():
        return "#{:06x}".format(random.randint(0, 0xFFFFFF))

    # Inicializa el estado de la sesión
    if 'filas' not in st.session_state:
        st.session_state.filas = [{"id": 0, "color_inicial": colornuevo()}]

    def agregar_fila():
        nuevo_id = len(st.session_state.filas)
        st.session_state.filas.append({"id": nuevo_id, "color_inicial": colornuevo()})

    def borrar_fila():
        if len(st.session_state.filas) > 1:  # Para no borrar todos
            st.session_state.filas.pop()

    st.header("Multicolor")
    st.subheader("🧵 Gestión de Colores")

    # Botones
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        st.button("➕ Agregar Color", on_click=agregar_fila, use_container_width=True)
    with col_btn2:
        st.button("🗑️ Borrar Color", on_click=borrar_fila, use_container_width=True)

    costo_filamento_multi = 0.0
    peso_total_acumulado = 0.0

    # Filas
    for i, fila in enumerate(st.session_state.filas):
        with st.container():
            c1, c2, c3 = st.columns([0.5, 2, 2])
            with c1:
                st.color_picker(f"Color {i+1}", value=fila["color_inicial"], key=f"cp_{i}")
            with c2:
                p_gramos = st.number_input(f"Peso Color {i+1} (gramos)", min_value=0.0, step=1.0, key=f"peso_{i}")
            with c3:
                p_precio = st.number_input(f"Precio Color {i+1} ($/kg)", min_value=0.0, value=15500.0, step=500.0, key=f"precio_{i}")
            
            costo_filamento_multi += (p_gramos / 1000) * p_precio
            peso_total_acumulado += p_gramos
 
    c4, c5 = st.columns(2)

    with c4:
        s = st.number_input("Cantidad de piezas", min_value=1, value=1, step=1)
    
    with c5:
        p_purga = st.number_input("Porcentaje de Purgas (%)", min_value=0, step=1, key="purgas_multi")
    
    costo_serie = s * costo_filamento_multi
    adicional_purgas = (costo_serie * p_purga) / 100
    costo_total_tab2 = costo_serie + adicional_purgas
    gramos_purgas = (peso_total_acumulado * p_purga) / 100
    peso_final_con_purgas = (peso_total_acumulado + gramos_purgas) * s

    st.divider()

    c6,c7 = st.columns (2)
    with c6:
        st.metric("Costo Total de Filamentos", f"${costo_total_tab2:,.2f}")

    with c7:
        st.metric("Peso del Modelo y las purgas", f"{peso_final_con_purgas} grs")

    st.divider()

    # Cálculo de Electricidad
    st.subheader("⚡ Electricidad")

    c8, c9, c10 = st.columns(3)

    with c8:
        potencia_watts2 = st.number_input(
            "Potencia de la impresora (W)",
            min_value=0.0,
            value=120.0,
            step=10.0,
            help="Consumo promedio de tu impresora. Lo sacás de las especificaciones de tu máquina. Las FDM suelen estar entre 100-300W.",
            key="potencia_multi"
        )

    with c9:
        horas_impresion2 = st.number_input(
            "Horas de impresión",
            min_value=0.0,
            value=2.0,
            step=0.5,
            help="Tiempo total de impresión en horas.",
            key="Horas_multi"
        )


    with c10:
        precio_kwh2 = st.number_input(
            "Precio del kWh ($)",
            min_value=0.0,
            value=100.0,
            step=1.0,
            help="Revisá tu factura de luz o en la página de tu proveedor.",
            key="Precio_multi"
        )

    costo_electricidad2 = (potencia_watts2 / 1000) * horas_impresion2 * precio_kwh2

    st.metric("Costo de electricidad", f"${costo_electricidad2:,.2f}")

    st.divider()

    # Costo adicionales


    with st.expander("➕ Costos adicionales (opcional)"):
        st.caption("Podés sumar otros costos como diseño propio, prototipos, fallas, desgaste de la impresora, postprocesado, etc.")
    
    
    
    
        costo_extra2 = st.number_input(
            "Costos extra ($)",
            min_value=0.0,
            value=0.0,
            step=100.0,
            key="Extras_multi"
        )
    
    
    st.divider()
    
    
    # Margen de ganancia
    
    st.subheader("📈 Margen de ganancia")
    
    margen2 = st.slider(
        "Margen de ganancia (%)",
        min_value=0,
        max_value=500,
        value=30,
        step=5,
        help="Porcentaje de ganancia sobre el costo total.",
        key="margen_multi"
    )
    
    st.divider()
    
    # Resultados
    
    
    st.subheader("💰 Resumen de costos")
    
    
    costo_total2 = costo_total_tab2 + costo_electricidad2 + costo_extra2
    ganancia2 = costo_total2 * (margen2 / 100)
    precio_venta2 = costo_total2 + ganancia2
    
    
    c11, c12, c13 = st.columns(3)
    
    
    
    
    with c11:
        st.metric(
            label="Costo total",
            value=f"${costo_total2:,.2f}",
            help="Filamento + electricidad + extras",
        )
    
    
    
    
    with c12:
        st.metric(
            label="Ganancia",
            value=f"${ganancia2:,.2f}",
            delta=f"{margen2}% de margen",
        )
    
    
    
    
    with c13:
        st.metric(
            label="💵 Precio de venta",
            value=f"${precio_venta2:,.2f}",
        )
    
    
    # Desglose visual
    
    
    st.divider()
    
    
    st.caption("📊 Porcentajes sobre el costo total")
    
    
    
    
    
    
    if costo_total2 > 0:
    
    
        desglose2 = {
    
    
            "🧵 Filamento": costo_total_tab2,
    
    
            "⚡ Electricidad": costo_electricidad2,
    
    
            "➕ Extras": costo_extra2,
    
    
        }
    
    
        # Barras de progreso
    
    
        for nombre, valor in desglose2.items():
    
    
            porcentaje2 = (valor / costo_total2) * 100 if costo_total2 > 0 else 0
    
    
            st.write(f"{nombre}: **${valor:,.2f}** ({porcentaje2:.1f}%)")
    
    
            st.progress(porcentaje2 / 100)
    
    
    else:
    
    
        st.info("Ingresá valores para ver el desglose.")
    
    
    st.divider()
    st.caption(
        "💡 Tip: Este precio no incluye tu tiempo de trabajo ni el desgaste de tu máquina "
        "de las boquillas o la cama. Tampoco si hiciste el diseño ¡Consideralo en 'Costos adicionales'!"
    )
    
    
    
    
    
    
    
    

















        

        

        

        
        
        
        
        
        
        
        

        
        
        
        
        
        
        
        

        

        

        

        

        
        

        

        
        
        
        
        
        
        
        

        
        
        
        
        
        
        
        

        
        
        
        
        
        
        
        


        

        

        

        

        
        

        
        
        
        
        
        

        

        

        

        
        
        
        
        
        
        
        

        

        

        

        
        
        

        

        
        
        
        
        
        

        
        
        
        
        
        

        
        
        
        
        

        

        

        

        

        

        

        

        

        

        

        

        

        

        

        

        

        
        
        
        
        







