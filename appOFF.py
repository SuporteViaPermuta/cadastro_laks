from flask import Flask, request, jsonify
from BaixaTudo import BaixaTudo
from inspect import signature

app = Flask(__name__)

@app.route("/webhook", methods=["POST"])
def webhook():
    # 1) Ler payload JSON
    data = request.get_json()
    # print("Recebido:", data)

    valid_keys = signature(BaixaTudo).parameters.keys()
    args_filtrados = {k: v for k, v in data.items() if k in valid_keys}

    # Chamando a função
    resultado = BaixaTudo(**args_filtrados)

    # Propaga o resultado real do cadastro. O site LAKS retorna um toast que é a
    # única fonte confiável de sucesso/erro; BaixaTudo devolve {"sucesso", "mensagem"}.
    if isinstance(resultado, dict) and resultado.get("sucesso"):
        return jsonify({"status": "ok", "mensagem": resultado.get("mensagem")}), 200

    mensagem = resultado.get("mensagem") if isinstance(resultado, dict) else "Falha ao cadastrar (sem mensagem do site)."
    return jsonify({"status": "erro", "mensagem": mensagem}), 422

if __name__ == "__main__":
    # roda em 0.0.0.0 para ficar acessível externamente
    app.run(host="0.0.0.0", port=38451)
