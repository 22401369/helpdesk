from flask import Blueprint, request, jsonify

from database import get_session
from services.chamado_service import ChamadoService

chamado_bp = Blueprint("chamado_bp", __name__)


@chamado_bp.route("/chamados", methods=["GET"])
def listar_chamados():
    session = get_session()
    try:
        chamados = ChamadoService(session).listar_chamados()
        return jsonify([c.to_dict() for c in chamados]), 200
    finally:
        session.close()


@chamado_bp.route("/chamados/abertos", methods=["GET"])
def listar_abertos():
    session = get_session()
    try:
        chamados = ChamadoService(session).listar_abertos()
        return jsonify([c.to_dict() for c in chamados]), 200
    finally:
        session.close()


@chamado_bp.route("/chamados/prioridade/alta", methods=["GET"])
def listar_prioridade_alta():
    session = get_session()
    try:
        chamados = ChamadoService(session).listar_prioridade_alta()
        return jsonify([c.to_dict() for c in chamados]), 200
    finally:
        session.close()


@chamado_bp.route("/chamados", methods=["POST"])
def criar_chamado():
    session = get_session()
    try:
        dados = request.get_json(silent=True) or {}
        chamado = ChamadoService(session).criar_chamado(dados)
        return jsonify(chamado.to_dict()), 201
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400
    finally:
        session.close()


@chamado_bp.route("/chamados/<int:chamado_id>", methods=["PUT"])
def atualizar_chamado(chamado_id):
    session = get_session()
    try:
        dados = request.get_json(silent=True) or {}
        chamado = ChamadoService(session).atualizar_chamado(chamado_id, dados)
        if chamado is None:
            return jsonify({"erro": "Chamado não encontrado."}), 404
        return jsonify(chamado.to_dict()), 200
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400
    finally:
        session.close()


@chamado_bp.route("/chamados/<int:chamado_id>", methods=["DELETE"])
def deletar_chamado(chamado_id):
    session = get_session()
    try:
        sucesso = ChamadoService(session).deletar_chamado(chamado_id)
        if not sucesso:
            return jsonify({"erro": "Chamado não encontrado."}), 404
        return "", 204
    finally:
        session.close()


@chamado_bp.route("/chamados/<int:chamado_id>/iniciar", methods=["PATCH"])
def iniciar_chamado(chamado_id):
    session = get_session()
    try:
        chamado, erro = ChamadoService(session).iniciar_atendimento(chamado_id)
        if erro:
            status = 404 if "não encontrado" in erro else 409
            return jsonify({"erro": erro}), status
        return jsonify(chamado.to_dict()), 200
    finally:
        session.close()


@chamado_bp.route("/chamados/<int:chamado_id>/encerrar", methods=["PATCH"])
def encerrar_chamado(chamado_id):
    session = get_session()
    try:
        chamado, erro = ChamadoService(session).encerrar_chamado(chamado_id)
        if erro:
            status = 404 if "não encontrado" in erro else 409
            return jsonify({"erro": erro}), status
        return jsonify(chamado.to_dict()), 200
    finally:
        session.close()


@chamado_bp.route("/estatisticas", methods=["GET"])
def estatisticas():
    session = get_session()
    try:
        return jsonify(ChamadoService(session).obter_estatisticas()), 200
    finally:
        session.close()
