# Representa um usuário com senha privada e validação de tamanho mínimo.
class Usuario:
    # Guarda o nome e define a senha inicial por meio do método de validação.
    def __init__(self, nome_usuario, senha):
        self.nome_usuario = nome_usuario
        self.__senha = None           # atributo privado
        self.alterar_senha(senha)     # reaproveita a validação

    # Atualiza a senha somente se ela tiver pelo menos oito caracteres.
    def alterar_senha(self, nova_senha):
        if len(nova_senha) < 8:
            print("Erro: a senha deve ter pelo menos 8 caracteres.")
        else:
            self.__senha = nova_senha
            print("Senha alterada com sucesso.")

    # Compara o nome de usuário e a senha informados com os dados armazenados.
    def verificar_senha(self, nome_usuario, senha):
        if nome_usuario == self.nome_usuario and senha == self.__senha:
            return "Login realizado com sucesso!"
        return "Login ou senha errada, tente novamente."


# Cria um usuário de exemplo com uma senha inicial válida.
u = Usuario("arthur", "senha1234")

# Demonstra um login correto e duas tentativas com credenciais incorretas.
print(u.verificar_senha("arthur", "senha1234"))   # Login realizado com sucesso!
print(u.verificar_senha("arthur", "errada123"))   # Login ou senha errada, tente novamente.
print(u.verificar_senha("outro", "senha1234"))    # Login ou senha errada, tente novamente.

# Testa uma senha curta recusada e depois define uma senha válida nova.
u.alterar_senha("123")             # Erro: a senha deve ter pelo menos 8 caracteres.
u.alterar_senha("novaSenha99")     # Senha alterada com sucesso.

# Confirma que a senha antiga não funciona mais e que a nova senha funciona.
print(u.verificar_senha("arthur", "senha1234"))   # senha antiga: erro
print(u.verificar_senha("arthur", "novaSenha99")) # Login realizado com sucesso!