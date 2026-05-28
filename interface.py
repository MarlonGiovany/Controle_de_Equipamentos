# Código Atualizado da Interface


import tkinter as tk
from tkinter import ttk
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

from main import *

from main import (
    cadastrar_equipamento,
    listar_equipamentos,
    deletar_equipamento,
    salvar_dados,
    atualizar_status,
    editar_equipamento,
    cadastrar_usuario,
    validar_login
)



# =========================
# CADASTRAR
# =========================
def cadastrar():

    equipamento = {
        "marca": entrada_marca.get(),
        "modelo": entrada_modelo.get(),
        "serie": entrada_serie.get(),
        "inf": entrada_inf.get(),
        "local": entrada_local.get(),
        "status": entrada_status.get(),
        "historico": []
    }

    cadastrar_equipamento(equipamento)

    limpar_campos()

    atualizar_tabela()


# =========================
# LIMPAR CAMPOS
# =========================
def limpar_campos():

    entrada_marca.delete(0, tk.END)
    entrada_modelo.delete(0, tk.END)
    entrada_serie.delete(0, tk.END)
    entrada_inf.delete(0, tk.END)
    entrada_local.delete(0, tk.END)
    entrada_status.delete(0, tk.END)


# =========================
# FILTRAR TABELA
# =========================
def filtrar_tabela(event=None):

    termo = entrada_busca.get().lower()

    tabela.delete(*tabela.get_children())

    equipamentos = listar_equipamentos()

    for i, eq in enumerate(equipamentos):

        texto = (
            f"{eq['marca']} "
            f"{eq['modelo']} "
            f"{eq['serie']} "
            f"{eq['inf']} "
            f"{eq.get('local', '')} "
            f"{eq['status']}"
        ).lower()

        if termo in texto:

            total_manutencoes = len(eq["historico"])

            tabela.insert(
                "",
                "end",
                values=(
                    i,
                    eq["marca"],
                    eq["modelo"],
                    eq["serie"],
                    eq["inf"],
                    eq.get("local", ""),
                    eq["status"],
                    total_manutencoes
                )
            )


# =========================
# ATUALIZAR TABELA
# =========================
def atualizar_tabela():

    tabela.delete(*tabela.get_children())

    equipamentos = listar_equipamentos()

    for i, eq in enumerate(equipamentos):

        total_manutencoes = len(eq["historico"])

        tabela.insert(
            "",
            "end",
            values=(
                i,
                eq["marca"],
                eq["modelo"],
                eq["serie"],
                eq["inf"],
                eq.get("local", ""),
                eq["status"],
                total_manutencoes
            )
        )


# =========================
# DELETAR
# =========================
def deletar():

    itens = tabela.selection()

    if not itens:
        return

    ids_para_deletar = []

    for item in itens:

        valores = tabela.item(item, "values")

        ids_para_deletar.append(int(valores[0]))

    ids_para_deletar.sort(reverse=True)

    for id_eq in ids_para_deletar:

        deletar_equipamento(id_eq)

    atualizar_tabela()


# =========================
# HISTÓRICO
# =========================
def abrir_historico():

    item = tabela.selection()

    if not item:
        return

    valores = tabela.item(item, "values")

    id_eq = int(valores[0])

    equipamentos = listar_equipamentos()

    equipamento = equipamentos[id_eq]

    janela_historico = tk.Toplevel()

    janela_historico.title("Histórico de Manutenção")

    janela_historico.geometry("700x500")

    titulo = tk.Label(
        janela_historico,
        text=f"Histórico - {equipamento['marca']} {equipamento['modelo']}",
        font=("Arial", 16, "bold")
    )

    titulo.pack(pady=10)

    lista = tk.Listbox(
        janela_historico,
        width=90,
        height=15
    )

    lista.pack(pady=10)

    for manutencao in equipamento["historico"]:

        texto = (
            f"Data: {manutencao['data']} | "
            f"Serviço: {manutencao['servico']}"
        )

        lista.insert(tk.END, texto)

    label_data = tk.Label(
        janela_historico,
        text="Data"
    )

    label_data.pack()

    entrada_data = tk.Entry(
        janela_historico,
        width=30
    )

    entrada_data.pack()

    label_servico = tk.Label(
        janela_historico,
        text="Serviço"
    )

    label_servico.pack()

    entrada_servico = tk.Entry(
        janela_historico,
        width=60
    )

    entrada_servico.pack()

    def adicionar_manutencao():

        nova = {
            "data": entrada_data.get(),
            "servico": entrada_servico.get()
        }

        equipamentos[id_eq]["historico"].append(nova)

        salvar_dados(equipamentos)

        texto = (
            f"Data: {nova['data']} | "
            f"Serviço: {nova['servico']}"
        )

        lista.insert(tk.END, texto)

        entrada_data.delete(0, tk.END)

        entrada_servico.delete(0, tk.END)

        atualizar_tabela()

    botao_add = tk.Button(
        janela_historico,
        text="Adicionar Manutenção",
        command=adicionar_manutencao
    )

    botao_add.pack(pady=10)


# =========================
# ATUALIZAR STATUS
# =========================
def atualizar():

    item = tabela.selection()

    if not item:
        return

    valores = tabela.item(item, "values")

    id_eq = int(valores[0])

    janela_update = tk.Toplevel()

    janela_update.title("Atualizar Status")

    janela_update.geometry("300x200")

    label = tk.Label(
        janela_update,
        text="Novo Status"
    )

    label.pack(pady=10)

    entrada_status_update = tk.Entry(
        janela_update,
        width=30
    )

    entrada_status_update.pack(pady=10)

    def salvar_update():

        novo_status = entrada_status_update.get()

        atualizar_status(id_eq, novo_status)

        atualizar_tabela()

        janela_update.destroy()

    botao_salvar = tk.Button(
        janela_update,
        text="Salvar",
        command=salvar_update
    )

    botao_salvar.pack(pady=20)
    
    # =========================
# EDITAR EQUIPAMENTO
# =========================
def editar():

    item = tabela.selection()

    if not item:
        return

    valores = tabela.item(item, "values")

    id_eq = int(valores[0])

    equipamentos = listar_equipamentos()

    equipamento = equipamentos[id_eq]

    janela_editar = tk.Toplevel()

    janela_editar.title("Editar Equipamento")

    janela_editar.geometry("400x400")

    # MARCA
    tk.Label(janela_editar, text="Marca").pack()

    entrada_marca_edit = tk.Entry(janela_editar, width=40)

    entrada_marca_edit.pack()

    entrada_marca_edit.insert(0, equipamento.get("marca", ""))

    # MODELO
    tk.Label(janela_editar, text="Modelo").pack()

    entrada_modelo_edit = tk.Entry(janela_editar, width=40)

    entrada_modelo_edit.pack()

    entrada_modelo_edit.insert(0, equipamento.get("modelo", ""))

    # SÉRIE
    tk.Label(janela_editar, text="Série").pack()

    entrada_serie_edit = tk.Entry(janela_editar, width=40)

    entrada_serie_edit.pack()

    entrada_serie_edit.insert(0, equipamento.get("serie", ""))

    # INF
    tk.Label(janela_editar, text="INF").pack()

    entrada_inf_edit = tk.Entry(janela_editar, width=40)

    entrada_inf_edit.pack()

    entrada_inf_edit.insert(0, equipamento.get("inf", ""))

    # LOCAL
    tk.Label(janela_editar, text="Local").pack()

    entrada_local_edit = tk.Entry(janela_editar, width=40)

    entrada_local_edit.pack()

    entrada_local_edit.insert(0, equipamento.get("local", ""))

    # STATUS
    tk.Label(janela_editar, text="Status").pack()

    entrada_status_edit = tk.Entry(janela_editar, width=40)

    entrada_status_edit.pack()

    entrada_status_edit.insert(0, equipamento.get("status", ""))

    # SALVAR
    def salvar_edicao():

        novos_dados = {
            "marca": entrada_marca_edit.get(),
            "modelo": entrada_modelo_edit.get(),
            "serie": entrada_serie_edit.get(),
            "inf": entrada_inf_edit.get(),
            "local": entrada_local_edit.get(),
            "status": entrada_status_edit.get()
        }

        editar_equipamento(id_eq, novos_dados)

        atualizar_tabela()

        janela_editar.destroy()

    # BOTÃO
    botao_salvar = tk.Button(
        janela_editar,
        text="Salvar Alterações",
        command=salvar_edicao
    )

    botao_salvar.pack(pady=20)
    
    # =========================
# LOGIN
# =========================
def fazer_login():

    usuario = entrada_usuario_login.get()

    senha = entrada_senha_login.get()

    if validar_login(usuario, senha):

        janela_login.destroy()

        janela.deiconify()

    else:

        messagebox.showerror(
            "Erro",
            "Usuário ou senha inválidos"
        )


# =========================
# CADASTRAR USUÁRIO
# =========================
def cadastrar_novo_usuario():

    usuario = entrada_usuario_cadastro.get()

    senha = entrada_senha_cadastro.get()

    if usuario == "" or senha == "":

        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos"
        )

        return

    sucesso = cadastrar_usuario(usuario, senha)

    if sucesso:

        messagebox.showinfo(
            "Sucesso",
            "Usuário cadastrado!"
        )

        entrada_usuario_cadastro.delete(0, tk.END)

        entrada_senha_cadastro.delete(0, tk.END)

    else:

        messagebox.showerror(
            "Erro",
            "Usuário já existe"
        )


# =========================
# TELA LOGIN
# =========================
janela_login = tk.Toplevel()

janela_login.title("Login")

janela_login.geometry("400x420")

janela_login.configure(bg="#162D63")

janela_login.resizable(False, False)


# TÍTULO
titulo_login = tk.Label(
    janela_login,
    text="LOGIN DO SISTEMA",
    font=("Arial", 20, "bold"),
    fg="white",
    bg="#162D63"
)

titulo_login.pack(pady=20)


# USUÁRIO LOGIN
label_usuario = tk.Label(
    janela_login,
    text="Usuário",
    bg="#162D63",
    fg="white",
    font=("Arial", 10, "bold")
)

label_usuario.pack()

entrada_usuario_login = tk.Entry(
    janela_login,
    width=30,
    font=("Arial", 11)
)

entrada_usuario_login.pack(pady=5)


# SENHA LOGIN
label_senha = tk.Label(
    janela_login,
    text="Senha",
    bg="#162D63",
    fg="white",
    font=("Arial", 10, "bold")
)

label_senha.pack()

entrada_senha_login = tk.Entry(
    janela_login,
    show="*",
    width=30,
    font=("Arial", 11)
)

entrada_senha_login.pack(pady=5)


# BOTÃO LOGIN
botao_login = tk.Button(
    janela_login,
    text="Entrar",
    width=20,
    bg="#16A34A",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#15803D",
    command=fazer_login
)

botao_login.pack(pady=20)


# SEPARADOR
separador = tk.Label(
    janela_login,
    text="Cadastrar Novo Usuário",
    bg="#162D63",
    fg="white",
    font=("Arial", 11, "bold")
)

separador.pack(pady=10)


# USUÁRIO CADASTRO
entrada_usuario_cadastro = tk.Entry(
    janela_login,
    width=30,
    font=("Arial", 11)
)

entrada_usuario_cadastro.pack(pady=5)


# SENHA CADASTRO
entrada_senha_cadastro = tk.Entry(
    janela_login,
    show="*",
    width=30,
    font=("Arial", 11)
)

entrada_senha_cadastro.pack(pady=5)


# BOTÃO CADASTRO
botao_cadastro_usuario = tk.Button(
    janela_login,
    text="Cadastrar Usuário",
    width=20,
    bg="#2563EB",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#1D4ED8",
    command=cadastrar_novo_usuario
)

botao_cadastro_usuario.pack(pady=15)


# =========================
# JANELA PRINCIPAL
# =========================
janela = tk.Tk()
janela.withdraw()
janela.configure(bg="#162D63")
janela.title("Controle de Equipamentos ")
janela.geometry("1200x700")


# =========================
# TÍTULO
# =========================
titulo = tk.Label(
    janela,
    text="CONTROLE DE EQUIPAMENTOS ",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#849FDD"
)

titulo.pack(pady=10)


# =========================
# FORMULÁRIO
# =========================
frame_form = tk.Frame(janela)

frame_form.pack(pady=10)


# MARCA
tk.Label(frame_form, text="Marca").grid(row=0, column=0)

entrada_marca = tk.Entry(frame_form, width=30)

entrada_marca.grid(row=0, column=1, padx=10, pady=5)


# MODELO
tk.Label(frame_form, text="Modelo").grid(row=1, column=0)

entrada_modelo = tk.Entry(frame_form, width=30)

entrada_modelo.grid(row=1, column=1, padx=10, pady=5)


# SÉRIE
tk.Label(frame_form, text="Número Série").grid(row=2, column=0)

entrada_serie = tk.Entry(frame_form, width=30)

entrada_serie.grid(row=2, column=1, padx=10, pady=5)


# INF
tk.Label(frame_form, text="INF").grid(row=3, column=0)

entrada_inf = tk.Entry(frame_form, width=30)

entrada_inf.grid(row=3, column=1, padx=10, pady=5)


# LOCAL
tk.Label(frame_form, text="Local").grid(row=4, column=0)

entrada_local = tk.Entry(frame_form, width=30)

entrada_local.grid(row=4, column=1, padx=10, pady=5)


# STATUS
tk.Label(frame_form, text="Status").grid(row=5, column=0)

entrada_status = tk.Entry(frame_form, width=30)

entrada_status.grid(row=5, column=1, padx=10, pady=5)


# =========================
# BUSCA
# =========================
frame_busca = tk.Frame(janela)

frame_busca.pack(pady=10)

tk.Label(frame_busca, text="Buscar").pack(side="left", padx=5)

entrada_busca = tk.Entry(frame_busca, width=40)

entrada_busca.pack(side="left", padx=5)

entrada_busca.bind("<KeyRelease>", filtrar_tabela)


# =========================
# BOTÕES
# =========================
frame_botoes = tk.Frame(janela)

frame_botoes.pack(pady=10)


# CADASTRAR
botao_cadastrar = tk.Button(
    frame_botoes,
    text="Cadastrar",
    width=15,
    bg="#16A34A",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#15803D",
    command=cadastrar
)

botao_cadastrar.grid(row=0, column=0, padx=10)


# DELETAR
botao_deletar = tk.Button(
    frame_botoes,
    text="Deletar",
    width=15,
    bg="#DC2626",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#B91C1C",
    command=deletar
)
botao_deletar.grid(row=0, column=1, padx=10)


# HISTÓRICO
botao_historico = tk.Button(
    frame_botoes,
    text="Histórico",
    width=15,
    bg="#EA580C",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#C2410C",
    command=abrir_historico
)

botao_historico.grid(row=0, column=2, padx=10)

# EDITAR
botao_editar = tk.Button(
    frame_botoes,
    text="Editar",
    width=15,
    bg="#2563EB",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#1D4ED8",
    command=editar
)

botao_editar.grid(row=0, column=3, padx=10)


# ATUALIZAR STATUS
botao_update = tk.Button(
    frame_botoes,
    text="Atualizar Status",
    width=18,
    bg="#4C37C2",
    fg="white",
    font=("Arial", 10, "bold"),
    activebackground="#6D28D9",
    command=atualizar
)

botao_update.grid(row=0, column=4, padx=10)


# =========================
# TABELA
# =========================
colunas = (
    "ID",
    "Marca",
    "Modelo",
    "Série",
    "INF",
    "Local",
    "Status",
    "Manutenções"
)

tabela = ttk.Treeview(
    janela,
    columns=colunas,
    show="headings",
    height=18,
    selectmode="extended"
)
style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=28
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold")
)

for coluna in colunas:

    tabela.heading(coluna, text=coluna)

    tabela.column(coluna, width=140)

tabela.pack(pady=20)


# =========================
# INICIAR
# =========================
atualizar_tabela()


# =========================
# LOOP
# =========================
janela.mainloop()



