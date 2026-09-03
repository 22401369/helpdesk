from flask import Blueprint, request, jsonify

from database import get_session
from services.usuario_service import UsuarioService

usuario_bp = Blueprint("usuario_bp", __name__)


@usuario_bp.route("/usuarios", methods=["GET"])
def listar_usuarios():
    session = get_session()
    try:
        usuarios = UsuarioService(session).listar_usuarios()
        return jsonify([u.to_dict() for u in usuarios]), 200
    finally:
        session.close()


@usuario_bp.route("/usuarios", methods=["POST"])
def criar_usuario():
    session = get_session()
    try:
        dados = request.get_json(silent=True) or {}
        usuario = UsuarioService(session).criar_usuario(dados)
        return jsonify(usuario.to_dict()), 201
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400
    finally:
        session.close()


@usuario_bp.route("/usuarios/<int:usuario_id>", methods=["PUT"])
def atualizar_usuario(usuario_id):
    session = get_session()
    try:
        dados = request.get_json(silent=True) or {}
        usuario = UsuarioService(session).atualizar_usuario(usuario_id, dados)
        if usuario is None:
            return jsonify({"erro": "Usuário não encontrado."}), 404
        return jsonify(usuario.to_dict()), 200
    except ValueError as erro:
        return jsonify({"erro": str(erro)}), 400
    finally:
        session.close()


@usuario_bp.route("/usuarios/<int:usuario_id>", methods=["DELETE"])
def deletar_usuario(usuario_id):
    session = get_session()
    try:
        sucesso, erro = UsuarioService(session).deletar_usuario(usuario_id)
        if erro:
            status = 404 if "não encontrado" in erro else 409
            return jsonify({"erro": erro}), status
        return "", 204
    finally:
        session.close()


@usuario_bp.route("/usuarios/<int:usuario_id>/chamados", methods=["GET"])
def listar_chamados_do_usuario(usuario_id):
    from services.chamado_service import ChamadoService

    session = get_session()
    try:
        usuario_service = UsuarioService(session)
        if not usuario_service.buscar_usuario(usuario_id):
            return jsonify({"erro": "Usuário não encontrado."}), 404

        chamados = ChamadoService(session).listar_chamados_do_usuario(usuario_id)
        return jsonify([c.to_dict() for c in chamados]), 200
    finally:
        session.close()
