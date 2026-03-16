import random
import os

# Fixar as matérias-primas (Atribuição direta de valores persistentes)
marcas = ['TechNova', 'BitNexus', 'VoltEdge', 'CyberStream', 'IonLink']
tipos = ['Mouse', 'Teclado', 'Monitor', 'Headset', 'Console', 'Webcam', 'SSD']

def criar_dados():
    # Criar a estrutura física e o cabeçalho do arquivo de registro
    # O modo 'w' garante que estamos construindo sem forma prévia
    with open('produtos.csv', 'w') as f:
        # Definir as diretrizes globais (Cabeçalho/Protocolo)
        f.write('codigo,marca,tipo,categoria,preco_unitario,custo,obs\n')
        
        for i in range(1, 294):
            cod = f'ELEC{i:04d}'
            marca = random.choice(marcas)
            tipo = random.choice(tipos)
            
            # Fixar o estado da categoria baseado no tipo
            cat = 4 if tipo == 'Console' else random.randint(1, 3)
            
            preco = round(random.uniform(80.0, 2500.0), 2)
            custo = round(preco * random.uniform(0.4, 0.7), 2)

            obs = ""
            if preco > 2000:
                obs = "Produto Premium"
            elif marca == "TechNova":
                obs = "Garantia Estendida"
            elif random.random() < 0.1: # 10% de chance de gerar uma obs aleatória
                obs = "Promocao de Verao"

            # Acionar a gravação da linha processada (Efeito colateral no disco)
            f.write(f'{cod},{marca},{tipo},{cat},{preco},{custo},{obs}\n')

if __name__ == "__main__":
    # Acionar o gatilho de execução
    criar_dados()
    
    # Obter o status do arquivo no sistema para confirmar a criação
    if os.path.exists('produtos.csv'):
        print("Sucesso: A estrutura 'produtos.csv' foi criada e está pronta para uso.")
    else:
        print("Falha: Não foi possível obter a confirmação de criação do arquivo.")
