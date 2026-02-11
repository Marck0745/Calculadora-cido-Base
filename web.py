import streamlit as st

st.title("Calculadora de Equilibrio Ácido-Base")

ph = st.number_input("Qué valor de pH tienes?", format="%.2f")

if ph > 0:
    if ph < 7.35:
        st.error("Presenta acidemia")
        pCO2a = st.number_input("Presión de CO2:", key="p1")
        CHCO3a = st.number_input("Bicarbonato:", key="b1")
        if pCO2a < 35 and CHCO3a < 22:
            st.success("Acidosis metabólica")
            st.warning ("Se compensa con alcalosis respiratoria")
        elif pCO2a > 45 and CHCO3a > 26: # Valor corregido para acidosis
            st.success("Acidosis respiratoria")
            st.warning ("Se compensa con Alcalosis metabolica")
        else:
            st.error ("Los valores son normales/No se puede calcular valores mixtos.")
            
    elif ph > 7.45:
        st.warning("Presenta alcalemia")
        pCO2b = st.number_input("Presión de CO2:", key="p2")
        CHCO3b = st.number_input("Bicarbonato:", key="b2")
        if pCO2b < 35 and CHCO3b <26:
            st.success("Alcalosis respiratoria")
            st.warning (" Se compensa con acidosis metabolica")
        elif CHCO3b > 26 and pCO2b >35:
            st.success("Alcalosis metabólica")
            st.warning ("Se compensa con acidosis respiratoria")
        else:
             st.error ("Los valores son normales/No se puede calcular valores mixtos.")
    else:
        st.info("El pH está en rango normal")
