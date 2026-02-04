## Pipeline de Dados — Eleições Presidenciais (TSE)
Este projeto é um pipeline de dados em Python que coleta, trata e armazena dados públicos de votação das eleições presidenciais brasileiras a partir de 1994, disponibilizados pelo TSE.
O objetivo é praticar conceitos de engenharia de dados: baixar dados brutos, extrair apenas o necessário, transformar esses dados e armazená-los de forma eficiente e reutilizável.

### Como o pipeline funciona
O fluxo do pipeline é simples e bem definido.
#### Extração
- Verifica se o arquivo já existe; caso contrário, faz o download do arquivo ZIP diretamente dos servidores do TSE  
- Extrai apenas o arquivo CSV necessário para o projeto  
#### Transformação
- Lê o CSV bruto e verifica se o ano já foi processado  
- Seleciona apenas as colunas relevantes  
- Ajusta os tipos de dados  
- Aplica agrupamentos e agregações  
- Salva o resultado final em formato **Parquet**  
#### Armazenamento
Os dados tratados ficam armazenados em `data/processed`, que funciona como um **data lake local** para este projeto.

### Algumas decisões técnicas
- O formato Parquet foi escolhido para os arquivos de saída por sua eficiência tanto em velocidade de leitura quanto em uso de disco, além de ser amplamente compatível com ferramentas utilizadas ao longo do ciclo de vida dos dados  
- O pipeline é idempotente, ou seja, não baixa nem reprocessa dados que já foram tratados  
- Os logs são exibidos no terminal e também armazenados em arquivos, separados por execução, facilitando o acompanhamento e o debug  

### Como executar
#### 1. Criar um ambiente virtual (opcional)
```
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```
#### 2. Instalar as dependências necessárias
```
pip install -r requirements.txt
```
#### 3. Rodar o pipeline
```
python pipeline.py
```