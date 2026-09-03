from models.chamado import Chamado


class ChamadoRepository:
    def __init__(self, session):
        self.session = session

    def listar(self):
        return self.session.query(Chamado).all()

    def buscar_por_id(self, chamado_id):
        return self.session.query(Chamado).filter(Chamado.id == chamado_id).first()

    def listar_por_usuario(self, usuario_id):
        return self.session.query(Chamado).filter(Chamado.usuario_id == usuario_id).all()

    def listar_abertos(self):
        return self.session.query(Chamado).filter(Chamado.status == "Aberto").all()

    def listar_por_prioridade(self, prioridade):
        return self.session.query(Chamado).filter(Chamado.prioridade == prioridade).all()

    def contar_por_prioridade_nao_encerrados(self, usuario_id, prioridade):
        return (
            self.session.query(Chamado)
            .filter(
                Chamado.usuario_id == usuario_id,
                Chamado.prioridade == prioridade,
                Chamado.status != "Encerrado",
            )
            .count()
        )

    def criar(self, chamado):
        self.session.add(chamado)
        self.session.commit()
        self.session.refresh(chamado)
        return chamado

    def atualizar(self, chamado):
        self.session.commit()
        self.session.refresh(chamado)
        return chamado

    def deletar(self, chamado):
        self.session.delete(chamado)
        self.session.commit()

    def contar_total(self):
        return self.session.query(Chamado).count()

    def contar_por_status(self, status):
        return self.session.query(Chamado).filter(Chamado.status == status).count()
