# PIP INSTALL FLASK 
# 201 - CRIADO 
# 200 - DEU CERTO 
# 404- DEU ERRADO 
# 500 - SEM CONEXÃO 

from flask import Flask, request, make_response, jsonify 

# IMPORTAÇÃO DA BASE DE DADOS 
from bd import Carros 

# ESSE MÓDULO DO FLASK VAI SUBIR A NOSSA API LOCALMENTE 
# VAMOS INSTANCIAR O MODULO FLASK NA NOSSA VARIAVEL APP 
app = Flask('carros')

# METODO 1 - VISUALIZAÇÃO DE DADOS (GET)
# 1- O QUE ESSE MOTODO VAI FAZER?
# 2- ONDE ELE VAI FAZER?

@app.route('/carrinho', methods= ['GET'])
def get_carros():
    return Carros

# METODO 1 PARTE 2 - VISUALIZAÇÃO DE DADOS POR ID (GET)

@app.route('/carrinho/<int:id_pam>', methods=['GET'])
def get_carros_id(id_pam):
    for carro in Carros:
        if carro.get('id') == id_pam:
            return jsonify(carro)



# METODO 2- CRIAR NOVOS REGISTROS (POST)
# VERIFICAR OS DADOS QUE ESTÃO PASSADOS NA REQUISIÇÃO E ARMAZENAR NA NOSSA BASE

@app.route('/carrinho', methods=['POST'])
def criar_carro():
    carro = request.json
    Carros.append(carro)
    return make_response(
        jsonify(
            recadinho = 'Carro cadastrado com sucesso!',
            carrinho = carro
        )
    )

# METODO 3 - DELETAR REGISTROS (DELETE)

@app.route('/carrinho/<int:id>', methods=['DELETE'])
def excluir_carro(id):
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id:
            del Carros[indice]
            return jsonify (
                {'mensagem': "Carro excluido"}
            )


# METODO 4 - EDITAR REGISTROS

@app.route('/carrinho/<int:id>', methods=['PUT'])
def editar_carro(id):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(Carros): 
        if carro.get('id') == id:
            Carros[indice].update(carro_alterado)
            return jsonify(
                Carros[indice]
                )

app.run(port=5000, host='localhost', debug=True)