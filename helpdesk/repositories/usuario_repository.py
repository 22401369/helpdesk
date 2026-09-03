from models.usuario import Usuario
from models.chamado import Chamado


class UsuarioRepository:
    def __init__(self, session):
        self.session = session

    def listar(self):
        return self.session.query(Usuario).all()

    def buscar_por_id(self, usuario_id):
        return self.session.query(Usuario).filter(Usuario.id == usuario_id).first()

    def buscar_por_email(self, email):
        return self.session.query(Usuario).filter(Usuario.email == email).first()

    def criar(self, usuario):
        self.session.add(usuario)
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

    def atualizar(self, usuario):
        self.session.commit()
        self.session.refresh(usuario)
        return usuario

    def deletar(self, usuario):
        self.session.delete(usuario)
        self.session.commit()

    def contar_chamados_do_usuario(self, usuario_id):
        return self.session.query(Chamado).filter(Chamado.usuario_id == usuario_id).count()
