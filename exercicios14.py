def formatar_usuario(usuario):
    return f"{usuario['nome']} <{usuario['email']}>"
    #return usuario["nome"]+" <"+usuario["email"]+">"

nome = input("Digite o nome do usuário: ")
email = input("Digite o email do usuário: ")

usuario = {
    "nome": nome,
    "email": email
}

print(formatar_usuario(usuario))

#11 - Criar uma função que recebe uma lista de usuários com nome e e-mail e retorna a lista toda formatada
def formatar_usuario(usuario):
    return f"{usuario['nome']} <{usuario['email']}>"

def formatar_lista_usuarios(lista_usuarios):
    lista_formatada = []
    for usuario in lista_usuarios:
        lista_formatada.append(formatar_usuario(usuario))
    return lista_formatada

usuario01 = {
    "nome": "João da silva",
    "email": "joao.silva@example.com"
}
usuario02 = {
    "nome": "Maria de Souza",
    "email": "mariazinha@teste.com"
}

lista_usuarios = [usuario01, usuario02]
print(formatar_lista_usuarios(lista_usuarios))