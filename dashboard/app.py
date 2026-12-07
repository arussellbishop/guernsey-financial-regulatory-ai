import streamlit as st
from src.risk import temporal_filter
st.title('Guernsey regulatory AI — educational prototype')
st.warning('Synthetic observations only. Not calibrated or a regulatory finding.')
sequence=st.text_input('Synthetic binary observations','1,1,0,1')
try:
    values=[x.strip() for x in sequence.split(',')]
    if any(x not in ('0','1') for x in values): raise ValueError('Use 0 or 1')
    st.line_chart(temporal_filter([x=='1' for x in values]))
except ValueError as e:
    st.error(str(e))
