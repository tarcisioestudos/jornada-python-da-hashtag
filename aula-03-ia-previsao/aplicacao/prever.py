import joblib
import pandas as pd
import logging
import os

# 0. CAMINHO DO ARQUIVO
BASE_DIR = os.path.dirname(__file__)

# 1. GOVERNANÇA DE LOGS
logging.basicConfig(
    filename=os.path.join(BASE_DIR, 'execucao_ia.log'),
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# 2. ESTRUTURA MESTRE (Ordem idêntica ao Treino)
COLUNAS_ESPERADAS = [
    'mes', 'idade', 'profissao', 'salario_anual', 'num_contas',
    'num_cartoes', 'juros_emprestimo', 'num_emprestimos',
    'dias_atraso', 'num_pagamentos_atrasados', 'num_verificacoes_credito',
    'mix_credito', 'divida_total', 'taxa_uso_credito',
    'idade_historico_credito', 'investimento_mensal', 'comportamento_pagamento',
    'saldo_final_mes', 'emprestimo_carro', 'emprestimo_casa',
    'emprestimo_pessoal', 'emprestimo_credito', 'emprestimo_estudantil'
]
COLUNAS_CATEGORICAS = ['profissao', 'mix_credito', 'comportamento_pagamento']
COLUNAS_NUMERICAS = [c for c in COLUNAS_ESPERADAS if c not in COLUNAS_CATEGORICAS]

def carregar_recursos():
    try:
        # Busca os arquivos na mesma pasta do script
        modelo = joblib.load(os.path.join(BASE_DIR, "modelo_ia_credito.joblib"))
        cod_prof = joblib.load(os.path.join(BASE_DIR, "codificador_profissao.joblib"))
        cod_cred = joblib.load(os.path.join(BASE_DIR, "codificador_credito.joblib"))
        cod_pag = joblib.load(os.path.join(BASE_DIR, "codificador_pagamento.joblib"))
        return modelo, cod_prof, cod_cred, cod_pag
    except Exception as e:
        logging.error(f"Falha ao carregar recursos binários: {e}")
        return None

def validar_integridade(tabela):
    # Verificar colunas ausentes
    faltantes = set(COLUNAS_ESPERADAS) - set(tabela.columns)
    if faltantes:
        msg = f"Colunas ausentes: {faltantes}"
        logging.error(msg)
        return False, msg

    # Verificar NaNs
    if tabela[COLUNAS_ESPERADAS].isnull().values.any():
        msg = "Dados incompletos (NaN detectado)."
        logging.error(msg)
        return False, msg

    # Verificar tipos numéricos
    for col in COLUNAS_NUMERICAS:
        if not pd.api.types.is_numeric_dtype(tabela[col]):
            msg = f"Coluna '{col}' deveria ser numérica."
            logging.error(msg)
            return False, msg

    return True, None

def prever(dados_brutos):
    # Valida a entrada
    tipos_aceitos = (dict, list, pd.DataFrame)
    if not isinstance(dados_brutos, tipos_aceitos):
        msg = f"ERRO CRÍTICO: Tipo de entrada '{type(dados_brutos).__name__}' não é suportado."
        logging.error(msg)
        print(msg)
        return None

    tabela = pd.DataFrame([dados_brutos]) if isinstance(dados_brutos, dict) else dados_brutos.copy()
    
    sucesso, erro = validar_integridade(tabela)
    if not sucesso:
        print(f"Abortado: {erro}")
        return None

    recursos = carregar_recursos()
    if not recursos: return None
    modelo, cod_prof, cod_cred, cod_pag = recursos

    # Garantir ordem mestre
    tabela = tabela[COLUNAS_ESPERADAS]

    try:
        # Tradução
        tabela["profissao"] = cod_prof.transform(tabela["profissao"])
        tabela["mix_credito"] = cod_cred.transform(tabela["mix_credito"])
        tabela["comportamento_pagamento"] = cod_pag.transform(tabela["comportamento_pagamento"])

        # Previsão
        resultado = modelo.predict(tabela)
        logging.info(f"Previsão realizada com sucesso. Resultado: {resultado}")

        # Resultado em tabela (Criando a coluna de resposta)
        # Usamos o dados_brutos original para manter os nomes em texto e colunas extras
        tabela_final = pd.DataFrame([dados_brutos]) if isinstance(dados_brutos, dict) else dados_brutos.copy()
        tabela_final["previsao_score"] = resultado
        return tabela_final
    except Exception as e:
        logging.error(f"Erro durante o processamento: {e}")
        return None

if __name__ == "__main__":
    # Teste rápido
    print("Iniciando Motor de Previsão...")

    # Exemplo que daria certo
    novo_cliente = {
        'mes': 5, 'idade': 25, 'profissao': 'cientista', 'salario_anual': 50000.0, 'num_contas': 1.0,
    'num_cartoes': 3.0, 'juros_emprestimo': 1.0, 'num_emprestimos': 2.0,
    'dias_atraso': 5.0, 'num_pagamentos_atrasados': 2.0, 'num_verificacoes_credito': 5.0,
    'mix_credito': 'Bom', 'divida_total': 300.0, 'taxa_uso_credito': 10.80375926489276,
    'idade_historico_credito': 150.0, 'investimento_mensal': 12.32804662894182, 'comportamento_pagamento': 'baixo_gasto_pagamento_alto',
    'saldo_final_mes': 260.2847592749592, 'emprestimo_carro': 1, 'emprestimo_casa': 1,
    'emprestimo_pessoal': 1, 'emprestimo_credito': 1, 'emprestimo_estudantil': 0
    }

    '''
    # Exemplo que causaria erro por NaN (mes: None)
    cliente_invalido = {
        'mes': None, 'idade': 25, 'profissao': 'cientista', 'salario_anual': 50000.0, 'num_contas': 1.0,
    'num_cartoes': 3.0, 'juros_emprestimo': 1.0, 'num_emprestimos': 2.0,
    'dias_atraso': 5.0, 'num_pagamentos_atrasados': 2.0, 'num_verificacoes_credito': 5.0,
    'mix_credito': 'Bom', 'divida_total': 300.0, 'taxa_uso_credito': 10.80375926489276,
    'idade_historico_credito': 150.0, 'investimento_mensal': 12.32804662894182, 'comportamento_pagamento': 'baixo_gasto_pagamento_alto',
    'saldo_final_mes': 260.2847592749592, 'emprestimo_carro': 1, 'emprestimo_casa': 1,
    'emprestimo_pessoal': 1, 'emprestimo_credito': 1, 'emprestimo_estudantil': 0
    }
    '''

    resultado = prever(novo_cliente)
    if resultado is not None:
        # Definir o que é relevante para o resumo
        colunas_resumo = ['mes', 'idade', 'profissao', 'previsao_score']
        
        print("\n" + "="*60)
        print("🔍 RELATÓRIO DE PREVISÃO")
        print("="*60)
        
        # Exibir apenas o recorte necessário
        print(resultado[colunas_resumo].to_string(index=False))
        
        print("="*50)
    
    '''
    # Exemplo com um DataFrame de um arquivo externo
    # Define o caminho do arquivo
    caminho_csv = os.path.join(BASE_DIR, "..", "novos_clientes.csv")

    try:
        # Obter os dados
        if os.path.exists(caminho_csv):
            print(f"Lendo arquivo: {caminho_csv}")
            tabela_novos_clientes = pd.read_csv(caminho_csv)

            # Acionar a previsão
            resultado_final = prever(tabela_novos_clientes)

            if resultado_final is not None:
                # Exibir relatório resumido
                colunas_resumo = ['mes', 'idade', 'profissao', 'previsao_score']
                
                print("\n" + "="*60)
                print("🔍 RELATÓRIO DE PREVISÃO")
                print("="*60)
                # Head(10) para não lotar o terminal se o CSV for grande
                print(resultado_final[colunas_resumo].head(10).to_string(index=False))
                print("="*60)
                print(f"Sucesso: {len(resultado_final)} registros processados.")
                
                # Salvar o resultado em um novo arquivo
                nome_arquivo = "resultados_score.csv"
                caminho_arquivo = os.path.join(BASE_DIR, nome_arquivo)
                resultado_final.to_csv(caminho_arquivo, index=False)
                print(f"✅ Arquivo gerado com sucesso em: {caminho_arquivo}")
        else:
            print(f"ERRO: Arquivo '{caminho_csv}' não encontrado.")
    except Exception as e:
        print(f"ERRO AO PROCESSAR: {e}")
    '''

