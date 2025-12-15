import sqlite3

#conectando banco de dados
try:
    conexao = sqlite3.connect('cadastro_alunos.db')
    print('Conexão com Banco de Dados realizada com sucesso!')

except sqlite3 as e:
    print(f'Erro ao conectar com o Banco de Dados:{e}')

#criando tabela de cursos
try:
    with conexao:
        cursor = conexao.cursor()
        cursor.execute(''' CREATE TABLE IF NOT EXISTS cursos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                duracao TEXT,
                periodo TEXT       
            )''')

    print('Tabela de Cursos criada com sucesso!')

except sqlite3.Error as e:
    print(f'Erro ao criar tabela de cursos.{e}')

#criando a tabela de turmas
try:
    with conexao:
        cursor = conexao.cursor()
        cursor.execute(''' CREATE TABLE IF NOT EXISTS turmas(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                curso_nome TEXT,
                data_inicio DATE,
                FOREIGN KEY (curso_nome) REFERENCES cursos (nome) ON UPDATE CASCADE ON DELETE CASCADE   
            )''')

    print('Tabela de Turmas criada com sucesso!')

except sqlite3.Error as e:
    print(f'Erro ao criar tabela de turmas.{e}')

# criando tabela de alunos
try:
    with conexao:
        cursor = conexao.cursor()
        cursor.execute(''' CREATE TABLE IF NOT EXISTS alunos(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT,
                email TEXT,
                telefone TEXT,
                cpf TEXT,
                sexo TEXT,
                data_nascimento DATE,
                turma_nome TEXT,
                FOREIGN KEY (turma_nome) REFERENCES turmas (nome) ON DELETE CASCADE   
            )''')

    print('Tabela de Alunos criada com sucesso!')

except sqlite3.Error as e:
    print(f'Erro ao criar tabela de Alunos.{e}')

