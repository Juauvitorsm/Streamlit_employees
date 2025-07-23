import requests
import pandas as pd
import streamlit as st


st.set_page_config(layout="wide")
background_color = "#F0F2F6" 

st.markdown(
     f"""
     <style>
     .stApp {{
         background-color: {background_color};
     }}
     </style>
     """,
     unsafe_allow_html=True)

logo_path = "logo.png"
title_path= "title.png"
col1, col2 = st.columns([1, 3])
with col1:
    st.image(logo_path, width=80)
with col2:
    st.image(title_path, width=450)

st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()



if 'employees_page' not in st.session_state:
    st.session_state.employees_page = 1
if 'departments_page' not in st.session_state:
    st.session_state.departments_page = 1
if 'departments_employees_page' not in st.session_state: 
    st.session_state.departments_employees_page =1
if 'departments_managers_page' not in st.session_state: 
    st.session_state.departments_managers_page =1
if 'salary_page' not in st.session_state: 
    st.session_state.salary_page =1
if 'title_page' not in st.session_state: 
    st.session_state.title_page =1


def first_page(tab_name):
    if tab_name == 'employees':
        st.session_state.employees_page = 1
    elif tab_name == 'departments':
        st.session_state.departments_page = 1
    elif tab_name == 'departments_employees':
        st.session_state.departments_employees_page =1
    elif tab_name == 'departments_managers':
        st.session_state.departments_managers_page =1
    elif tab_name == 'salary':
        st.session_state.salary_page =1
    elif tab_name == 'title':
        st.session_state.title_page =1

def increment_page(tab_name):
    if tab_name == 'employees':
        st.session_state.employees_page += 1
    elif tab_name == 'departments':
        st.session_state.departments_page += 1
    elif tab_name == 'departments_employees':
        st.session_state.departments_employees_page +=1
    elif tab_name == 'departments_managers':
        st.session_state.departments_managers_page +=1
    elif tab_name == 'salary':
        st.session_state.salary_page +=1
    elif tab_name == 'title':
        st.session_state.title_page +=1

def decrement_page(tab_name):
    if tab_name == 'employees' and st.session_state.employees_page > 1:
        st.session_state.employees_page -= 1
    elif tab_name == 'departments' and st.session_state.departments_page > 1:
        st.session_state.departments_page -= 1
    elif tab_name == 'departments_employees'  and st.session_state.departments_employees_page > 1:
        st.session_state.departments_employees_page -=1 
    elif tab_name == 'departments_managers'  and st.session_state.departments_managers_page > 1:
        st.session_state.departments_managers_page -=1
    elif tab_name == 'salary'  and st.session_state.salary > 1:
        st.session_state.salary_page -=1
    elif tab_name == 'title'and st.session_state.salary > 1:
        st.session_state.title_page -=1
def go_page(tab_name,page_number):
    try:
        page_num = int(page_number)
        if page_num >= 1:
            if tab_name == 'employees':
                st.session_state.employees_page = page_num
            elif tab_name == 'departments':
                st.session_state.departments_page = page_num
            elif tab_name == 'departments_employees':
                st.session_state.departments_employees_page= page_num
            elif tab_name == 'departments_managers':
                st.session_state.departments_managers_page= page_num
            elif tab_name == 'salary':
                st.session_state.salary_page = page_num
            elif tab_name == 'title':
                st.session_state.title_page = page_num
        else:
            st.error("Erro")
    except ValueError:
        st.error("Erro")


tab_employees, tab_departments, tab_departaments_employees, tab_departaments_managers, tab_salary, tab_title = st.tabs(["Funcionários","Departamentos","Funcionários dos Departamentos","Gerentes dos departamentos","Salário", "Titulos"])


with tab_employees:
    
    funcionarios_path="Funcionarios.png"
    st.image(funcionarios_path, width=500)
    current_page = st.session_state.employees_page
    e = requests.get(f"http://127.0.0.1:8000/api/employees/?page={st.session_state.employees_page }")
    er = e.json()
    er_total = er.get('count', 0) 
    st.info(f'Página Atual: {st.session_state.employees_page} | Total de páginas: {round(er_total/20)}')
    er = er['results']
    st.dataframe(er)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.button('Primeira página', on_click=lambda: first_page('employees'), key='emp_first_page')
    with col2:
        st.button('Página Anterior', on_click=lambda: decrement_page('employees'), key='emp_prev_page')
    with col3:
        st.button('Próxima Página', on_click=lambda: increment_page('employees'), key='emp_next_page')
    with col4:
        page_input_emp = st.number_input('Ir para a Página:',min_value=1,value=current_page,step=1,key='emp_page_input_field')
    with col5:
        if st.button('Buscar Página', key='emp_go_page_button'):
            go_page('employees', page_input_emp)

    st.write("### Adicione novo funcionário:")
    birth_date = st.date_input("Data de nascimento", key="birth_date_input")
    first_name = st.text_input("Primeiro nome", key="first_name_input")
    last_name = st.text_input("Sobrenome", key="last_name_input")
    gender = st.selectbox("Gênero", ("M", "F"), key="gender_input")
    hire_date = st.date_input("Data de entrada", key="hire_date_input")
    if st.button("Adicionar"):
       if birth_date and first_name and last_name and hire_date:
        employee_data = {
            "birth_date": birth_date.strftime("%Y-%m-%d"),
            "first_name": first_name,
            "last_name": last_name,
            "gender": gender,
            "hire_date": hire_date.strftime("%Y-%m-%d")}
        response = requests.post("http://127.0.0.1:8000/api/employees/", json=employee_data)
        response.raise_for_status()
        st.success("Dados adicionados!")

with tab_departments:
    departamentos_path="departamentos.png"
    st.image(departamentos_path, width=500)
    current_page = st.session_state.departments_page
    d = requests.get(f"http://127.0.0.1:8000/api/departments/?page={st.session_state.departments_page }")
    dre = d.json()
    if 'results' in dre:
        dr = dre['results']
    elif isinstance(dre, list):
        dr = dre
    else:
        dr = [] 

    st.dataframe(dr)

    st.write("### Adicione novo departamento:")
    department_id = st.text_input("ID do Departamento (Ex: 'd001')", key="dept_id_input")
    dept_name = st.text_input("Nome do Departamento", key="dept_name_input")
    if st.button("Adicionar departamento"):
        if department_id and dept_name:
             department_data= {
                "id": department_id,
                "dept_name":dept_name}
        try:
            response = requests.post("http://127.0.0.1:8000/api/departments/", json=department_data)
            response.raise_for_status()
            st.success("Dados adicionados!")
        except requests.exceptions.HTTPError as err:
             st.error(f"Erro ao adicionar departamento: {err}")
 
             st.error(f"Detalhes do erro do servidor: {err.response.text}")
            
        except requests.exceptions.RequestException as err:
             st.error(f"Ocorreu um erro de conexão: {err}")

with tab_departaments_employees:

    funcionarios_dos_departamentos_path="funcionarios_dos_departamentos.png"
    st.image(funcionarios_dos_departamentos_path, width=500)
    current_page = st.session_state.departments_employees_page
    de = requests.get(f"http://127.0.0.1:8000/api/department-employees/?page={st.session_state.departments_employees_page }")
    der = de.json()
    der_total = der.get('count', 0) 
    st.info(f'Página Atual: {st.session_state.departments_employees_page} | Total de páginas: {round(der_total/20)}')
    der = der['results']
    st.dataframe(der)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.button('Primeira página', on_click=lambda: first_page('departments_employees'), key='emp_first_pagede')
    with col2:
        st.button('Página Anterior', on_click=lambda: decrement_page('departments_employees'), key='emp_prev_pagede')
    with col3:
        st.button('Próxima Página', on_click=lambda: increment_page('departments_employees'), key='emp_next_pagede')
    with col4:
        page_input_emp = st.number_input('Ir para a Página:',min_value=1,value=current_page,step=1,key='emp_page_input_fieldde')
    with col5:
        if st.button('Buscar Página', key='emp_go_page_buttonde'):
            go_page('departments_employees', page_input_emp)
    
    st.write("### Adicione novo funcionario por departamento:")
    from_date = st.date_input("Data de inicio", key="from_date_input")
    to_date= st.date_input("Data de termino", key="to_date_input")
    if st.button("Adicionar funcionário por departamento"):
        if from_date and to_date:
             department_employee_data= {
                "from_date": from_date.strftime("%Y-%m-%d"),
                "to_date": to_date.strftime("%Y-%m-%d")}
        try:
            response = requests.post("http://127.0.0.1:8000/api/department-employees/", json=department_employee_data)
            response.raise_for_status()
            st.success("Dados adicionados!")
        except requests.exceptions.HTTPError as err:
             st.error(f"Erro ao adicionar funcionario por departamento: {err}")
 
             st.error(f"Detalhes do erro do servidor: {err.response.text}")
            
        except requests.exceptions.RequestException as err:
             st.error(f"Ocorreu um erro de conexão: {err}")


with tab_departaments_managers:


    gerentes_dos_departamentos_path="gerentes_dos_departamentos.png"
    st.image(gerentes_dos_departamentos_path, width=500)
    current_page = st.session_state.departments_managers_page
    dm = requests.get(f"http://127.0.0.1:8000/api/department-managers/?page={st.session_state.departments_managers_page }")
    dmr = dm.json()
    dm.raise_for_status()
    dmr_total = dmr.get('count', 0)
    st.info(f'Página Atual: {st.session_state.departments_managers_page} | Total de páginas: {round(dmr_total/20+1)}')
    dmr = dmr['results']
    st.dataframe(dmr)
   
    
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.button('Primeira página', on_click=lambda: first_page('departments_managers'), key='emp_first_pagedm')
    with col2:
        st.button('Página Anterior', on_click=lambda: decrement_page('departments_managers'), key='emp_prev_pagedm')
    with col3:
        st.button('Próxima Página', on_click=lambda: increment_page('departments_managers'), key='emp_next_pagedm')
    with col4:
        page_input_emp = st.number_input('Ir para a Página:',min_value=1,value=current_page,step=1,key='emp_page_input_fielddm')
    with col5:
        if st.button('Buscar Página', key='emp_go_page_buttondm'):
            go_page('departments_managers', page_input_emp)


with tab_salary:

    salario_path="salario.png"
    st.image(salario_path, width=500)
    current_page = st.session_state.salary_page
    s = requests.get(f"http://127.0.0.1:8000/api/salaries/?page={st.session_state.salary_page}")
    sr = s.json()
    sr_total = sr.get('count', 0) 
    st.info(f'Página Atual: {st.session_state.salary_page} | Total de páginas: {round(sr_total/20)}')
    sr = sr['results']
    st.dataframe(sr)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.button('Primeira página', on_click=lambda: first_page('salary'), key='emp_first_pages')
    with col2:
        st.button('Página Anterior', on_click=lambda: decrement_page('salary'), key='emp_prev_pages')
    with col3:
        st.button('Próxima Página', on_click=lambda: increment_page('salary'), key='emp_next_pages')
    with col4:
        page_input_emp = st.number_input('Ir para a Página:',min_value=1,value=current_page,step=1,key='emp_page_input_fields')
    with col5:
        if st.button('Buscar Página', key='emp_go_page_buttons'):
            go_page('salary', page_input_emp)



with tab_title:

    titulos_path="titulos.png"
    st.image(titulos_path, width=500)
    current_page = st.session_state.title_page
    t = requests.get(f"http://127.0.0.1:8000/api/titles/?page={st.session_state.title_page}")
    tr = t.json()
    tr_total = tr.get('count', 0) 
    st.info(f'Página Atual: {st.session_state.title_page} | Total de páginas: {round(tr_total/20)}')
    tr = tr['results']
    st.dataframe(tr)
    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.button('Primeira página', on_click=lambda: first_page('title'), key='emp_first_paget')
    with col2:
        st.button('Página Anterior', on_click=lambda: decrement_page('salary'), key='emp_prev_paget')
    with col3:
        st.button('Próxima Página', on_click=lambda: increment_page('salary'), key='emp_next_paget')
    with col4:
        page_input_emp = st.number_input('Ir para a Página:',min_value=1,value=current_page,step=1,key='emp_page_input_fieldt')
    with col5:
        if st.button('Buscar Página', key='emp_go_page_buttont'):
            go_page('title', page_input_emp)
