import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import ctypes

# --- AJUSTE DE NITIDEZ ---
try:
    ctypes.windll.shcore.SetProcessDpiAwareness(1)
except Exception:
    pass

# --- FUNÇÕES ---
def abrir_gestao_alunos():
    try:
        python_exe = sys.executable
        if os.path.exists("app_alunos.py"):
            subprocess.Popen([python_exe, "app_alunos.py"], shell=True)
        else:
            messagebox.showerror("Erro", "Arquivo 'app_alunos.py' não encontrado!")
    except Exception as e:
        messagebox.showerror("Erro", f"Falha ao abrir: {e}")

def em_desenvolvimento():
    messagebox.showinfo("SmartLab Hub", "Funcionalidade em desenvolvimento para a Escola Arnaldo Antônio!")

# --- INTERFACE ---
root = tk.Tk()
root.title("SMARTLAB HUB - PAINEL CENTRAL")
root.geometry("1000x750")
root.configure(bg="#f8f9fa")

# Centralizar na tela
sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()
root.geometry(f"1000x750+{(sw-1000)//2}+{(sh-750)//2}")

# --- CABEÇALHO ---
header = tk.Frame(root, bg="#ffffff", height=90, bd=0, highlightthickness=1, highlightbackground="#e0e0e0")
header.pack(fill="x")

tk.Label(header, text="SMARTLAB HUB", font=("Segoe UI", 22, "bold"), bg="#ffffff", fg="#333333").pack(side="left", padx=50, pady=20)
tk.Label(header, text="PROF. MAX | DOM ELISEU", font=("Segoe UI", 9, "bold"), bg="#ffffff", fg="#007bff").pack(side="right", padx=50, pady=30)

tk.Label(root, text="PAINEL DE CONTROLE", font=("Segoe UI", 12), bg="#f8f9fa", fg="#888888").pack(pady=(40, 20))

# --- CONTAINER DE CARDS ---
frame_cards = tk.Frame(root, bg="#f8f9fa")
frame_cards.pack(expand=True) # Centraliza o bloco de cards na tela

def criar_card(icone, titulo, descricao, cor, comando, r, c):
    # Frame Externo (O Card)
    card = tk.Frame(frame_cards, bg="#ffffff", highlightthickness=1, 
                    highlightbackground="#e0e0e0", cursor="hand2",
                    width=320, height=220)
    card.grid(row=r, column=c, padx=20, pady=20)
    card.grid_propagate(False) # Trava o tamanho para não entortar

    # Barra lateral colorida
    barra = tk.Frame(card, bg=cor, width=6)
    barra.pack(side="left", fill="y")
    
    # Conteúdo Interno
    cnt = tk.Frame(card, bg="#ffffff")
    cnt.pack(expand=True) # Centraliza o conteúdo dentro do card

    lbl_icon = tk.Label(cnt, text=icone, font=("Segoe UI", 40), bg="#ffffff", fg=cor)
    lbl_icon.pack(pady=(5, 0))

    lbl_title = tk.Label(cnt, text=titulo, font=("Segoe UI", 12, "bold"), bg="#ffffff", fg="#333333")
    lbl_title.pack(pady=5)

    lbl_desc = tk.Label(cnt, text=descricao, font=("Segoe UI", 9), bg="#ffffff", fg="#999999")
    lbl_desc.pack()

    # Eventos de clique e hover para todos os elementos
    elementos = [card, barra, cnt, lbl_icon, lbl_title, lbl_desc]
    
    def on_click(event): comando()
    def on_enter(event): card.configure(highlightbackground=cor, highlightthickness=2)
    def on_leave(event): card.configure(highlightbackground="#e0e0e0", highlightthickness=1)

    for el in elementos:
        el.bind("<Button-1>", on_click)
        el.bind("<Enter>", on_enter)
        el.bind("<Leave>", on_leave)

# --- GRADE DE FUNCIONALIDADES (R, C) ---
# Aqui estão as 4 funcionalidades de volta:
criar_card("👥", "GESTÃO DE ALUNOS", "Matrículas e Cadastros", "#007bff", abrir_gestao_alunos, 0, 0)
criar_card("📦", "INVENTÁRIO", "Kits Arduino e Peças", "#28a745", em_desenvolvimento, 0, 1)
criar_card("📅", "PLANO DE AULA", "Cronograma de Robótica", "#dc3545", em_desenvolvimento, 1, 0)
criar_card("📊", "RELATÓRIOS", "Exportar PDF / Excel", "#ffc107", em_desenvolvimento, 1, 1)

# --- RODAPÉ ---
tk.Label(root, text="v1.2.4 | © 2026 Tecnologia Educacional | Dom Eliseu-PA", 
         font=("Segoe UI", 8), bg="#f8f9fa", fg="#bbbbbb").pack(side="bottom", pady=25)

root.mainloop()