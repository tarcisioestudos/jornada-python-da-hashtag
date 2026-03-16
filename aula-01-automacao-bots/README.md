# Projeto: Automação de Cadastro de Produtos (Python RPA - Aula 1)

Este projeto automatiza o cadastro massivo de informações em um sistema web, eliminando o trabalho manual repetitivo e reduzindo a zero a chance de erros de digitação. 

## 📝 O Problema
Imagine que você recebeu uma base de dados com centenas de produtos que precisam ser cadastrados um a um. Fazer isso manualmente levaria dias e seria extremamente exaustivo. 

**O desafio proposto:**
* Imagine que você tenha 500 informações para cadastrar. Seria um trabalho de dias.
* No arquivo atual, temos **264 linhas** de informação.
* Cada item exige o preenchimento de **6 campos** (Código, Marca, Tipo, Categoria, Preço Unitário e Custo).
* Total de ações manuais: Aproximadamente **1.584 preenchimentos**.

**A solução:**
Um script em Python que controla o mouse e o teclado para realizar o login e cadastrar todos os produtos automaticamente, extraindo as informações diretamente de um arquivo `.csv`.

---

## 📁 Estrutura do Projeto

A organização dos arquivos dentro da pasta `aula-01-automacao-bots/` é a seguinte:

```text
aula-01-automacao-bots/
├── criar_base.py      # Script para gerar/resetar a base de dados de teste
├── gabarito.py        # Código principal da automação (solução final)
├── pegar_posicao.py   # Utilitário para mapear coordenadas (X, Y) na tela
├── produtos.csv       # Base de dados com os itens a serem cadastrados
└── README.md          # Documentação do projeto
```

---

## 🚀 Como a Automação Funciona

Ao executar o `gabarito.py`, o robô realiza as seguintes ações de forma sequencial:

1.  **Abrir o navegador:** Inicia o Google Chrome através de comandos de sistema.
2.  **Acessar o sistema:** Navega até a URL do projeto e realiza o login com as credenciais.
3.  **Inserir informações:** O script utiliza a biblioteca `pandas` para ler o arquivo `produtos.csv` e preencher cada campo do formulário (Código, Marca, Tipo, etc.).
4.  **Enviar informações:** Após o preenchimento, o robô aciona a tecla `Enter` ou clica no botão de enviar.
5.  **Repetir o processo:** O robô itera sobre todas as linhas da base de dados (mais de 260 itens) até que o último produto seja cadastrado.



---

## 🐧 Notas Técnicas (Ambiente Linux/Ubuntu)

Durante o desenvolvimento no Linux, foram aplicadas soluções específicas para garantir a estabilidade e a execução do robô:

* **Servidor Gráfico:** O script exige o uso do **Xorg (X11)**. O servidor Wayland (padrão em versões modernas do Ubuntu) bloqueia a captura de coordenadas globais e o controle do mouse por scripts externos, o que faria o `pyautogui.position()` retornar valores estáticos.
* **Independência do Processo:** Para evitar que o navegador feche ao encerrar o terminal, o comando de abertura utiliza `setsid` e `&`, desvinculando o Chrome do processo pai.
* **Tratamento de Interface:** Implementamos o uso da tecla `Esc` e cliques em coordenadas específicas para limpar alertas de "Salvar Senha" ou caches de sessão que poderiam sobrepor os campos do formulário.
* **Manipulação de Dados:** O uso do `pandas` permite que o Python trate o arquivo `.csv` como um DataFrame, facilitando a navegação entre colunas e o tratamento de valores vazios (`NaN`).



---

## 🛠️ Requisitos e Instalação

Para rodar este projeto em sua máquina, instale as dependências necessárias:

```bash
pip install pyautogui pandas openpyxl
```

**Dica de Execução:** Caso o pyautogui não funcione corretamente como mouse se move ou o texto não é escrito no campo, faça logout e, na tela de senha, clique na engrenagem e selecione "Ubuntu on Xorg".
