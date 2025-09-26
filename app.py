from flask import Flask
from flasgger import Swagger
from flask_cors import CORS
from routes.api import api_bp

app = Flask(__name__)

# Ativa o CORS para fazer com que o front faça chamadas API
CORS(app)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "SimpleCheck API",
        "description": "Documentação da API do SimpleCheck (gerenciador de tarefas).",
        "version": "1.0.0"
    },
    "basePath": "/api",
}

# Ativa o Swagger (documentação em /apidocs)
swagger = Swagger(app, template=swagger_template)

app.register_blueprint(api_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True)