from tkinter.ttk import *
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkinter import filedialog as fd
from PIL import ImageTk, Image
from tkcalendar import Calendar, DateEntry
from datetime import date
from view import *
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

#tabela de cores
co0 = "#2e2d2b"
co1 = "#feffff"
co2 = "#808080"
co3 = "#00a095"
co4 = "#403d3d"
co5 = "#1D89C8"
co6 = "#ef5350"
co7 = "#064A06"
co8 = "#263238"
co9 = "#e9edf5"

#criando janela
janela = Tk()
janela.title('')
janela.geometry('850x620')
janela.configure(background=co1)
janela.resizable(width=FALSE, height=FALSE)

estilo = Style(janela)
estilo.theme_use('clam')

#criando frame
frame_logo = Frame(janela, width=850, height=52, bg=co7)
frame_logo.grid(row=0, column=0, pady=0, padx=0, sticky=NSEW)

ttk.Separator(janela, orient=HORIZONTAL).grid(row=1, columnspan=1, ipadx=680)

frame_dados = Frame(janela, width=850, height=65, bg=co1)
frame_dados.grid(row=2, column=0, pady=0, padx=0, sticky=NSEW)

ttk.Separator(janela, orient=HORIZONTAL).grid(row=3, columnspan=1, ipadx=680)

frame_detalhes = Frame(janela, width=850, height=200, bg=co1)
frame_detalhes.grid(row=4, column=0, pady=0, padx=10, sticky=NSEW)

frame_tabela = Frame(janela, width=850, height=200, bg=co1)
frame_tabela.grid(row=5, column=0, pady=0, padx=10, sticky=NSEW)

logo = Image.open('icones/if.png')
logo = logo.resize((50,50))
logo = ImageTk.PhotoImage(logo)
label_logo = Label(frame_logo, image=logo, text='Cadastro de Alunos', width=850, compound=LEFT, relief=RAISED,anchor=NW, font=('Ivy 15 bold'), bg=co7, fg=co1)
label_logo.place(x=0, y=0)

#função para cadastrar alunos
def aluno():

    #adicionar alunos
    def novo_aluno():
        nome = e_nome.get()
        email = e_email.get()
        telefone = e_telefone.get()
        sexo = c_sexo.get()
        data = data_nascimento.get()
        cpf = e_cpf.get()
        turma = c_turma.get()

        lista = [nome, email, telefone, data, cpf, sexo, turma]

        #verificando preencimento de dados
        for i in lista:
            if i == '':
                messagebox.showerror('Erro','Preencha todos os campos')

        #inserindo os dados
        criar_aluno(lista)

        messagebox.showinfo('Sucesso','Tudo correto!')

        e_nome.delete(0,END)
        e_email.delete(0,END)
        e_telefone.delete(0,END)
        c_sexo.delete(0,END)
        data_nascimento.delete(0,END)
        e_cpf.delete(0,END)
        c_turma.delete(0,END)

        mostrar_alunos()

    #procurar
    def procurar():
        nome = e_nome_procurar.get()
        dados = pesquisar_aluno(nome)
        tree_aluno.delete(*tree_aluno.get_children())

        for i in dados:
            tree_aluno.insert('', 'end', values=i)

    #atualizar alunos
    def editar_aluno():
        try:
            tree_itens = tree_aluno.focus()
            tree_dicionario = tree_aluno.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            e_nome.delete(0,END)
            e_email.delete(0,END)
            e_telefone.delete(0,END)
            c_sexo.delete(0,END)
            data_nascimento.delete(0,END)
            e_cpf.delete(0,END)
            c_turma.delete(0,END)

            #inserindo os valores
            e_nome.insert(0,tree_lista[1])
            e_email.insert(0,tree_lista[2])
            e_telefone.insert(0,tree_lista[3])
            e_cpf.insert(0,tree_lista[5])
            c_sexo.insert(0,tree_lista[6])
            data_nascimento.insert(0,tree_lista[4])
            c_turma.insert(0,tree_lista[7])


            def update():
                nome = e_nome.get()
                email = e_email.get()
                telefone = e_telefone.get()
                sexo = c_sexo.get()
                data = data_nascimento.get()
                cpf = e_cpf.get()
                turma = c_turma.get()

                lista = [nome, email, telefone, data, cpf, sexo, turma, valor_id]

                #verificando preencimento de dados
                for i in lista:
                    if i == '':
                        messagebox.showerror('Erro','Preencha todos os campos')

                #atualizando os dados
                atualizar_aluno(lista)

                messagebox.showinfo('Sucesso','Tudo correto!')

                e_nome.delete(0,END)
                e_email.delete(0,END)
                e_telefone.delete(0,END)
                c_sexo.delete(0,END)
                data_nascimento.delete(0,END)
                e_cpf.delete(0,END)
                c_turma.delete(0,END)

                mostrar_alunos()

                #destruindo botão
                botao_update.destroy()

            botao_update = Button(frame_detalhes, command=update, anchor=CENTER, text='Atualização'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co3, fg=co1)
            botao_update.place(x=727,y=130)

        except IndexError:
            messagebox.showerror('Erro','Selecione um dos Alunos')

    #deletar aluno
    def delete_aluno():
        try:
            tree_itens = tree_aluno.focus()
            tree_dicionario = tree_aluno.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            #deletar dados
            deletar_aluno([valor_id])

            #deletado com sucesso
            messagebox.showinfo('Sucesso','Aluno deletado com sucesso')

            #atualizando após deleltar
            mostrar_alunos()

        except:
            messagebox.showerror('Erro','Selecione um aluno na tabela')

    #criando campos de entrada
    #nome
    l_nome = Label(frame_detalhes, text='Nome', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_nome.place(x=4,y=10)
    e_nome = Entry(frame_detalhes, width=45, justify='left', relief='solid')
    e_nome.place(x=7,y=40)

    #email
    l_email = Label(frame_detalhes, text='Email', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_email.place(x=4,y=70)
    e_email = Entry(frame_detalhes, width=45, justify='left', relief='solid')
    e_email.place(x=7,y=100)

    #telefone
    l_telefone = Label(frame_detalhes, text='Telefone', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_telefone.place(x=4,y=130)
    e_telefone = Entry(frame_detalhes, width=20, justify='left', relief='solid')
    e_telefone.place(x=7,y=160)

    #sexo
    l_sexo = Label(frame_detalhes, text='Sexo', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_sexo.place(x=190,y=130)
    c_sexo = ttk.Combobox(frame_detalhes, width=12, font=('Ivy 8 bold'))
    c_sexo ['values'] = ('Masculino','Feminino')
    c_sexo.place(x=190, y=160)

    #data nascimento
    l_data_nascimento = Label(frame_detalhes, text='Data de Nascimento', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_data_nascimento.place(x=446, y=10)
    data_nascimento = DateEntry(frame_detalhes, width = 18, background = 'darkgreen', foreground = 'white', borderwidth = 2, year = 2025)
    data_nascimento.place(x=450, y=40)

    #cpf
    l_cpf = Label(frame_detalhes, text='CPF', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_cpf.place(x=446,y=70)
    e_cpf = Entry(frame_detalhes, width=18, justify='left', relief='solid')
    e_cpf.place(x=450,y=100)

    #turmas
    turmas = ver_turma()
    turma = []

    for i in turmas:
        turma.append(i[1]) 

    l_turma = Label(frame_detalhes, text='Turma', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_turma.place(x=446,y=130)
    c_turma = ttk.Combobox(frame_detalhes, width=20, font=('Ivy 8 bold'))
    c_turma ['values'] = (turma)
    c_turma.place(x=450, y=160)

    #linha para separar
    l_linha = Label(frame_detalhes, relief=GROOVE, text='h', width=1, height=100, anchor=NW, font=('Ivy 1'), bg=co0, fg=co0)
    l_linha.place(x=610,y=10)
    l_linha = Label(frame_detalhes, relief=GROOVE, text='h', width=1, height=100, anchor=NW, font=('Ivy 1'), bg=co1, fg=co0)
    l_linha.place(x=608,y=10)

    #procurar
    l_nome = Label(frame_detalhes, text='Procurar Aluno', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_nome.place(x=627,y=10)
    e_nome_procurar = Entry(frame_detalhes, width=17, justify='left', relief='solid')
    e_nome_procurar.place(x=630,y=35)

    botao_procurar = Button(frame_detalhes,command=procurar, anchor=CENTER, text='Procurar'.upper(),width=9, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co7, fg=co1)
    botao_procurar.place(x=757,y=35)

    #salvar
    botao_salvar = Button(frame_detalhes, command=novo_aluno, anchor=CENTER, text='Salvar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co3, fg=co1)
    botao_salvar.place(x=627,y=110)

    #atualizar
    botao_atualizar = Button(frame_detalhes, command=editar_aluno, anchor=CENTER, text='Atualizar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co5, fg=co1)
    botao_atualizar.place(x=627,y=135)

    #deletar
    botao_deletar = Button(frame_detalhes, command=delete_aluno, anchor=CENTER, text='Deletar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co6, fg=co1)
    botao_deletar.place(x=627,y=160)


    #tabela geral
    def mostrar_alunos():
        app_nome = Label(frame_tabela, text="Tabela de Alunos", height=1,pady=0, padx=0, relief="flat", anchor=NW, font=('Ivy 10 bold'), bg=co1, fg=co0)
        app_nome.grid(row=0, column=0, padx=0, pady=10, sticky=NSEW)

        #creating a treeview with dual scrollbars
        list_header = ['ID','Nome','Email','Telefone', 'CPF','Sexo','Data Nascimento','Turma']

        df_list = ver_aluno()

        global tree_aluno

        tree_aluno = ttk.Treeview(frame_tabela, selectmode="extended",columns=list_header, show="headings")
        #scroll vertical
        vsb = ttk.Scrollbar(frame_tabela, orient="vertical", command=tree_aluno.yview)
        #scroll horizontal
        hsb = ttk.Scrollbar(frame_tabela, orient="horizontal", command=tree_aluno.xview)

        tree_aluno.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree_aluno.grid(column=0, row=1, sticky='nsew')
        vsb.grid(column=1, row=1, sticky='ns')
        hsb.grid(column=0, row=2, sticky='ew')
        frame_tabela.grid_rowconfigure(0, weight=12)

        hd=["nw","nw","nw","center","center","center","center","center","center"]
        h=[30,150,150,80,90,70,120,90]
        n=0

        for col in list_header:
            tree_aluno.heading(col, text=col.title(), anchor=NW)
            #ajusta a coluna
            tree_aluno.column(col, width=h[n],anchor=hd[n])

            n+=1

        for item in df_list:
            tree_aluno.insert('', 'end', values=(item[0], item[1], item[2], item[3], item[5], item[6], item[4], item[7]))

    mostrar_alunos()


#função para adicionar curso e turmas
def adicionar():
    frame_tabela_curso = Frame(frame_tabela, width=300, height=200, bg=co2)
    frame_tabela_curso.grid(row=0,column=0, pady=0, padx=10, sticky=NSEW)

    frame_divisao = Frame(frame_tabela, width=30, height=200, bg=co1)
    frame_divisao.grid(row=0,column=1, pady=0, padx=10, sticky=NSEW)

    frame_tabela_turma = Frame(frame_tabela, width=300, height=200, bg=co2)
    frame_tabela_turma.grid(row=0,column=2, pady=0, padx=10, sticky=NSEW)


#detalhes do curso

    #criar novo curso
    def novo_curso():
        nome = e_nome_curso.get()
        duracao = e_duracao.get()
        periodo = e_periodo.get()

        lista = [nome, duracao, periodo]

        #verificando preenchimento correto
        for i in lista:
            if i == '':
                messagebox.showerror('Erro', 'Preencha todos os campos')
                return
            
        #inserindo os dados
        criar_curso(lista)

        #mostrando mensagem de sucesso
        messagebox.showinfo('Sucesso','Tudo correto!')
        e_nome_curso.delete(0,END)
        e_duracao.delete(0,END)
        e_periodo.delete(0,END)

        mostrar_cursos()

    #atualizar novo curso
    def editar_curso():
        try:
            tree_itens = tree_curso.focus()
            tree_dicionario = tree_curso.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            e_nome_curso.insert(0, tree_lista[1])
            e_duracao.insert(0, tree_lista[2])
            e_periodo.insert(0, tree_lista[3])

            #função para atualizar
            def update():

                nome = e_nome_curso.get()
                duracao = e_duracao.get()
                periodo = e_periodo.get()

                lista = [nome, duracao, periodo, valor_id]

                #verificando preenchimento correto
                for i in lista:
                    if i == '':
                        messagebox.showerror('Erro', 'Preencha todos os campos')
                        return
                    
                #inserindo os dados
                atualizar_curso(lista)

                #mostrando mensagem de sucesso
                messagebox.showinfo('Sucesso','Tudo correto!')

                e_nome_curso.delete(0,END)
                e_duracao.delete(0,END)
                e_periodo.delete(0,END)

                mostrar_cursos()

                #destruindo botao salvar
                botao_salvar.destroy()

            botao_salvar = Button(frame_detalhes, command=update, anchor=CENTER, text='Salvar atualização'.upper(), overrelief=RIDGE, font=('Ivy 7 bold'), bg=co3, fg=co1)
            botao_salvar.place(x=227,y=130)
        
        except IndexError:
            messagebox.showerror('Erro','Selecione um dos curnos na tabela')

    #deletar curso
    def delete_curso():
        try:
            tree_itens = tree_curso.focus()
            tree_dicionario = tree_curso.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            #deletar os dados
            deletar_curso([valor_id])

            #mostrando mensagem de sucesso
            messagebox.showinfo('Sucesso','Tudo correto!')

            mostrar_cursos()

        except IndexError:
            messagebox.showerror('Erro','Selecione um dos curnos na tabela')

            
    l_nome = Label(frame_detalhes, text='Nome do Curso', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_nome.place(x=4,y=10)
    e_nome_curso = Entry(frame_detalhes, width=35, justify='left', relief='solid')
    e_nome_curso.place(x=7,y=40)

    l_duracao = Label(frame_detalhes, text='Duração', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_duracao.place(x=4,y=70)
    e_duracao = Entry(frame_detalhes, width=20, justify='left', relief='solid')
    e_duracao.place(x=7,y=100)

    l_periodo = Label(frame_detalhes, text='Período', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_periodo.place(x=4,y=130)
    e_periodo = Entry(frame_detalhes, width=15, justify='left', relief='solid')
    e_periodo.place(x=7,y=160)

    botao_carregar = Button(frame_detalhes, command= novo_curso, anchor=CENTER, text='Criar Curso'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co3, fg=co1)
    botao_carregar.place(x=107,y=160)

    botao_atualizar = Button(frame_detalhes, command= editar_curso, anchor=CENTER, text='Atualizar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co5, fg=co1)
    botao_atualizar.place(x=187,y=160)

    botao_deletar = Button(frame_detalhes, command=delete_curso, anchor=CENTER, text='Deletar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co6, fg=co1)
    botao_deletar.place(x=267,y=160)

    #tabela cursos
    def mostrar_cursos():
        app_nome = Label(frame_tabela_curso, text="Tabela de Cursos", height=1,pady=0, padx=0, relief="flat", anchor=NW, font=('Ivy 10 bold'), bg=co1, fg=co0)
        app_nome.grid(row=0, column=0, padx=0, pady=10, sticky=NSEW)

        #creating a treeview with dual scrollbars
        list_header = ['ID','Curso','Duração','Período']

        df_list = ver_curso()

        global tree_curso

        tree_curso = ttk.Treeview(frame_tabela_curso, selectmode="extended",columns=list_header, show="headings")
        #scroll vertical
        vsb = ttk.Scrollbar(frame_tabela_curso, orient="vertical", command=tree_curso.yview)
        #scroll horizontal
        hsb = ttk.Scrollbar(frame_tabela_curso, orient="horizontal", command=tree_curso.xview)

        tree_curso.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree_curso.grid(column=0, row=1, sticky='nsew')
        vsb.grid(column=1, row=1, sticky='ns')
        hsb.grid(column=0, row=2, sticky='ew')
        frame_tabela_curso.grid_rowconfigure(0, weight=12)

        hd=["nw","nw","e","e"]
        h=[30,150,80,60]
        n=0

        for col in list_header:
            tree_curso.heading(col, text=col.title(), anchor=NW)
            #ajusta a coluna
            tree_curso.column(col, width=h[n],anchor=hd[n])

            n+=1

        for item in df_list:
            tree_curso.insert('', 'end', values=item)

    mostrar_cursos()

    #linha para separar
    l_linha = Label(frame_detalhes, relief=GROOVE, text='h', width=1, height=100, anchor=NW, font=('Ivy 1'), bg=co0, fg=co0)
    l_linha.place(x=374,y=10)
    l_linha = Label(frame_detalhes, relief=GROOVE, text='h', width=1, height=100, anchor=NW, font=('Ivy 1'), bg=co1, fg=co0)
    l_linha.place(x=372,y=10)

    l_linha = Label(frame_divisao, relief=GROOVE, text='h', width=1, height=140, anchor=NW, font=('Ivy 1'), bg=co0, fg=co0)
    l_linha.place(x=6,y=10)
    l_linha = Label(frame_divisao, relief=GROOVE, text='h', width=1, height=140, anchor=NW, font=('Ivy 1'), bg=co1, fg=co0)
    l_linha.place(x=4,y=10)

    #detalhes da turma

    #criando nova turma
    def nova_turma():
        nome = e_nome_turma.get()
        curso = c_curso.get()
        data = data_inicio.get()

        lista = [nome, curso, data]

        #verificando preenchimento correto
        for i in lista:
            if i == '':
                messagebox.showerror('Erro', 'Preencha todos os campos')
                return
            
        #inserindo os dados
        criar_turma(lista)

        #mostrando mensagem de sucesso
        messagebox.showinfo('Sucesso','Tudo correto!')
        e_nome_turma.delete(0,END)
        c_curso.delete(0,END)
        data_inicio.delete(0,END)

        mostrar_turmas()

    #atualizando turmas
    def editar_turma():
        try:
            tree_itens = tree_turma.focus()
            tree_dicionario = tree_turma.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            e_nome_turma.insert(0, tree_lista[1])
            c_curso.insert(0, tree_lista[2])
            data_inicio.insert(0, tree_lista[3])

            #função para atualizar
            def update():

                nome = e_nome_turma.get()
                curso = c_curso.get()
                data = data_inicio.get()

                lista = [nome, curso, data, valor_id]

                #verificando preenchimento correto
                for i in lista:
                    if i == '':
                        messagebox.showerror('Erro', 'Preencha todos os campos')
                        return
                    
                #inserindo os dados
                atualizar_turma(lista)

                #mostrando mensagem de sucesso
                messagebox.showinfo('Sucesso','Tudo correto!')

                e_nome_turma.delete(0,END)
                c_curso.delete(0,END)
                data_inicio.delete(0,END)

                mostrar_turmas()

                #destruindo botao salvar
                botao_salvar.destroy()

            botao_salvar = Button(frame_detalhes, command=update, anchor=CENTER, text='Salvar atualização'.upper(), overrelief=RIDGE, font=('Ivy 7 bold'), bg=co3, fg=co1)
            botao_salvar.place(x=407,y=130)
        
        except IndexError:
            messagebox.showerror('Erro','Selecione um dos blocos na tabela')


    #deletando turmas
    
    def delete_turma():
        try:
            tree_itens = tree_turma.focus()
            tree_dicionario = tree_turma.item(tree_itens)
            tree_lista = tree_dicionario['values']

            valor_id = tree_lista[0]

            #deletar os dados
            deletar_turma([valor_id])

            #mostrando mensagem de sucesso
            messagebox.showinfo('Sucesso','Tudo correto!')

            mostrar_turmas()

        except IndexError:
            messagebox.showerror('Erro','Selecione um dos blocos na tabela')


    l_nome = Label(frame_detalhes, text='Nome da Turma', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_nome.place(x=404,y=10)
    e_nome_turma = Entry(frame_detalhes, width=35, justify='left', relief='solid')
    e_nome_turma.place(x=407,y=40)

    l_turma = Label(frame_detalhes, text='Curso', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_turma.place(x=404, y=70)

    #pegando os cursos
    cursos = ver_curso()
    curso = []

    for i in cursos:
        curso.append(i[1])  

    c_curso = ttk.Combobox(frame_detalhes, width=20, font=('Ivy 8 bold'))
    c_curso ['values'] = (curso)
    c_curso.place(x=407, y=100)

    l_data_inicio = Label(frame_detalhes, text='Data de início', height=1, anchor=NW, font=('Ivy 10'), bg=co1, fg=co4)
    l_data_inicio.place(x=406, y=130)
    data_inicio = DateEntry(frame_detalhes, width = 10, background = 'darkgreen', foreground = 'white', borderwidth = 2, year = 2025)
    data_inicio.place(x=407, y=160)

    botao_carregar = Button(frame_detalhes, command=nova_turma, anchor=CENTER, text='Salvar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co3, fg=co1)
    botao_carregar.place(x=507,y=160)

    botao_atualizar = Button(frame_detalhes, command=editar_turma, anchor=CENTER, text='Atualizar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co5, fg=co1)
    botao_atualizar.place(x=587,y=160)

    botao_deletar = Button(frame_detalhes, command=delete_turma, anchor=CENTER, text='Deletar'.upper(),width=10, overrelief=RIDGE, font=('Ivy 7 bold'), bg=co6, fg=co1)
    botao_deletar.place(x=667,y=160)

    #tabela de turmas
    def mostrar_turmas():
        app_nome = Label(frame_tabela_turma, text="Tabela de Turmas", height=1,pady=0, padx=0, relief="flat", anchor=NW, font=('Ivy 10 bold'), bg=co1, fg=co4)
        app_nome.grid(row=0, column=0, padx=0, pady=10, sticky=NSEW)

        #creating a treeview with dual scrollbars
        list_header = ['ID','Nome da Turma','Curso','Início']

        df_list = ver_turma()

        global tree_turma

        tree_turma = ttk.Treeview(frame_tabela_turma, selectmode="extended",columns=list_header, show="headings")
        #scroll vertical
        vsb = ttk.Scrollbar(frame_tabela_turma, orient="vertical", command=tree_turma.yview)
        #scroll horizontal
        hsb = ttk.Scrollbar(frame_tabela_turma, orient="horizontal", command=tree_turma.xview)

        tree_turma.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        tree_turma.grid(column=0, row=1, sticky='nsew')
        vsb.grid(column=1, row=1, sticky='ns')
        hsb.grid(column=0, row=2, sticky='ew')
        frame_tabela_turma.grid_rowconfigure(0, weight=12)

        hd=["nw","nw","e","e"]
        h=[30,130,150,80]
        n=0

        for col in list_header:
            tree_turma.heading(col, text=col.title(), anchor=NW)
            #ajusta a coluna
            tree_turma.column(col, width=h[n],anchor=hd[n])

            n+=1

        for item in df_list:
            tree_turma.insert('', 'end', values=item)

    mostrar_turmas()

#função para salvar
def escolher_turma_pdf():
    global janela_selecao
    janela_selecao = Toplevel()
    janela_selecao.title("Selecionar Turma")
    janela_selecao.geometry("300x150")
    janela_selecao.configure(bg=co1)

    l_instrucao = Label(janela_selecao, text="Selecione a Turma:", font=('Ivy 10'), bg=co1, fg=co4)
    l_instrucao.pack(pady=10)

    turmas = ver_turma()
    lista_turmas = [i[1] for i in turmas]
    lista_turmas.insert(0, "Todas") 

    c_turma_pdf = ttk.Combobox(janela_selecao, values=lista_turmas, width=20, font=('Ivy 10'))
    c_turma_pdf.current(0)
    c_turma_pdf.pack(pady=10)

    botao_confirmar = Button(janela_selecao, text="Gerar PDF", command=lambda: salvar(c_turma_pdf.get()), bg=co3, fg=co1)
    botao_confirmar.pack(pady=10)

def salvar(turma_selecionada):
    try:
        janela_selecao.destroy()
    except:
        pass

    filename = fd.asksaveasfilename(
        initialdir="/",
        title=f"Salvar Lista - {turma_selecionada}",
        filetypes=(("PDF File", "*.pdf"), ("All Files", "*.*")),
        defaultextension=".pdf"
    )
    
    if filename:
        try:
            c = canvas.Canvas(filename, pagesize=letter)
            c.setFont('Helvetica-Bold', 16)

            titulo = f'Lista de Alunos - {turma_selecionada}'
            c.drawString(200, 750, titulo)
            
            c.setFont('Helvetica', 10)
            y = 700

            c.drawString(50, y, "ID")
            c.drawString(90, y, "Nome")
            c.drawString(250, y, "Email")
            c.drawString(400, y, "Telefone")
            c.drawString(500, y, "Turma")
            y -= 20
            c.line(50, y+15, 550, y+15)

            todos_alunos = ver_aluno()
            
            alunos_filtrados = []
            if turma_selecionada == "Todas":
                alunos_filtrados = todos_alunos
            else:
                for aluno in todos_alunos:
                    if aluno[7] == turma_selecionada:
                        alunos_filtrados.append(aluno)

            for aluno in alunos_filtrados:
                y -= 20

                if y < 50:
                    c.showPage()
                    c.setFont('Helvetica', 10)
                    y = 750
                    c.drawString(50, y, "ID")
                    c.drawString(90, y, "Nome")
                    c.drawString(500, y, "Turma")
                    y -= 20

                c.drawString(50, y, str(aluno[0]))
                c.drawString(90, y, str(aluno[1]))
                c.drawString(250, y, str(aluno[2]))
                c.drawString(400, y, str(aluno[3]))
                c.drawString(500, y, str(aluno[7]))

            c.save()
            messagebox.showinfo('Sucesso', f'PDF da turma "{turma_selecionada}" gerado!')

        except Exception as e:
            messagebox.showerror('Erro', f'Erro ao gerar PDF: {e}')


def controle(i):
    #cadastro de aluno
    if i == 'cadastro':
        for widget in frame_detalhes.winfo_children():
            widget.destroy()

        for widget in frame_tabela.winfo_children():
            widget.destroy()
        
        aluno()

    elif i == 'adicionar':
        for widget in frame_detalhes.winfo_children():
            widget.destroy()

        for widget in frame_tabela.winfo_children():
            widget.destroy()
        
        adicionar()


    elif i == 'salvar':
        # Limpa os frames
        for widget in frame_detalhes.winfo_children():
            widget.destroy()

        for widget in frame_tabela.winfo_children():
            widget.destroy()

        escolher_turma_pdf()
        


#criando botoes
img_cadastro = Image.open('icones/add.png')
img_cadastro = img_cadastro.resize((18,18))
img_cadastro = ImageTk.PhotoImage(img_cadastro)
label_cadastro = Button(frame_dados, command=lambda:controle('cadastro'), image=img_cadastro, text='Cadastro', width=100, compound=LEFT, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
label_cadastro.place(x=10, y=30)

img_add = Image.open('icones/add.png')
img_add = img_add.resize((18,18))
img_add = ImageTk.PhotoImage(img_add)
label_add = Button(frame_dados, command=lambda:controle('adicionar'), image=img_add, text='Adicionar', width=100, compound=LEFT, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)
label_add.place(x=123, y=30)

img_salvar = Image.open('icones/save.png')
img_salvar = img_salvar.resize((18,18))
img_salvar = ImageTk.PhotoImage(img_salvar)
label_salvar = Button(frame_dados, command=lambda:controle('salvar'), image=img_salvar, text='Salvar', width=100, compound=LEFT, overrelief=RIDGE, font=('Ivy 11'), bg=co1, fg=co0)

label_salvar.place(x=236, y=30)

aluno()
janela.mainloop()