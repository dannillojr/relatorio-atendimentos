# 📊 Relatório de Atendimentos

Dashboard interativo para análise de atendimentos a partir de arquivos Excel.

## 🚀 Funcionalidades

- Upload de arquivo Excel diretamente na interface
- Métricas gerais: total, com OS e sem OS
- Gráficos interativos por operador, por dia e distribuição de OS
- Tabela cruzada operador x dia com filtro de período
- Tema escuro moderno

## 🛠️ Tecnologias

- Python 3.12
- Streamlit
- Pandas
- Plotly

## ▶️ Como rodar localmente

# Clone o repositório
git clone https://github.com/seu-usuario/relatorio-atendimentos.git
cd relatorio-atendimentos

# Crie o ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows

# Instale as dependências
pip install -r requirements.txt

# Rode o projeto
streamlit run app/app.py
