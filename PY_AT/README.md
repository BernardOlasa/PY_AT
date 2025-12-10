# 🎬 Projeto de Análise de Dados IMDb

## 📝 Sobre o Projeto

Esse projeto tem como finalidade demonstrar os aprendizados obtidos durante o 4º trimestre de 2025 em Python voltado para dados.

O sistema realiza a extração automática (web scraping) de informações do ranking "Top 250" do IMDb, armazena esses dados de forma estruturada em um banco de dados relacional e realiza análises estatísticas, exportando os resultados para diferentes formatos.

## 🚀 Tecnologias Usadas

* **Linguagem:** Python 3.x
* **Banco de Dados:** SQLite
* **Controle de Versão:** Git / GitHub
* **Formatos de Dados:** JSON, CSV

## 📚 Bibliotecas Aprendidas e Utilizadas

Durante o desenvolvimento, foram aplicadas as seguintes bibliotecas listadas no `requirements.txt`:

* **BeautifulSoup4 (`bs4`):** Utilizada para realizar o parsing do HTML e extrair os dados desejados (título, ano, nota) da página do IMDb.
* **Requests:** Responsável por fazer as requisições HTTP para acessar a página web, simulando um navegador através de *headers* personalizados.
* **SQLAlchemy:** Utilizada como ORM (Object-Relational Mapping) para modelar as classes `MovieModel` e `SeriesModel` e gerenciar a interação com o banco de dados SQLite sem necessidade de escrever SQL puro.
* **Pandas:** Utilizada para carregar os dados do banco, realizar manipulação de DataFrames, filtrar filmes com notas altas e gerar tabelas pivô para análise exploratória.
* **OS / JSON:** Bibliotecas padrão do Python usadas para gerenciamento de arquivos, pastas e leitura de configurações externas.

## ⚙️ Metodologias Utilizadas

O projeto foi estruturado seguindo boas práticas de desenvolvimento de software:

* **Programação Orientada a Objetos (POO):** Implementação de herança e polimorfismo através das classes `TV`, `Movie` e `Series`.
* **Web Scraping & ETL:** Criação de um pipeline de *Extract* (raspagem do site), *Transform* (limpeza de dados, como conversão de notas decimais) e *Load* (salvamento no banco).
* **Modularização:** Separação de responsabilidades em arquivos distintos (`scraper.py`, `database.py`, `analysis.py`, `models.py`) para facilitar a manutenção e leitura do código.
* **Defensive Programming:** Uso de blocos `try-except` para tratamento de erros durante a conexão web e manipulação de banco de dados.
* **Configuração Externalizada:** Uso de arquivo `config.json` para evitar *hardcoding* de URLs e parâmetros de requisição.


## 📊 Resultados Esperados

Ao rodar o projeto, serão gerados na pasta `data/`:
* `imdb.db`: Banco de dados SQLite com os filmes e séries.
* `movies.csv` / `series.csv`: Exportação dos dados em planilha.
* `movies.json`: Exportação dos dados em JSON.
* Relatórios no terminal mostrando filmes com nota superior a 9.0 e agrupamento por ano/categoria.

---
*Desenvolvido como parte das atividades acadêmicas de 2025.*
