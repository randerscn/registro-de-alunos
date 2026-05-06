import sqlite3
from tkinter import messagebox

class SistemaDeRegistro:
    def __init__(self):
        self.conn = sqlite3.connect('estudante.db')
        self.c = self.conn.cursor()
        self.create_table()


    def create_table(self):
        self.c.execute('''CREATE TABLE IF NOT EXISTS estudantes(
                       id INTEGER PRIMARY KEY AUTOINCREMENT,
                       nome TEXT NOT NULL,
                       email TEXT NOT NULL,
                       tel TEXT NOT NULL,
                       sexo TEXT NOT NULL,
                       data_nascimento TEXT NOT NULL,
                       endereco TEXT NOT NULL,
                       curso TEXT NOT NULL,
                       imagem TEXT NOT NULL)''')
    
    def adicionar_estudante(self, estudantes):
        self.c.execute("INSERT INTO estudantes (nome, email, tel, sexo, data_nascimento, endereco, curso, imagem) VALUES (?, ?, ?, ?, ?, ?, ?, ?)", 
                       (estudantes))
        self.conn.commit()

        #mostrando mensagem de sucesso
        messagebox.showinfo("Sucesso", "Estudante adicionado com sucesso!")

    
    def ver_estudantes(self):
        self.c.execute(" SELECT * FROM estudantes")
        dados = self.c.fetchall()

        for i in dados:
            print(f'ID: {i[0]} | Nome: {i[1]} | email: {i[2]} | tel: {i[3]} | sexo: {i[4]} | data_nascimento: {i[5]} | endereco: {i[6]} | curso: {i[7]} | imagem: {i[8]}')

    def procurar_estudante(self, id):
         self.c.execute("SELECT * FROM estudantes WHERE id=?", (id,))
         dados = self.c.fetchall()

         print(f'ID: {dados[0]} | Nome: {dados[1]} | email: {dados[2]} | tel: {dados[3]} | sexo: {dados[4]} | data_nascimento: {dados[5]} | endereco: {dados[6]} | curso: {dados[7]} | imagem: {dados[8]}')



    def atualiza_estudante(self, novo_valores):
        query = "UPDATE estudantes SET nome=?, email=?, tel=?, sexo=?, data_nascimento=?, endereco=?,  curso=?, imagem=? WHERE ID=?"
        self.c.execute(query,novo_valores)
        self.conn.commit()

        messagebox.showinfo("Sucesso", f"Estudante com ID: {novo_valores[8]} foi atualizado")



    def delete_estudante(self,id):
        self.c.execute("DELETE FROM estudantes WHERE id=?", (id,))
        self.conn.commit()

        messagebox.showinfo("Sucesso", f"Estudante com ID: {id} foi deletado")


# Criando uma instancia do Sistema de registro

sistema_de_registro = SistemaDeRegistro() 

estudante = ('dani', 'dani@gmail.com','998570655', 'M', '01/10/85', 'Brasil,Estrela RS', 'Ciencias Contábeis ', 'imagem2.png')

sistema_de_registro.adicionar_estudante(estudante)