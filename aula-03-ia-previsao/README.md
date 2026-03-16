# 🤖 Projeto: Previsão de Score de Crédito com Machine Learning (Aula 3)

Este projeto tem como objetivo obter dados históricos de 100.000 clientes bancários e gerar um modelo de Inteligência Artificial capaz de classificar automaticamente o risco de crédito. O sistema visa definir o perfil financeiro de novos clientes (Poor, Standard, Good) para auxiliar instituições financeiras na tomada de decisão sobre limites de crédito e taxas de juros.

---

## 📂 Estrutura de Pastas

```text
aula-03-ia-previsao/
├── aplicacao/                   # Aplicação final (motor de execução)
│   ├── prever.py                # Script principal de predição
│   ├── execucao_ia.log          # Registro de auditoria (gerado no primeiro uso)
│   ├── resultados_score.csv     # Resultado final (gerado após o processamento)
│   ├── modelo_ia_credito.joblib # Inteligência fixada
│   ├── codificador_profissao.joblib
│   ├── codificador_credito.joblib
│   └── codificador_pagamento.joblib
│
├── clientes.csv                 # Base histórica (Treino)
├── novos_clientes.csv           # Base de entrada (Teste)
├── inicial.ipynb                # Documentação do problema e exploração
├── gabarito.ipynb               # Desenvolvimento, limpeza e exportação dos binários
└── README.md                    # Documentação técnica
```

---

## 🛠️ Workflow de Engenharia e Treinamento

O projeto segue um fluxo rigoroso de ciência de dados em 7 etapas fundamentais:

1. **Obter Dados**: Carga do arquivo bruto (`clientes.csv`) para a memória RAM utilizando a biblioteca Pandas.
2. **Definir Integridade (Limpeza)**: Remoção de colunas com ruído (como IDs) e tratamento de inconsistências para evitar vieses no aprendizado.
3. **Gerar Codificação Numérica**: Uso do `LabelEncoder` para transformar variáveis categóricas (texto) em formatos numéricos processáveis.
4. **Definir Cenários de Treino/Teste**: Divisão estratégica da base (70/30) para garantir uma validação cega e justa através do `train_test_split`.
5. **Acionar Modelos de IA**: Treinamento concorrente dos algoritmos **Random Forest** (Árvore de Decisão) e **K-Nearest Neighbors** (K-Vizinhos Mais Próximos).
6. **Pegar Métricas de Desempenho**: Extração da acurácia para identificar o modelo com melhor capacidade de generalização e menor erro.
7. **Gerar Previsões**: Aplicação do modelo vencedor sobre a base de `novos_clientes.csv` para atribuição automática de score.

---

## 📉 Conclusões e Insights de Negócio

A implementação desta arquitetura preditiva traz vantagens estratégicas:

* **Superioridade de Algoritmo**: O modelo de **Árvore de Decisão** demonstrou maior consistência ao lidar com variáveis heterogêneas (renda, profissão e comportamento), tornando-se o motor oficial de previsão.
* **Mitigação de Viés**: A padronização da análise elimina a subjetividade humana, garantindo limites atribuídos com base em dados históricos reais.
* **Escalabilidade**: A capacidade de processar milhares de registros em milissegundos permite a oferta de crédito instantânea em plataformas digitais.

---

## 🚀 Como Executar

**Passo 1: Preparar**
Instale as dependências: `pip install pandas scikit-learn joblib`

**Passo 2: Obter**
Certifique-se de que os arquivos `.csv` estão na raiz do projeto.

**Passo 3: Acionar**
Execute o arquivo `gabarito.ipynb` no VS Code ou Jupyter.

**Passo 4: Gerar**
O script criará os arquivos `.joblib` na pasta `/aplicacao` e o resultado final em CSV.
