<div align="center">

# 📋 Painel de Funcionários

**Painel em Streamlit para navegar pelos dados de RH servidos pela API Django de funcionários.**

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

</div>

## 📌 Sobre

Front-end da [backend_employees](https://github.com/Juauvitorsm/backend_employees). Organiza os dados em abas, pagina os resultados direto da API e permite cadastrar registros, com identidade visual própria.

## ✨ Funcionalidades

- **6 abas**: Funcionários, Departamentos, Funcionários dos departamentos, Gerentes, Salários e Cargos
- **Paginação** em cada aba: primeira página, anterior, próxima e salto direto para uma página
- **Cadastro** de novos funcionários e departamentos direto pelo painel
- Tabelas com Pandas e layout com tema customizado

## 🏗️ Como se conecta

```mermaid
flowchart LR
    U[Usuário] --> ST[Streamlit<br/>este repositório]
    ST -->|REST paginado| API[backend_employees<br/>Django REST]
    API --> DB[(PostgreSQL)]
```

## 🚀 Como rodar

```bash
# 1. suba a API em http://127.0.0.1:8000 (backend_employees)
git clone https://github.com/Juauvitorsm/Streamlit_employees.git
cd Streamlit_employees
pip install streamlit pandas requests
streamlit run app.py
```

## 🧰 Stack

Python · Streamlit · Pandas · Requests

---

<div align="center">

Feito por **João Vitor Sousa Martins** · [LinkedIn](https://www.linkedin.com/in/joao-vitor-sousa-martins/) · [GitHub](https://github.com/Juauvitorsm)

</div>
