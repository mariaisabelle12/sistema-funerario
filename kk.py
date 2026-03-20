import tkinter as tk
from tkinter import ttk, messagebox

# Banco de dados simples (em memória)
clientes = []
servicos = []

# Funções de cadastro
def cadastrar_cliente(nome, cpf):
    clientes.append({"nome": nome, "cpf": cpf})
    messagebox.showinfo("Sucesso", "Cliente cadastrado com sucesso!")

def cadastrar_servico(tipo, preco):
    servicos.append({"tipo": tipo, "preco": preco})
    messagebox.showinfo("Sucesso", "Serviço cadastrado com sucesso!")

# Telas de cadastro
def tela_cadastro_cliente():
    janela = tk.Toplevel()
    janela.title("Cadastro de Cliente")

    tk.Label(janela, text="Nome:").grid(row=0, column=0)
    entry_nome = tk.Entry(janela)
    entry_nome.grid(row=0, column=1)

    tk.Label(janela, text="CPF:").grid(row=1, column=0)
    entry_cpf = tk.Entry(janela)
    entry_cpf.grid(row=1, column=1)

    def salvar():
        nome = entry_nome.get()
        cpf = entry_cpf.get()
        if nome and cpf:
            cadastrar_cliente(nome, cpf)
            janela.destroy()
        else:
            messagebox.showerror("Erro", "Preencha todos os campos")

    tk.Button(janela, text="Salvar", command=salvar).grid(row=2, columnspan=2)

def tela_cadastro_servico():
    janela = tk.Toplevel()
    janela.title("Cadastro de Serviço")

    tk.Label(janela, text="Tipo de Serviço:").grid(row=0, column=0)
    entry_tipo = tk.Entry(janela)
    entry_tipo.grid(row=0, column=1)

    tk.Label(janela, text="Preço (R$):").grid(row=1, column=0)
    entry_preco = tk.Entry(janela)
    entry_preco.grid(row=1, column=1)

    def salvar():
        tipo = entry_tipo.get()
        preco = entry_preco.get()
        if tipo and preco:
            try:
                preco_float = float(preco)
                cadastrar_servico(tipo, preco_float)
                janela.destroy()
            except ValueError:
                messagebox.showerror("Erro", "Preço deve ser um número")
        else:
            messagebox.showerror("Erro", "Preencha todos os campos")

    tk.Button(janela, text="Salvar", command=salvar).grid(row=2, columnspan=2)

def listar_clientes():
    janela = tk.Toplevel()
    janela.title("Clientes Cadastrados")
    for i, cliente in enumerate(clientes):
        tk.Label(janela, text=f"{i+1}. {cliente['nome']} - CPF: {cliente['cpf']}").pack()

def listar_servicos():
    janela = tk.Toplevel()
    janela.title("Serviços Cadastrados")
    for i, servico in enumerate(servicos):
        tk.Label(janela, text=f"{i+1}. {servico['tipo']} - R$ {servico['preco']:.2f}").pack()

# Janela principal
root = tk.Tk()
root.title("Sistema Funerário")

ttk.Label(root, text="Sistema de Gestão Funerária", font=("Helvetica", 16)).pack(pady=10)

ttk.Button(root, text="Cadastrar Cliente", command=tela_cadastro_cliente).pack(pady=5)
ttk.Button(root, text="Cadastrar Serviço", command=tela_cadastro_servico).pack(pady=5)
ttk.Button(root, text="Listar Clientes", command=listar_clientes).pack(pady=5)
ttk.Button(root, text="Listar Serviços", command=listar_servicos).pack(pady=5)

ttk.Button(root, text="Sair", command=root.quit).pack(pady=20)

root.mainloop()