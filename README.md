# Projeto ETL e Dashboard de Assinaturas (Base Dio)

## 📌 Sobre o Projeto
Este projeto realiza a extração, transformação e carregamento (ETL) de dados a partir da planilha "Base Dio". Os dados brutos sobre assinaturas, planos, faturamento e renovações são processados via Python (`pandas`) e exportados para o formato JSON. Por fim, um dashboard interativo moderno, construído com HTML, CSS (Glassmorphism), JavaScript e Chart.js, consome este JSON para gerar insights visuais.

## 🗂 Estrutura do Repositório

- `baseDio/`: Contém os dados brutos em formato `.xlsx`.
- `dashboard/`: Pasta principal da aplicação web (Dashboard).
  - `index.html`: Estrutura do dashboard.
  - `styles.css`: Estilização (Tema escuro e responsivo).
  - `app.js`: Lógica de requisição do JSON e renderização dos gráficos com Chart.js.
  - `dashboard_data.json`: Arquivo gerado pelo script ETL que alimenta o dashboard visualmente.
- `etl.py`: Script Python responsável pela leitura, limpeza, cálculo de métricas e exportação dos dados.

## 📊 Dados Utilizados
Os dados têm origem na planilha **Base Dio** (`805d54f9-6d53-4246-bed7-4aa2da615923.xlsx`), aba `B̳ases`. Ela possui 295 registros com informações detalhadas de clientes sobre:
- Perfil: ID do Assinante, Nome
- Planos e Pagamento: Tipo de Plano (Ultimate, Core, Standard), Valor Total, Tipo de Assinatura
- Atividade: Data de Início, Status de Renovação Automática
- Complementos: EA Play Season Pass, Minecraft Season Pass

## 🛠️ Instruções para Reprodução e Execução

### 1. Pré-Requisitos
É necessário possuir o **Python 3** instalado em sua máquina com a biblioteca Pandas.
```bash
pip install pandas openpyxl
```

### 2. Rodando o Script de ETL
Caso a planilha base seja atualizada e você precise atualizar os gráficos, você precisa rodar o script novamente:
Na raiz do projeto (onde está o script `etl.py`), execute:
```bash
python3 etl.py
```
Esse comando lerá a planilha mais recente e sobrescreverá o arquivo `dashboard_data.json` com os novos valores.

### 3. Visualizando o Dashboard Localmente
Você precisa abrir o dashboard localmente simulando um servidor real (como navegadores modernas bloqueiam conexões a arquivos locais `file://`):
```bash
python3 -m http.server 8080 --directory dashboard
```
Após isso, é só acessar o navegador em: [http://localhost:8080/](http://localhost:8080/)

## 🌐 Hospedagem (GitHub Pages)
Este dashboard é totalmente assíncrono e estático (HTML/CSS/JS) consumindo um JSON, de modo que pode ser facilmente hospedado no **GitHub Pages**.
Basta ativar o GitHub Pages nas configurações deste repositório no GitHub para servir os arquivos estáticos! Logo em seguida, o link estará disponível para uso público.
