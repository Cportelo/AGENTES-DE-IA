import os 
import streamlit as st 
from crewai import Agent, Task, Crew, Process, LLM

# AGENTES PRA ESTUDO 
st.header('Agentes para Estudo')
st.write("Informe o tema e gere material pra estudar")

tema = st.text_input('tema de estudo: ', placeholder='ex.: Algoritmos')
objetivo = st.text_input('Objetivo:', placeholder='Ex.: Entender conceitos')

executar = st.button('Gerar material de estudo')
api_key = 'CHAVE_API'

if executar:
    llm = LLM(
      model="groq/llama-3.3-70b-versatile",
      api_key=api_key
      temperature=0.3
    #temperature: define o nível de criatividade.
    # menor ou igual a 0.3 mais  determinístico
    # entre 0.4 e 0.7 equilibrado para explicação
    # maior que 0.7 mais criativo e menos previsível 