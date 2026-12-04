def criar_usuarios():
    return {
        1: {"nome": "Ana", "email": "Ana.beatriz@gmail.com"},
        2: {"nome": "Carlos", "email": "carlos.souza@gmail.com"},
        3: {"nome": "Marina", "email": "marina@exemplo.com"}
    }

def formatar_contato(contato):
    return f"nome: {contato['nome']} | email: {contato['email']}"

def exibir_contatos(dicionario_usuarios):
    resultado = ""
    for usuario in dicionario_usuarios.values():
        resultado += formatar_contato(usuario) + "\n"
    print(resultado.strip())

usuarios = criar_usuarios()
exibir_contatos(usuarios)