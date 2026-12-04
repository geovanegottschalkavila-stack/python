def formatar_contato(contato):
    nome = contato["nome"]
    email = contato["email"]
    return f"Nome: {nome} | E-mail: {email}"

usuario = {
    "nome": "Mariana Silva",
    "email": "mariana.silva@exemplo.com"
}

texto_formatado = formatar_contato(usuario)
print(texto_formatado)
# Saída: Nome: Mariana Silva | E-mail: mariana.silva@exemplo.com