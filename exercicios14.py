def formatar_contato(contato):
    nome = contato["nome"]
    email = contato["email"]
    return f"{nome}<<{email}>>"

usuario = {
    "nome" : "Geovane",
    "email" : "Geovane.avila@gmail.com"
}

Novo_usuario = formatar_contato(usuario)
print(Novo_usuario)