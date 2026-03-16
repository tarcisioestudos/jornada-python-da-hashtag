# 📊 Projeto: Análise de Churn e Mitigação de Risco (Aula 2)

Este projeto tem como objetivo **obter** inteligência de dados a partir de uma base de 50.000 clientes para **definir** estratégias de retenção, simulando ações de negócio que reduzem drasticamente a taxa de cancelamento.

## ​📂 Estrutura de Pastas

```text
aula-02-analise-dados/
├── cancelamentos.csv   # A base de dados com os 50.000 clientes
├── clientes_em_risco.csv   # Saída gerada para ação preventiva
├── inicial.ipynb       # Ambiente de desenvolvimento e testes
├── gabarito.ipynb      # A solução final consolidada
└── README.md           # Documentação técnica
```

## 🛠️ Workflow de Dados

O projeto segue um fluxo de 6 etapas fundamentais para garantir a integridade e a utilidade dos resultados:

1. **Obter Dados**: Carga do arquivo bruto para a memória RAM utilizando a biblioteca Pandas.
2. **Visualizar Ecossistema**: Primeira análise estrutural para identificar o volume de dados e tipos de variáveis.
3. **Definir Integridade (Limpeza)**: Remoção de ruídos (colunas de ID) e tratamento de inconsistências (valores vazios) através do método `dropna()`.
4. **Acionar Diagnóstico**: Execução de análise estatística para quantificar o Churn atual (**56,8%**).
5. **Gerar Insights Visuais**: Uso do Plotly para **gerar** histogramas bivariados, isolando os comportamentos "vilões" (Contratos Mensais, excesso de ligações e atrasos).
6. **Gerar Base de Mitigação**: Exportação de um subconjunto de dados contendo apenas clientes ativos que atingiram a **"Zona de Alerta"**.

## 📉 Conclusões de Negócio (Insights)

A análise identificou que a taxa de cancelamento pode ser reduzida de **56% para aproximadamente 18%** ao aplicar as seguintes políticas de governança e intervenção precoce:

* **Migração de Contrato**: Clientes do tipo "Monthly" possuem taxa de cancelamento de 100%. A estratégia recomendada é incentivar a migração para planos trimestrais ou anuais.
* **Eficiência de Suporte**: O limite crítico de tolerância do cliente é de **2 ligações**. Intervenções do time de Sucesso do Cliente devem ser feitas neste estágio para evitar a ruptura definitiva.
* **Gestão de Inadimplência**: Ações de recuperação financeira devem ser iniciadas com **10 dias de atraso**, aumentando a probabilidade de renegociação antes do cancelamento automático.

## 🚀 Como Executar

1. Certifique-se de que as dependências (`pandas`, `plotly`, `nbformat`) estão instaladas em seu ambiente.
2. Abra o arquivo de notebook no VS Code.
3. **Acionar** o comando "Run All" para garantir que a persistência das variáveis em memória siga a ordem correta das dependências entre as células.
