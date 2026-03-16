# Passo a passo do projeto
# Passo 1: Entrar no sistema da empresa 
    # https://dlp.hashtagtreinamentos.com/python/intensivao/login

import pyautogui # Só funciona bem no Linux fazendo login com Xorg/X11
import time

# pyautogui.write -> escrever um texto
# pyautogui.press -> apertar 1 tecla
# pyautogui.click -> clicar em algum lugar da tela
# pyautogui.hotkey -> combinação de teclas
pyautogui.PAUSE = 0.5 # Pausa entre cada comando do pyautogui

'''
# Passo 1 no Windows
# * abrir o navegador (chrome)
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
# * entrar no link 
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)
'''

# Passo 1 no Linux
# Obs: o navegador precisa estar fechado, se estiver aberto e minimizado ele não dará foco no navegador.
# Para usar com navegador aberto é necessário instalar a ferramenta wmctrl: sudo apt-get install wmctrl.
# E no código logo após abrir o link usar: os.system('wmctrl -a "Google Chrome"'), isso não será usado.
# Quatro métodos para fazer isso no Linux:
'''# 1. Método via webbrowser (O mais estável e limpo)
import webbrowser

url = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Tenta abrir especificamente o Chrome. 
# Se falhar, o 'except' aciona o navegador padrão do Linux.
try:
    webbrowser.get('google-chrome').open(url)
except:
    webbrowser.open(url)

time.sleep(5)


# 2. Método via Terminal (os.system)
import os

url = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

# Verifica se o executável do chrome existe no sistema (sem abrir o programa)
# 'which' retorna 0 se encontrar o caminho do programa
chrome_instalado = os.system('which google-chrome > /dev/null 2>&1')

if chrome_instalado == 0:
    # Se existe, acionamos apenas o Chrome
    os.system(f'google-chrome "{url}"')
else:
    # Se não existe, usamos o plano B infalível
    print("Chrome não encontrado. Usando o navegador padrão do sistema...")
    os.system(f'xdg-open "{url}"')'''



# 3. Abertura via Terminal do Sistema com pyautogui
import os

pyautogui.hotkey('ctrl', 'alt', 't')
time.sleep(2) # Tempo para o terminal carregar e ganhar o foco
pyautogui.press('enter') # acorda o shell para digitar o comando
pyautogui.write('setsid google-chrome \"https://dlp.hashtagtreinamentos.com/python/intensivao/login\" & sleep 1')
pyautogui.press('enter')
time.sleep(5)



'''# 4. Método mais seguro, abre o terminal já executando o comando de abertura do navegador
import subprocess

# Acionar o terminal já com o comando do Chrome embutido que:
# * Cria uma nova sessão (setsid) para o Chrome
# * Desvincula o navegador do terminal (&), jogando o navegador para o segundo plano
# * Para que o terminal possa executar o comando sleep e esperar o setsid criar uma sessão para o navegador
comando = 'gnome-terminal -- bash -c "setsid google-chrome \'https://dlp.hashtagtreinamentos.com/python/intensivao/login\' & sleep 1"'
subprocess.Popen(comando, shell=True)

# Tempo para o Chrome carregar na tela
time.sleep(5)'''



# Passo 2: Fazer login
# selecionar o campo de email
pyautogui.click(x=743, y=441)
# escrever o seu email
pyautogui.write("pythonimpressionador@gmail.com")
pyautogui.press("tab") # passando pro próximo campo
pyautogui.write("sua senha")
pyautogui.click(x=972, y=606) # clique no botao de login
time.sleep(5)
pyautogui.click(x=1166, y=395) # clique para fechar o pop-pup de Mude sua senha


# Passo 3: Importar a base de produtos pra cadastrar
import pandas as pd

tabela = pd.read_csv("produtos.csv")

print(tabela)

# Passo 4: Cadastrar um produto
for linha in tabela.index:
    # clicar no campo de código
    pyautogui.click(x=721, y=319)
    # pegar da tabela o valor do campo que a gente quer preencher
    codigo = str(tabela.loc[linha, "codigo"])
    # preencher o campo
    pyautogui.write(codigo)
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)
    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)
    # Passo 5: Repetir o processo de cadastro até o fim
