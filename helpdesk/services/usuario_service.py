from models.usuario import Usuario
from repositories.usuario_repository import UsuarioRepository


class UsuarioService:
    def __init__(self, session):
        self.repository = UsuarioRepository(session)

    def listar_usuarios(self):
        return self.repository.listar()

    def buscar_usuario(self, usuario_id):
        return self.repository.buscar_por_id(usuario_id)

    def criar_usuario(self, dados):
        nome = (dados.get("nome") or "").strip()
        email = (dados.get("email") or "").strip()
        setor = dados.get("setor")

        if not nome:
            raise ValueError("O campo 'nome' é obrigatório.")
        if not email:
            raise ValueError("O campo 'email' é obrigatório.")
        if self.repository.buscar_por_email(email):
            raise ValueError("Já existe um usuário cadastrado com este e-mail.")

        usuario = Usuario(nome=nome, email=email, setor=setor)
        return self.repository.criar(usuario)

    def atualizar_usuario(self, usuario_id, dados):
        usuario = self.repository.buscar_por_id(usuario_id)
        if not usuario:
            return None

        nome = (dados.get("nome", usuario.nome) or "").strip()
        email = (dados.get("email", usuario.email) or "").strip()
        setor = dados.get("setor", usuario.setor)

        if not nome:
            raise ValueError("O campo 'nome' é obrigatório.")
        if not email:
            raise ValueError("O campo 'email' é obrigatório.")

        existente = self.repository.buscar_por_email(email)
        if existente and existente.id != usuario.id:
            raise ValueError("Já existe um usuário cadastrado com este e-mail.")

        usuario.nome = nome
        usuario.email = email
        usuario.setor = setor
        return self.repository.atualizar(usuario)

    def deletar_usuario(self, usuario_id):
        usuario = self.repository.buscar_por_id(usuario_id)
        if not usuario:
            return None, "Usuário não encontrado."

        if self.repository.contar_chamados_do_usuario(usuario_id) > 0:
            return None, "Não é possível excluir um usuário que possui chamados cadastrados."

        self.repository.deletar(usuario)
        return True, None
