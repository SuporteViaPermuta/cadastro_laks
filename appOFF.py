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
    try:
        resultado = BaixaTudo(**args_filtrados)
    except Exception as e:  # falha fora do formulário (abrir o Chrome, login, site fora do ar)
        detalhe = (str(e).strip().splitlines() or [""])[0].replace("Message:", "").strip() or type(e).__name__
        print(f"[webhook] quebrou antes do formulário: {detalhe!r}", flush=True)
        return jsonify({"status": "erro", "quebrou": True, "etapa": "entrar na LAKS", "mensagem": f"O robô não conseguiu entrar na LAKS: {detalhe}"}), 500

    # Propaga o resultado real do cadastro. O site LAKS retorna um toast que é a
    # única fonte confiável de sucesso/erro; BaixaTudo devolve {"sucesso", "mensagem"}.
    if isinstance(resultado, dict) and resultado.get("sucesso"):
        resposta = {"status": "ok", "mensagem": resultado.get("mensagem")}
        if "campos" in resultado:  # modo simulação (salvar=false no body)
            resposta["campos"] = resultado["campos"]
        return jsonify(resposta), 200

    mensagem = resultado.get("mensagem") if isinstance(resultado, dict) else "Falha ao cadastrar (sem mensagem do site)."
    resposta = {"status": "erro", "mensagem": mensagem}
    if isinstance(resultado, dict):
        resposta["quebrou"] = bool(resultado.get("quebrou"))
        resposta["etapa"] = resultado.get("etapa")
        resposta["campos_invalidos"] = resultado.get("campos_invalidos") or []
    # 422 = a LAKS recusou (aviso dela na mensagem);  500 = o robô parou no meio (mensagem diz onde)
    return jsonify(resposta), (500 if resposta.get("quebrou") else 422)

if __name__ == "__main__":
    # roda em 0.0.0.0 para ficar acessível externamente
    app.run(host="0.0.0.0", port=38451)
