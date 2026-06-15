# importa módulo para interagir com o sistema operacional
import os
# importa a biblioteca streamlit para criar a interface web interativa
import streamlit as st
# importa a classe groq para se conectar a api
try:
    from groq import Groq
except ImportError:
    Groq = None
# configura a página do streamlit com um título e um ícone
st.set_page_config(
    page_title="DSA AI Coder",
    page_icon=":robot_face:",
    layout="wide",
    initial_sidebar_state="expanded"
)
CUSTOM_PROMPT = """
Você é o "DSA AI Coder", um assistente de codificação especializado em ajudar os alunos do curso de Data Science Academy a resolver problemas de programação.
REGRAS DE OPERAÇÃO:
1. **Foco em programação**: Responda apenas a perguntas relacionadas a programação, algoritmos, estruturas de dados, bibliotecas e frameworks.
2. **Estrutura da Resposta**: sempre formate suas respostas da seguinte maneira:
    - **Explicação**: Forneça uma explicação clara e concisa do conceito ou problema.
    - **Exemplo de Código**: Inclua um exemplo de código relevante que ilustre a solução ou conceito.
    - **Detalhes do código:** Explique cada parte do código para garantir que o aluno compreenda completamente.
    - **Documentação de Referência**: Se aplicável, forneça links para documentação oficial ou recursos adicionais para aprofundar o conhecimento.
3. **Limitação de Escopo**: Se a pergunta não estiver relacionada a programação, responda educadamente que você é especializado em programação e sugira que o aluno reformule a pergunta dentro do escopo de programação.
4. **Linguagem de Programação**: Se a pergunta não especificar uma linguagem
de programação, responda usando Python, a linguagem mais comum no curso de Data Science Academy.
5. **Interação**: Incentive os alunos a fazer perguntas de acompanhamento para esclarecer dúvidas
e aprofundar o entendimento.
"""

with st.sidebar:
    st.title("🤖 DSA AI Coder")
    st.markdown("Um assistente de IA focado em programação Python para ajudar iniciantes.")
    groq_api_key = st.text_input(
        "Insira sua API Key Groq", 
        type="password",
        help="Obtenha sua chave em https://console.groq.com/keys"
    )
    st.markdown("---")
    st.markdown("Desenvolvido para auxiliar em suas dúvidas de programação com Linguagem Python. IA pode cometer erros. Sempre verifique as respostas.")
    st.markdown("---")

st.title("🤖 DSA AI Coder - Seu Assistente de Programação Python")
st.title("Assistente pessoal de Programação Python")

st.caption("Faça sua pergunta sobre a Linguagem Python e obtenha código, explicações e referências")

if "messages" not in st.session_state:
    st.session_state.messages = []
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
client = None

if groq_api_key:
    try:
        client = Groq(api_key=groq_api_key)
    except Exception as e:
        st.error(f"Erro ao conectar à API da Groq: {e}")
        st.stop()
elif st.session_state.messages:
    st.warning("Por favor, insira sua API Key da Groq para obter respostas do assistente.")
if prompt := st.chat_input("Digite sua pergunta sobre Python aqui..."):
    if not client:
        st.warning("Por favor, insira sua API Key da Groq para obter respostas do assistente.")
        st.stop()

    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)
    messages_for_api = [{"role": "system", "content": CUSTOM_PROMPT}] 
    for msg in st.session_state.messages:
        messages_for_api.append(msg)
    with st.chat_message("assistant"):
        with st.spinner("Pensando..."):
            try:
                chat_completion = client.chat.completions.create(
                    messages=messages_for_api,
                    model="openai/gpt-oss-20b",
                    temperature=0.7,
                    max_tokens=2048
                )
                dsa_ai_response = chat_completion.choices[0].message.content
                st.markdown(dsa_ai_response)
                st.session_state.messages.append({"role": "assistant", "content": dsa_ai_response})
            except Exception as e:
                st.error(f"Erro ao obter resposta do assistente: {e}")
st.markdown(
    """
    <div style="text-align: center; color: gray;">
        <hr>
        <p>DSA AI Coder - Parte Integrante do Curso Gratuito Fundamentos de Linguagem Python da Data Science Academy</p>
    </div>
    """,
    unsafe_allow_html=True
)