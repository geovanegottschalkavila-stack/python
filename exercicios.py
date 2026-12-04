def formatar_nome(contato):
    nome = contato["nome"]
    email = contato["email"]
    return f"Nome: {nome} | E-mail:{email}"

usuario = {
    "nome" : "Ana",
    "email" : "Ana.goncalves@gmail.com"
}

informação = formatar_nome(usuario)
print(informação)