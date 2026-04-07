import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# --- CONEXÃO ---
def conectar():
    return mysql.connector.connect(
        host="localhost", user="root", password="", database="escola_max"
    )

# --- LÓGICA DE EDIÇÃO ---
def carregar_dados(event):
    # Pega a linha selecionada e coloca os dados nas caixas de texto
    item_selecionado = tree.selection()
    if item_selecionado:
        valores = tree.item(item_selecionado)['values']
        # Limpa e preenche
        limpar()
        ent_nome.insert(0, valores[1])
        ent_email.insert(0, valores[2])
        ent_tel.insert(0, valores[3])
        combo_sexo.set(valores[4])
        ent_curso.insert(0, valores[5])

def atualizar():
    selecionado = tree.selection()
    if not selecionado:
        return messagebox.showwarning("Aviso", "Selecione um aluno na lista para editar!")
    
    id_aluno = tree.item(selecionado)['values'][0]
    try:
        db = conectar(); cursor = db.cursor()
        sql = "UPDATE alunos SET nome=%s, email=%s, telefone=%s, sexo=%s, curso=%s WHERE id=%s"
        valores = (ent_nome.get(), ent_email.get(), ent_tel.get(), combo_sexo.get(), ent_curso.get(), id_aluno)
        cursor.execute(sql, valores)
        db.commit(); db.close()
        listar(); limpar(); messagebox.showinfo("Sucesso", "Dados atualizados!")
    except Exception as e: messagebox.showerror("Erro", f"Falha ao atualizar: {e}")

# --- FUNÇÕES BÁSICAS ---
def adicionar():
    try:
        db = conectar(); cursor = db.cursor()
        sql = "INSERT INTO alunos (nome, email, telefone, sexo, curso) VALUES (%s, %s, %s, %s, %s)"
        cursor.execute(sql, (ent_nome.get(), ent_email.get(), ent_tel.get(), combo_sexo.get(), ent_curso.get()))
        db.commit(); db.close()
        limpar(); listar()
    except Exception as e: messagebox.showerror("Erro", f"Erro: {e}")

def deletar():
    selecionado = tree.selection()
    if not selecionado: return messagebox.showwarning("Aviso", "Selecione alguém!")
    if messagebox.askyesno("Confirmar", "Deseja mesmo excluir?"):
        id_aluno = tree.item(selecionado)['values'][0]
        db = conectar(); cursor = db.cursor()
        cursor.execute("DELETE FROM alunos WHERE id = %s", (id_aluno,))
        db.commit(); db.close()
        listar(); limpar()

def listar():
    for i in tree.get_children(): tree.delete(i)
    db = conectar(); cursor = db.cursor()
    cursor.execute("SELECT * FROM alunos")
    for row in cursor.fetchall(): tree.insert("", "end", values=row)
    db.close()

def limpar():
    ent_nome.delete(0, 'end'); ent_email.delete(0, 'end')
    ent_tel.delete(0, 'end'); ent_curso.delete(0, 'end')

# --- INTERFACE ---
root = tk.Tk()
root.title("SMARTLAB MANAGER - PROF. MAX")
root.geometry("900x650")
root.configure(bg="#121212")

# Título
tk.Label(root, text="SISTEMA DE GESTÃO DE ALUNOS", font=("Orbitron", 18, "bold"), bg="#121212", fg="#00f2ff").pack(pady=20)

# Campos
frame_form = tk.Frame(root, bg="#121212")
frame_form.pack(pady=10)

def criar_input(row, col, txt):
    tk.Label(frame_form, text=txt, bg="#121212", fg="#aaa").grid(row=row, column=col, padx=10, pady=5, sticky="w")
    e = tk.Entry(frame_form, width=30, bg="#2d2d2d", fg="white", borderwidth=0)
    e.grid(row=row, column=col+1, padx=10, pady=5, ipady=3)
    return e

ent_nome = criar_input(0, 0, "NOME:")
ent_email = criar_input(0, 2, "EMAIL:")
ent_tel = criar_input(1, 0, "TELEFONE:")
ent_curso = criar_input(2, 0, "CURSO/SÉRIE:")

tk.Label(frame_form, text="SEXO:", bg="#121212", fg="#aaa").grid(row=1, column=2, padx=10, pady=5, sticky="w")
combo_sexo = ttk.Combobox(frame_form, values=["Masculino", "Feminino"], width=27)
combo_sexo.grid(row=1, column=3, padx=10, pady=5)

# Botões
frame_btn = tk.Frame(root, bg="#121212")
frame_btn.pack(pady=20)

btn_style = {"font": ("Inter", 9, "bold"), "width": 12, "bd": 0, "cursor": "hand2"}

tk.Button(frame_btn, text="ADICIONAR", bg="#00f2ff", fg="black", command=adicionar, **btn_style).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="ATUALIZAR", bg="#ffd700", fg="black", command=atualizar, **btn_style).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="LIMPAR", bg="#555", fg="white", command=limpar, **btn_style).grid(row=0, column=2, padx=5)
tk.Button(frame_btn, text="ELIMINAR", bg="#ff4d4d", fg="white", command=deletar, **btn_style).grid(row=0, column=3, padx=5)

# Tabela
tree = ttk.Treeview(root, columns=(1,2,3,4,5,6), show="headings", height=12)
tree.pack(padx=30, pady=10, fill="both", expand=True)

# Evento para carregar ao clicar
tree.bind("<<TreeviewSelect>>", carregar_dados)

for i, col in enumerate(["ID", "NOME", "EMAIL", "TELEFONE", "SEXO", "CURSO"], 1):
    tree.heading(i, text=col)
    tree.column(i, width=100, anchor="center")

listar()
root.mainloop()