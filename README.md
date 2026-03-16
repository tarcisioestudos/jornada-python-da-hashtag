# 🐍 Jornada Python: Da Automação à Inteligência Artificial

Repositório centralizado para o desenvolvimento de soluções em Python, abrangendo desde a automação de processos repetitivos até a implementação de infraestruturas de comunicação em tempo real e modelos preditivos.

---

## 🏛️ Estrutura do Repositório

O projeto está organizado em quatro módulos fundamentais, cada um com objetivos técnicos distintos:

### [Aula 01] Automação de Processos (RPA)
- **Domínio**: `/aula-01-automacao-bots`
- **Objetivo**: Acionar gatilhos de automação para controle de interface (mouse e teclado), visando o preenchimento de sistemas ERP e a gestão de arquivos locais.
- **Tecnologias**: `PyAutoGUI`, `Pyperclip`.

### [Aula 02] Análise de Dados
- **Domínio**: `/aula-02-analise-dados`
- **Objetivo**: Obter dados de fontes externas e realizar o tratamento de bases heterogêneas para a geração de insights estratégicos e relatórios de performance.
- **Tecnologias**: `Pandas`, `Openpyxl`.

### [Aula 03] Inteligência Artificial Preditiva
- **Domínio**: `/aula-03-ia-previsao`
- **Objetivo**: **Definir** e treinar modelos de Machine Learning para a análise de comportamento de crédito, visando a predição de scores com alta acurácia.
- **Tecnologias**: `Scikit-learn` (Random Forest, KNN).

### [Aula 04] Chatbots e Comunicação Real-Time
- **Domínio**: `/aula-04-chatbot-ia`
- **Objetivo**: Gerar interfaces de conversação via LLM e estabelecer a infraestrutura necessária para chats multiponto em tempo real.
- **Tecnologias**: `Streamlit`, `Flask-SocketIO`, `OpenAI API`.

---

## 🛠️ Tecnologias e Ferramentas

Para o funcionamento pleno dos projetos, as seguintes bibliotecas são essenciais:

* **Interface & Web**: `streamlit`, `flask`, `flask-socketio`, `simple-websocket`
* **Inteligência Artificial**: `openai`, `scikit-learn`
* **Dados**: `pandas`, `openpyxl`
* **Automação**: `pyautogui`, `pyperclip`

---

## 🛠️ Configuração do Ambiente

Para garantir que todos os módulos do repositório funcionem corretamente, é necessário obter as bibliotecas base. O projeto foi desenvolvido utilizando **Python 3.10+**.

### Instalação de Dependências

Para instalar todas as bibliotecas de uma só vez (Automação, Dados, IA e Web), execute o comando abaixo no terminal da raiz do projeto:

```bash
pip install -r requerimentos.txt
```

**Nota:** Caso prefira instalar manualmente os pacotes principais, eles são: pyautogui, pandas, scikit-learn, streamlit, openai, flask-socketio.

---

## 🚀 Diretrizes de Execução

Cada módulo possui seu próprio `README.md` com instruções específicas de configuração de ambiente e bibliotecas. 

1.  Navegue até o diretório da aula desejada.
2.  Siga as instruções de instalação de dependências via `pip`. Ou siga as instruções da seção  Configuração do Ambiente.
3.  Execute o script principal conforme orientado na documentação local.

---

**Nota de Governança**: Este repositório prioriza a separação de responsabilidades, mantendo os protocolos de comunicação e os modelos de IA devidamente isolados para garantir a integridade do código.

