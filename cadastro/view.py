import sqlite3 as lite

#conectando banco de dados
try:
    conexao = lite.connect('cadastro_alunos.db')
    print('Conexão com Banco de Dados realizada com sucesso!')

except lite as e:
    print(f'Erro ao conectar com o Banco de Dados:{e}')

#tabela de cursos 
#criar cursos (inserir C)
def criar_curso(i):
    with conexao:
        cur = conexao.cursor()
        query = 'INSERT INTO Cursos (nome, duracao, periodo) VALUES (?,?,?)'
        cur.execute(query,i)


#ver o curso (selecionar R) 
def ver_curso():
    lista = []
    with conexao:
        cur = conexao.cursor()
        cur.execute('SELECT * FROM Cursos')
        linha = cur.fetchall()

        for i in linha:
            lista.append(i)
    return lista

#atualizar dados (Update U)
def atualizar_curso(i):
    with conexao:
        cur = conexao.cursor()
        query = 'UPDATE Cursos SET nome=?, duracao=?,periodo=? WHERE id=?'
        cur.execute(query,i)


#deletar cursos (Delete D)
def deletar_curso(i):
    with conexao:
        cur = conexao.cursor()
        query = 'DELETE FROM Cursos WHERE id=?'
        cur.execute(query,i)


#tabela de turmas

#criando turmas (inserir C)
def criar_turma(i):
    with conexao:
        cur = conexao.cursor()
        query = 'INSERT INTO Turmas (nome, curso_nome, data_inicio) VALUES (?,?,?)'
        cur.execute(query,i)

#ver todas as turmas (R)
def ver_turma():
    lista = []
    with conexao:
        cur = conexao.cursor()
        cur.execute('SELECT * FROM turmas')
        linha = cur.fetchall()

        for i in linha:
            lista.append(i)
    return lista

#atualizar turmas (U)
def atualizar_turma(i):
    with conexao:
        cur = conexao.cursor()
        query = 'UPDATE turmas SET nome=?, curso_nome=?,data_inicio=? WHERE id=?'
        cur.execute(query,i)

#deletar turma (Delete D)
def deletar_turma(i):
    with conexao:
        cur = conexao.cursor()
        query = 'DELETE FROM Turmas WHERE id=?'
        cur.execute(query,i)

#tabela de alunos 
#criando alunos (inserir C)
def criar_aluno(i):
    with conexao:
        cur = conexao.cursor()
        query = 'INSERT INTO Alunos (nome, email, telefone, cpf, sexo, data_nascimento, turma_nome) VALUES (?,?,?,?,?,?,?)'
        cur.execute(query,i)

#ver todos os alunos (R)
def ver_aluno():
    lista = []
    with conexao:
        cur = conexao.cursor()
        cur.execute('SELECT * FROM Alunos')
        linha = cur.fetchall()

        for i in linha:
            lista.append(i)
    return lista

#atualizar alunos (U)
def atualizar_aluno(i):
    with conexao:
        cur = conexao.cursor()
        query = 'UPDATE Alunos SET nome=?, email=?, telefone=?, cpf=?, sexo=?, data_nascimento=?, turma_nome=? WHERE id=?'
        cur.execute(query,i)

#deletar aluno (Delete D)
def deletar_aluno(i):
    with conexao:
        cur = conexao.cursor()
        query = 'DELETE FROM Alunos WHERE id=?'
        cur.execute(query,i)


# Procurar aluno
def pesquisar_aluno(nome):
    lista_alunos = []
    with conexao:
        cur = conexao.cursor()
        query = "SELECT * FROM Alunos WHERE nome LIKE ?"
        cur.execute(query, ('%' + nome + '%',))
        rows = cur.fetchall()
        for row in rows:
            lista_alunos.append(row)
    return lista_alunos
