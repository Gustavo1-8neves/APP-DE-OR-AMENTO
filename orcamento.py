import streamlit as st 
st.title('Orçamento de computador')
st.image('banner.png')
placa_mae = st.number_input('Digite o valor da placa mãe:',min_value= 0.0)
cpu  = st.number_input('Digite o valor da processador:',min_value= 0.0)
cooler = st.number_input('Digite o valor da cooler:',min_value= 0.0)
memoria = st.number_input('Digite o valor da memória:',min_value= 0.0)
gabinete = st.number_input('Digite o valor da gabinete:',min_value= 0.0)
teclado = st.number_input('Digite o valor da teclado:',min_value= 0.0)
mouse = st.number_input('Digite o valor da mouse:',min_value= 0.0)
monitor = st.number_input('Digite o valor da monitor:',min_value= 0.0)
fonte = st.number_input('Digite o valor da fonte:',min_value= 0.0)

total = (placa_mae + cpu + cooler + memoria + gabinete + teclado + mouse + monitor + fonte)

if st.button('Calcular'):
    st.success(total)

