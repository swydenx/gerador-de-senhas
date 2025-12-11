import tkinter as tk
from tkinter import ttk
import secrets
import string

def gerar_senha():
    tamanho = int(entry_tamanho.get())

    caracteres = ""
    if var_maiuscula.get():
        caracteres += string.ascii_uppercase
    if var_minuscula.get():
        caracteres += string.ascii_lowercase
    if var_numeros.get():
        caracteres += string.digits
    if var_simbolos.get():
        caracteres += "!@#$%^&*()-_=+[]{};:,.<>?"

    if not caracteres:
        resultado_var.set("Selecione ao menos 1 tipo!")
        return

    senha = ''.join(secrets.choice(caracteres) for _ in range(tamanho))
    resultado_var.set(senha)

# --- JANELA PRINCIPAL ---
janela = tk.Tk()
janela.title("Gerador de Senhas")
janela.geometry("350x380")
janela.resizable(False, False)

# VARIÁVEIS
resultado_var = tk.StringVar()
var_maiuscula = tk.BooleanVar(value=True)
var_minuscula = tk.BooleanVar(value=True)
var_numeros = tk.BooleanVar(value=True)
var_simbolos = tk.BooleanVar(value=True)

# --- INTERFACE ---
titulo = tk.Label(janela, text="Gerador de Senhas Fortes", font=("Arial", 15, "bold"))
titulo.pack(pady=10)

frame = tk.Frame(janela)
frame.pack(pady=5)

tk.Label(frame, text="Tamanho da senha:").grid(row=0, column=0, sticky="w")
entry_tamanho = ttk.Entry(frame)
entry_tamanho.insert(0, "16")
entry_tamanho.grid(row=0, column=1, padx=5, pady=5)

ttk.Checkbutton(frame, text="Letras Maiúsculas", variable=var_maiuscula).grid(row=1, column=0, sticky="w")
ttk.Checkbutton(frame, text="Letras Minúsculas", variable=var_minuscula).grid(row=2, column=0, sticky="w")
ttk.Checkbutton(frame, text="Números", variable=var_numeros).grid(row=3, column=0, sticky="w")
ttk.Checkbutton(frame, text="Símbolos", variable=var_simbolos).grid(row=4, column=0, sticky="w")

btn_gerar = ttk.Button(janela, text="Gerar Senha", command=gerar_senha)
btn_gerar.pack(pady=15)

resultado = tk.Entry(janela, textvariable=resultado_var, font=("Arial", 12), justify="center")
resultado.pack(fill="x", padx=20)

# Rodar app
janela.mainloop()
