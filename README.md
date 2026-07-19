# ⚽ GE Football Scraper

Projeto desenvolvido em Python para buscar informações de futebol utilizando Web Scraping no portal GE.

## 🎯 Objetivo

O objetivo deste projeto é coletar automaticamente informações do portal GE, permitindo consultar notícias, classificação do Brasileirão e próximos jogos de um time.

## 🛠️ Tecnologias utilizadas

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Requests](https://img.shields.io/badge/Requests-2CA5E0?style=for-the-badge)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4B8BBE?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

## ⚙️ Funcionalidades

- Buscar as últimas notícias de um time.
- Consultar a tabela do Campeonato Brasileiro.
- Exibir os próximos jogos.
- Salvar notícias em arquivo `.txt`.
- Salvar a tabela em arquivo `.csv`.
- Interface em menu pelo terminal.

## 📁 Estrutura do projeto

```text
ge-football-scraper/
│
├── assets/
├── main.py
├── README.md
├── requirements.txt
├── noticias.txt
├── tabela_brasileirao.csv
└── .gitignore
```

## 📌 Observação

Este projeto utiliza Web Scraping no portal GE. Como a estrutura do site pode sofrer alterações ao longo do tempo, algumas funcionalidades podem deixar de retornar dados corretamente até que os seletores HTML sejam atualizados.

## 👩‍💻 Desenvolvido por

Camilly Torres