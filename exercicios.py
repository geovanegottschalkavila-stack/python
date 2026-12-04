def formatar_nome(contato):
    nome = contato["nome"]
    email = contato["email"]
    return f"Nome: {nome} | E-mail:{email}"

usuario = {
    "nome" : "Ana",
    "email" : "Ana.goncalves@gmail.com"
}


usuario2 = {
    "nome" : "Douglas",
    "email" : "douglas.weiland@gmail.com"
}

usuario3 = {
    "nome" : "Rafaél",
    "email" : "rafael.silva@gmail.com"
}

print(formatar_nome(usuario))
print(formatar_nome(usuario2))
print(formatar_nome(usuario3))