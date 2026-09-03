from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Chamado(Base):
    __tablename__ = "chamados"

    id = Column(Integer, primary_key=True, autoincrement=True)
    titulo = Column(String(150), nullable=False)
    descricao = Column(String(1000), nullable=False)
    prioridade = Column(String(10), nullable=False)
    status = Column(String(20), nullable=False, default="Aberto")
    tecnico = Column(String(120), nullable=True)
    data_abertura = Column(DateTime, nullable=False, default=datetime.utcnow)
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)

    usuario = relationship("Usuario", back_populates="chamados")

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "descricao": self.descricao,
            "prioridade": self.prioridade,
            "status": self.status,
            "tecnico": self.tecnico,
            "data_abertura": self.data_abertura.isoformat() if self.data_abertura else None,
            "usuario_id": self.usuario_id,
        }
