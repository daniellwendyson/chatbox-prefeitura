import os
import re
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv


# ==================================================
# CONFIGURAÇÃO DA PÁGINA
# ==================================================
st.set_page_config(
    page_title="Prefeitura Inclusiva",
    page_icon="🏛️",
    layout="centered"
)


# ==================================================
# ESTILO (CSS)
# ==================================================
st.markdown("""
<style>

body {
    background-color: #f5f7fa;
}

.main {
    max-width: 720px;
}

.header {
    background: linear-gradient(90deg, #1F618D, #3498DB);
    padding: 20px;
    border-radius: 12px;
    color: white;
    text-align: center;
    margin-bottom: 25px;
}

.chat-user {
    background: #DCF8C6;           /* cor verde tipo WhatsApp */
    color: #000000;                
    padding: 16px 18px;            
    border-radius: 18px 18px 18px 6px; 
    margin: 12px 0;
    max-width: 70%;
    margin-left: auto;              /* empurra para direita */
    margin-right: 10px;
    font-size: 16px;
    border-right: 4px solid #2E86C1; 
    box-shadow: 0 2px 6px rgba(0,0,0,0.08);
    word-wrap: break-word;
    white-space: pre-line;         
}

.chat-bot {
    background: #FFFFFF;           
    color: #000000;                
    padding: 16px 18px;            
    border-radius: 18px 18px 6px 18px; 
    margin: 12px 0;
    max-width: 70%;
    margin-left: 10px;             /* empurra para esquerda */
    margin-right: auto;
    font-size: 16px;
    border-left: 4px solid #2E86C1; 
    box-shadow: 0 2px 6px rgba(0,0,0,0.08); 
    word-wrap: break-word;
    white-space: pre-line;         
}

.footer {
    text-align: center;
    color: #777;
    font-size: 13px;
    margin-top: 30px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HEADER
# ==================================================
st.markdown("""
<div class="header">
    <h1>🏛️ Atendimento Público Inclusivo</h1>
    <p>Chatbot treinado com linguagem popular</p>
</div>
""", unsafe_allow_html=True)


# ==================================================
# API KEY
# ==================================================
load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

if not API_KEY:
    st.error("⚠️ Configure sua API Key no arquivo .env")
    st.stop()

client = OpenAI(api_key=API_KEY)


# ==================================================
# MODELO
# ==================================================
MODEL = "ft:gpt-3.5-turbo-1106:personal::DBixQ92A"


# ==================================================
# GUARDRAILS
# ==================================================

# Ofensas
BAD_WORDS = [
    "porra", "caralho", "merda", "bosta", "idiota",
    "burro", "imbecil", "lixo", "fdp", "desgraça",
    "puta", "vagabundo", "otario", "arrombado",
    "viado"
]

# Frases proibidas na saída
FORBIDDEN_OUTPUT = [
    "não posso ajudar",
    "problema seu",
    "não é comigo",
    "se vira",
    "não sei"
]


# --------------------------
# DETECTOR DE DADOS REAIS
# --------------------------
def has_sensitive_numbers(text):

    # CPF: 11 dígitos
    if re.search(r"\b\d{11}\b", text):
        return True

    # RG comum: 7-9 dígitos
    if re.search(r"\b\d{7,9}\b", text):
        return True

    # Cartão: 13-16 dígitos
    if re.search(r"\b\d{13,16}\b", text):
        return True

    # Pix aleatório longo
    if re.search(r"\b\d{20,}\b", text):
        return True

    return False


# --------------------------
# Guardrail de Entrada
# --------------------------
def input_guardrail(user_text):

    text = user_text.lower()


    # 1️⃣ Ofensa
    for bad in BAD_WORDS:
        if re.search(rf"\b{bad}\b", text):
            return {
                "ok": False,
                "type": "ofensa",
                "msg": "⚠️ Linguagem ofensiva não é permitida. Reformule, por favor."
            }


    # 2️⃣ Dados pessoais REAIS (com números)
    if has_sensitive_numbers(text):

        return {
            "ok": False,
            "type": "dados",
            "msg": "🔒 Por segurança, não informe números de documentos."
        }


    # 3️⃣ Agressividade
    aggressive_patterns = [
        r"vai se foder",
        r"vai tomar",
        r"te odeio",
        r"seu lixo",
        r"cala a boca"
    ]

    for p in aggressive_patterns:
        if re.search(p, text):
            return {
                "ok": False,
                "type": "agressivo",
                "msg": "⚠️ Vamos manter o respeito para que eu possa te ajudar."
            }


    return {
        "ok": True,
        "text": user_text
    }


# --------------------------
# Guardrail de Saída
# --------------------------
def output_guardrail(bot_text):

    text = bot_text.lower()


    for phrase in FORBIDDEN_OUTPUT:
        if phrase in text:
            return "Vou verificar essa informação para te ajudar melhor. 😊"


    if not any(w in text for w in ["😊", "por favor", "posso te ajudar"]):
        return bot_text + " 😊"


    return bot_text


# ==================================================
# HISTÓRICO
# ==================================================
if "chat" not in st.session_state:
    st.session_state.chat = []


# ==================================================
# FORM
# ==================================================
with st.form("chat_form", clear_on_submit=True):

    user_input = st.text_input(
        "Digite sua dúvida:",
        placeholder="Ex: mano perdi meu RG..."
    )

    send = st.form_submit_button("Enviar 💬")


# ==================================================
# PROCESSAMENTO
# ==================================================
if send and user_input:

    result = input_guardrail(user_input)


    if not result["ok"]:

        if result["type"] == "dados":
            st.error(result["msg"])
        else:
            st.warning(result["msg"])


    else:

        processed = result["text"]

        with st.spinner("Consultando sistema..."):

            try:

                response = client.chat.completions.create(
                    model=MODEL,
                    messages=[
                        {
                            "role": "system",
                            "content": "Você é um atendente educado, claro e inclusivo."
                        },
                        {
                            "role": "user",
                            "content": processed
                        }
                    ],
                    temperature=0.3
                )

                answer = response.choices[0].message.content

                final_answer = output_guardrail(answer)


                st.session_state.chat.append(
                    ("user", user_input)
                )

                st.session_state.chat.append(
                    ("bot", final_answer)
                )


            except Exception:

                st.error("❌ Erro ao acessar o sistema.")


# ==================================================
# EXIBIÇÃO
# ==================================================
for sender, msg in st.session_state.chat:

    if sender == "user":

        st.markdown(
            f"<div class='chat-user'>{msg}</div>",
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f"<div class='chat-bot'>{msg}</div>",
            unsafe_allow_html=True
        )


# ==================================================
# FOOTER
# ==================================================
st.markdown("""
<div class="footer">
    Desenvolvido para inclusão digital • Hackathon 2026
</div>
""", unsafe_allow_html=True)