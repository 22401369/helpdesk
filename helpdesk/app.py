from flask import Flask, jsonify

from database import init_db
from controllers.usuario_controller import usuario_bp
from controllers.chamado_controller import chamado_bp

app = Flask(__name__)
init_db()

app.register_blueprint(usuario_bp)
app.register_blueprint(chamado_bp)


@app.errorhandler(404)
def nao_encontrado(_erro):
    return jsonify({"erro": "Recurso não encontrado."}), 404


if __name__ == "__main__":
    app.run(debug=True, port=5000)
