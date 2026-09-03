from datetime import datetime

from models.chamado import Chamado
from repositories.chamado_repository import ChamadoRepository
from repositories.usuario_repository import UsuarioRepository

PRIORIDADES_VALIDAS = ("Baixa", "Média", "Alta")
LIMITE_ALTA_NAO_ENCERRADOS = 5

TRANSICOES_PERMITIDAS = {
    "Aberto": {"Em atendimento"},
    "Em atendimento": {"Encerrado"},
    "Encerrado": set(),
}


class ChamadoService:
    def __init__(self, session):
        self.repository = ChamadoRepository(session)
        self.usuario_repository = UsuarioRepository(session)

    def listar_chamados(self):
        return self.repository.listar()

    def buscar_chamado(self, chamado_id):
        return self.repository.buscar_por_id(chamado_id)

    def listar_chamados_do_usuario(self, usuario_id):
        return self.repository.listar_por_usuario(usuario_id)

    def listar_abertos(self):
        return self.repository.listar_abertos()

    def listar_prioridade_alta(self):
        return self.repository.listar_por_prioridade("Alta")

    def criar_chamado(self, dados):
        titulo = (dados.get("titulo") or "").strip()
        descricao = (dados.get("descricao") or "").strip()
        prioridade = dados.get("prioridade")
        tecnico = dados.get("tecnico")
        usuario_id = dados.get("usuario_id")

        if not titulo or len(titulo) < 5:
            raise ValueError("O título é obrigatório e deve possuir pelo menos 5 caracteres.")
        if len(descricao) < 10:
            raise ValueError("A descrição deve possuir pelo menos 10 caracteres.")
        if prioridade not in PRIORIDADES_VALIDAS:
            raise ValueError(f"A prioridade deve ser uma das seguintes: {', '.join(PRIORIDADES_VALIDAS)}.")
        if not usuario_id or not self.usuario_repository.buscar_por_id(usuario_id):
            raise ValueError("O chamado deve estar vinculado a um usuário existente.")

        if prioridade == "Alta":
            total = self.repository.contar_por_prioridade_nao_encerrados(usuario_id, "Alta")
            if total >= LIMITE_ALTA_NAO_ENCERRADOS:
                raise ValueError("Este usuário já possui cinco chamados de prioridade alta não encerrados.")

        chamado = Chamado(
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade,
            status="Aberto",
            tecnico=tecnico,
            data_abertura=datetime.utcnow(),
            usuario_id=usuario_id,
        )
        return self.repository.criar(chamado)

    def atualizar_chamado(self, chamado_id, dados):
        chamado = self.repository.buscar_por_id(chamado_id)
        if not chamado:
            return None

        titulo = (dados.get("titulo", chamado.titulo) or "").strip()
        descricao = (dados.get("descricao", chamado.descricao) or "").strip()
        prioridade = dados.get("prioridade", chamado.prioridade)
        tecnico = dados.get("tecnico", chamado.tecnico)

        if not titulo or len(titulo) < 5:
            raise ValueError("O título deve possuir pelo menos 5 caracteres.")
        if len(descricao) < 10:
            raise ValueError("A descrição deve possuir pelo menos 10 caracteres.")
        if prioridade not in PRIORIDADES_VALIDAS:
            raise ValueError(f"A prioridade deve ser uma das seguintes: {', '.join(PRIORIDADES_VALIDAS)}.")

        chamado.titulo = titulo
        chamado.descricao = descricao
        chamado.prioridade = prioridade
        chamado.tecnico = tecnico
        return self.repository.atualizar(chamado)

    def deletar_chamado(self, chamado_id):
        chamado = self.repository.buscar_por_id(chamado_id)
        if not chamado:
            return None
        self.repository.deletar(chamado)
        return True

    def _alterar_status(self, chamado_id, novo_status):
        chamado = self.repository.buscar_por_id(chamado_id)
        if not chamado:
            return None, "Chamado não encontrado."

        if novo_status not in TRANSICOES_PERMITIDAS.get(chamado.status, set()):
            return None, f"Não é permitido alterar o status de '{chamado.status}' para '{novo_status}'."

        chamado.status = novo_status
        return self.repository.atualizar(chamado), None

    def iniciar_atendimento(self, chamado_id):
        return self._alterar_status(chamado_id, "Em atendimento")

    def encerrar_chamado(self, chamado_id):
        return self._alterar_status(chamado_id, "Encerrado")

    def obter_estatisticas(self):
        return {
            "usuarios": len(self.usuario_repository.listar()),
            "chamados": self.repository.contar_total(),
            "abertos": self.repository.contar_por_status("Aberto"),
            "em_atendimento": self.repository.contar_por_status("Em atendimento"),
            "encerrados": self.repository.contar_por_status("Encerrado"),
        }
