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
    BaixaTudo(**args_filtrados)
    # BaixaTudo(data['cpf_ou_cnpj'],)


    # 2) (Opcional) Validar assinatura se o provider enviar um header HMAC
    # signature = request.headers.get("X-Signature")
    # validar_signature(data, signature)

    # 3) Processar o evento
    # -- ex: if data["event"] == "order.created": ...

    # 4) Retornar resposta
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    # roda em 0.0.0.0 para ficar acessível externamente
    app.run(host="0.0.0.0", port=38451)
