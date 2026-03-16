# 🤖 Chatbots e Comunicação em Tempo Real (Aula 4)

Esta aula explorou duas frentes distintas de desenvolvimento de chats utilizando Python.

## 📂 Estrutura de Pastas

```text
aula-04-chatbot-ia/
├── 01-prototipo-ia-streamlit/      
│   ├── main.py                     # O Chatbot com IA (OpenAI + Streamlit)
│   └── conceitos_chat.py           # Estudo de estruturas (Listas/Dicionários)
│
├── 02-chat-web-flask/              
│   ├── templates/                  
│   │   ├── index.html              # Interface estilo WhatsApp (Oficial)
│   │   └── testes.html             # Esqueleto funcional para validação de envio
│   └── servidor.py                 # Backend que sustenta a conexão Socket.IO
│
└── README.md                       # Documentação técnica
```

### Dois Caminhos de Implementação

Esta aula foi dividida em dois projetos distintos para demonstrar diferentes capacidades do Python:

#### 1. Protótipo de IA com Streamlit (`/01-prototipo-ia-streamlit`)
* **Foco:** Lógica da Inteligência Artificial e experiência do usuário (UX).
* **Tecnologia:** `Streamlit` (Frontend rápido) + `OpenAI API` (Cérebro).
* **Dinâmica:** Um chat focado na interação Homem-Máquina. É a forma mais rápida de validar a lógica de um Chatbot e o histórico de mensagens.

#### 2. Infraestrutura de Chat Web com Flask (`/02-chat-web-flask`)
* **Foco:** Arquitetura de Redes e WebSockets.
* **Tecnologia:** `Flask` (Servidor) + `Socket.IO` (Comunicação em tempo real).
* **Dinâmica:** Um chat focado na interação entre múltiplos usuários (estilo WhatsApp), onde o servidor gerencia o tráfego de mensagens simultâneas entre diferentes máquinas.

## 🚀 Como Executar

### Protótipo Streamlit (IA)

```bash
pip install streamlit openai
streamlit run 01-prototipo-ia-streamlit/main.py
```

**Nota técnica:** A integração com a API da OpenAI está comentada por padrão. Para habilitar o chatbot real, descomente o bloco da API e comente a variável resposta_ia da seção de "Teste Local".

### Chat Web (Flask)

```bash
pip install flask flask-socketio simple-websocket
python 02-chat-web-flask/servidor.py
```
*Acesse em seu navegador: http://localhost:5000*

