import json

ARQUIVO = "equipamentos.json"
# =========================
# CARREGAR DADOS
# =========================
def carregar_dados():

    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except:
        return []


# =========================
# SALVAR DADOS
# =========================
def salvar_dados(equipamentos):

    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:

        json.dump(
            equipamentos,
            arquivo,
            indent=4,
            ensure_ascii=False
        )


# =========================
# CADASTRAR
# =========================
def cadastrar_equipamento(equipamento):

    equipamentos = carregar_dados()

    # GARANTIR CAMPOS NOVOS
    if "local" not in equipamento:
        equipamento["local"] = ""

    if "historico" not in equipamento:
        equipamento["historico"] = []

    equipamentos.append(equipamento)

    salvar_dados(equipamentos)


# =========================
# LISTAR
# =========================
def listar_equipamentos():

    equipamentos = carregar_dados()

    # GARANTE COMPATIBILIDADE
    for eq in equipamentos:

        if "local" not in eq:
            eq["local"] = ""

        if "historico" not in eq:
            eq["historico"] = []

    return equipamentos


# =========================
# DELETAR
# =========================
def deletar_equipamento(id_eq):

    equipamentos = carregar_dados()

    if 0 <= id_eq < len(equipamentos):

        equipamentos.pop(id_eq)

        salvar_dados(equipamentos)


# =========================
# ATUALIZAR STATUS
# =========================
def atualizar_status(id_eq, novo_status):

    equipamentos = carregar_dados()

    if 0 <= id_eq < len(equipamentos):

        equipamentos[id_eq]["status"] = novo_status

        salvar_dados(equipamentos)


# =========================
# ATUALIZAR LOCAL
# =========================
def atualizar_local(id_eq, novo_local):

    equipamentos = carregar_dados()

    if 0 <= id_eq < len(equipamentos):

        equipamentos[id_eq]["local"] = novo_local

        salvar_dados(equipamentos)


# =========================
# BUSCAR EQUIPAMENTOS
# =========================
def buscar_equipamentos(termo):

    equipamentos = carregar_dados()

    encontrados = []

    termo = termo.lower()

    for eq in equipamentos:

        texto = (
            f"{eq.get('marca', '')} "
            f"{eq.get('modelo', '')} "
            f"{eq.get('serie', '')} "
            f"{eq.get('inf', '')} "
            f"{eq.get('local', '')} "
            f"{eq.get('status', '')}"
        ).lower()

        if termo in texto:

            encontrados.append(eq)

    return encontrados
# =========================
# EDITAR EQUIPAMENTO
# =========================
def editar_equipamento(id_eq, novos_dados):

    equipamentos = carregar_dados()

    if 0 <= id_eq < len(equipamentos):

        equipamentos[id_eq]["marca"] = novos_dados["marca"]
        equipamentos[id_eq]["modelo"] = novos_dados["modelo"]
        equipamentos[id_eq]["serie"] = novos_dados["serie"]
        equipamentos[id_eq]["inf"] = novos_dados["inf"]
        equipamentos[id_eq]["local"] = novos_dados["local"]
        equipamentos[id_eq]["status"] = novos_dados["status"]

        salvar_dados(equipamentos)
        
 # =========================
# USUÁRIOS
# =========================

ARQUIVO_USUARIOS = "usuarios.json"


# =========================
# CARREGAR USUÁRIOS
# =========================
def carregar_usuarios():

    try:
        with open(ARQUIVO_USUARIOS, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)

    except:
        return []


# =========================
# SALVAR USUÁRIOS
# =========================
def salvar_usuarios(usuarios):

    with open(ARQUIVO_USUARIOS, "w", encoding="utf-8") as arquivo:

        json.dump(
            usuarios,
            arquivo,
            indent=4,
            ensure_ascii=False
        )


# =========================
# CADASTRAR USUÁRIO
# =========================
def cadastrar_usuario(usuario, senha):

    usuarios = carregar_usuarios()

    # VERIFICA SE JÁ EXISTE
    for u in usuarios:

        if u["usuario"] == usuario:

            return False

    novo_usuario = {

        "usuario": usuario,
        "senha": senha

    }

    usuarios.append(novo_usuario)

    salvar_usuarios(usuarios)

    return True


# =========================
# VALIDAR LOGIN
# =========================
def validar_login(usuario, senha):

    usuarios = carregar_usuarios()

    for u in usuarios:

        if u["usuario"] == usuario and u["senha"] == senha:

            return True

    return False
    