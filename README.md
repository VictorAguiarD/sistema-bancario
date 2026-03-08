# Projeto ETL e Dashboard Interativo

## 📌 Sobre o Projeto
Este repositório contém um processo de ETL e um **Dashboard Interativo** projetado para visualizar rapidamente dados sobre planos de assinaturas. Nele, extraímos informações de uma base do Excel, processamos via Python, e alimentamos uma interface web moderna utilizando Chart.js, garantindo uma aplicação totalmente client-side pronta para o GitHub Pages.

## 🗂 Estrutura do Repositório
Todos os arquivos essenciais estão na raiz do repositório para facilitar o deploy e a visualização:

- **`index.html`**: A interface principal do Dashboard.
- **`styles.css`**: Design Dark Mode utilizando Glassmorphism.
- **`app.js`**: JavaScript assíncrono que carrega os dados e os renderiza no Chart.js.
- **`dashboard_data.json`**: O arquivo final de dados consumido pelo Dashboard.
- **`etl.py`**: O script Python de extração, transformação e cálculo de métricas utilizado para gerar o arquivo JSON.
- **`baseDio/`**: Pasta contendo os dados brutos em `.xlsx`.

## 🖥️ Como Acessar e Rodar

### 1. Visualizando o Dashboard (Servidor Local)
Para evitar bloqueios de CORS por conta de `file://` ao ler localmente o arquivo JSON, você precisa utilizar um servidor HTTP simples na raiz do projeto:

```bash
python3 -m http.server 8080
```
Acesse em seu navegador `http://localhost:8080` para ver o Painel Interativo funcionando.

### 2. Rodando o Script ETL (Atualização de Dados)
Caso a planilha base seja alterada e você queira gerar um novo `.json` refletindo os dados mais atuais:
```bash
pip install pandas openpyxl
python3 etl.py
```
Isso recalculará receitas, inscrições, planos e criará um novo `dashboard_data.json`.

## 🌐 Deploy no GitHub Pages
Como a aplicação está estruturada de forma simples na raiz, o deploy no GitHub Pages é instantâneo:
1. Vá nas **Settings (Configurações)** do repositório.
2. Navegue até o menu **"Pages"**.
3. Em *Source*, selecione a sua branch principal (ex: `master` ou `main`) e a pasta interna como `/ (root)`.
4. Salve e aguarde alguns minutos para o GitHub publicar a sua aplicação.
