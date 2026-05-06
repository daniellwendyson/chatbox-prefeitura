# 🏛️ Chatbot Prefeitura Inclusiva

Chatbot de atendimento público desenvolvido com linguagem popular e inclusiva, voltado para cidadãos que têm dificuldade com o jargão burocrático. O modelo foi treinado com fine-tuning para responder de forma clara, acessível e humana.

> Desenvolvido para o Hackathon 2026 — Inclusão Digital no Setor Público.

## ✨ Funcionalidades

- 💬 **Interface de chat estilo WhatsApp** — familiar e fácil de usar
- 🤖 **Modelo com fine-tuning** — GPT-3.5 treinado com dados de linguagem popular para atendimento municipal
- 🛡️ **Guardrails de entrada e saída:**
  - Bloqueio de linguagem ofensiva e agressiva
  - Proteção contra envio de dados pessoais (CPF, RG, cartão)
  - Correção automática de respostas inadequadas do bot
- 🎨 **Interface responsiva** com gradiente institucional e CSS personalizado

## 🛠️ Tecnologias

- [Streamlit](https://streamlit.io/) — interface web
- [OpenAI API](https://platform.openai.com/) — fine-tuning e inferência
- [python-dotenv](https://pypi.org/project/python-dotenv/) — gerenciamento de variáveis de ambiente

## 🚀 Como rodar localmente

**1. Clone o repositório**
```bash
git clone https://github.com/daniellwendyson/chatbox-prefeitura.git
cd chatbox-prefeitura
```

**2. Crie e ative o ambiente virtual**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

**3. Instale as dependências**
```bash
pip install -r requirements.txt
```

**4. Configure as variáveis de ambiente**
```bash
cp .env.example .env
# Abra o .env e preencha com sua chave da OpenAI
```

**5. Rode a aplicação**
```bash
streamlit run app.py
```

## 🧠 Fine-tuning (opcional)

Se quiser retreinar o modelo com novos dados:

**1.** Edite o arquivo `data.jsonl` com novos exemplos no formato:
```json
{"messages": [{"role": "user", "content": "pergunta popular"}, {"role": "assistant", "content": "resposta clara"}]}
```

**2.** Execute o script de treinamento:
```bash
python upload_and_train.py
```

**3.** Ao final, copie o ID do modelo gerado (`ft:gpt-3.5-turbo-...`) e atualize a variável `MODEL` em `app.py`.

## 📁 Estrutura do projeto

```
chatbox-prefeitura/
├── app.py                 # Interface Streamlit e guardrails
├── upload_and_train.py    # Script de fine-tuning
├── data.jsonl             # Dataset de treinamento
├── .env.example
├── requirements.txt
└── .gitignore
```

## ⚙️ Variáveis de ambiente

```env
OPENAI_API_KEY=sua_chave_aqui
```



Esse projeto tem um diferencial real — o fine-tuning com linguagem popular é uma ideia muito boa para acessibilidade. Vale destacar isso se for usar o README num portfólio. Quer que eu gere como arquivo para download?
