# importar biblioteca
from flask import Flask, jsonify, render_template
# importe para documentacao
from flask_pydantic_spec import FlaskPydanticSpec
import datetime
from datetime import datetime
from dateutil.relativedelta import relativedelta

# [flask routes] para listar rotas da api

# criar variavel para receber a classe Flask
app = Flask(__name__)

#   documentacao OpenAPI
spec = FlaskPydanticSpec('flask', title='First API - SENAI', version='1.0.0')
spec.register(app)


@app.route('/')
def home():
    return 'API de validade'

@app.route('/validade/<quantidade>/<unidade>')
def validade(quantidade, unidade):
    quantidade = int(quantidade)
    data_hoje = datetime.today()
    data_vencimento = data_hoje
    if unidade == "days":
        data_vencimento = data_hoje + relativedelta(days=quantidade)
    elif unidade == "weeks":
        data_vencimento = data_hoje + relativedelta(weeks=quantidade)
    elif unidade == "months":
        data_vencimento = data_hoje + relativedelta(months=quantidade)
    elif unidade == "years":
        data_vencimento = data_hoje + relativedelta(years=quantidade)


    return jsonify({
        "data_cadastro": data_hoje.strftime("%d/%m/%Y"),
        "prazo_validade": f"{quantidade} {unidade}",
        "data_vencimento": data_vencimento.strftime("%d/%m/%Y"),
                   })


# iniciar servidor
if __name__ == '__main__':
    app.run(debug=True)