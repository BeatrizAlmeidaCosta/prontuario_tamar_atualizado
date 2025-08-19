from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Banco de dados SQLite local (não precisa instalar nada)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///prontuario_tamar.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Prontuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100))
    especie = db.Column(db.String(50))
    sexo = db.Column(db.String(10))
    data_entrada = db.Column(db.String(20))
    origem = db.Column(db.String(100))
    nascimento = db.Column(db.String(50))
    microchip = db.Column(db.String(50))
    anilhas = db.Column(db.String(50))
    observacoes = db.Column(db.Text)

    dt_entrada = db.Column(db.String(20))
    hr_entrada = db.Column(db.String(10))
    tt_tamar = db.Column(db.String(30))
    recinto = db.Column(db.String(30))
    procedencia = db.Column(db.String(100))
    forma = db.Column(db.String(50))
    esp_entrada = db.Column(db.String(50))

    ccc = db.Column(db.Float)
    lcc = db.Column(db.Float)
    ct = db.Column(db.Float)
    peso = db.Column(db.Float)
    marcas_encontradas = db.Column(db.String(100))
    marcas_colocadas = db.Column(db.String(100))
    historico = db.Column(db.Text)
    anamnese = db.Column(db.Text)

    ref_pupilar = db.Column(db.String(10))
    ref_palpebral = db.Column(db.String(10))
    ref_corneal = db.Column(db.String(10))
    ref_doloroso = db.Column(db.String(10))
    hidratacao = db.Column(db.String(30))
    mucosas = db.Column(db.String(30))

    hematocrito = db.Column(db.Float)
    ppt = db.Column(db.Float)
    glicemia = db.Column(db.Float)
    fc = db.Column(db.Float)
    fr = db.Column(db.Float)
    suspeita = db.Column(db.String(100))
    proced_medicos = db.Column(db.Text)

    dt_saida = db.Column(db.String(20))
    hr_saida = db.Column(db.String(10))
    forma_saida = db.Column(db.String(20))
    tt_saida = db.Column(db.String(30))
    ccc_saida = db.Column(db.Float)
    lcc_saida = db.Column(db.Float)
    ct_saida = db.Column(db.Float)
    peso_saida = db.Column(db.Float)
    marc_encon_saida = db.Column(db.String(100))
    marc_coloc_saida = db.Column(db.String(100))
    praia = db.Column(db.String(100))

    pdf = db.Column(db.Text)
    procedimentos = db.Column(db.Text)
    parametros_agua = db.Column(db.Text)

    timestamp = db.Column(db.DateTime, default=datetime.utcnow)


@app.route("/api/prontuarios", methods=["POST"])
def adicionar():
    data = request.json
    p = Prontuario(
        nome=data.get("nome"),
        especie=data.get("especie"),
        sexo=data.get("sexo"),
        data_entrada=data.get("data_entrada"),
        origem=data.get("origem"),
        nascimento=data.get("nascimento"),
        microchip=data.get("microchip"),
        anilhas=data.get("anilhas"),
        observacoes=data.get("observacoes"),
        dt_entrada=data.get("dt_entrada"),
        hr_entrada=data.get("hr_entrada"),
        tt_tamar=data.get("tt_tamar"),
        recinto=data.get("recinto"),
        procedencia=data.get("procedencia"),
        forma=data.get("forma"),
        esp_entrada=data.get("esp_entrada"),
        ccc=data.get("ccc"),
        lcc=data.get("lcc"),
        ct=data.get("ct"),
        peso=data.get("peso"),
        marcas_encontradas=data.get("marcas_encontradas"),
        marcas_colocadas=data.get("marcas_colocadas"),
        historico=data.get("historico"),
        anamnese=data.get("anamnese"),
        ref_pupilar=data.get("ref_pupilar"),
        ref_palpebral=data.get("ref_palpebral"),
        ref_corneal=data.get("ref_corneal"),
        ref_doloroso=data.get("ref_doloroso"),
        hidratacao=data.get("hidratacao"),
        mucosas=data.get("mucosas"),
        hematocrito=data.get("hematocrito"),
        ppt=data.get("ppt"),
        glicemia=data.get("glicemia"),
        fc=data.get("fc"),
        fr=data.get("fr"),
        suspeita=data.get("suspeita"),
        proced_medicos=data.get("proced_medicos"),
        dt_saida=data.get("dt_saida"),
        hr_saida=data.get("hr_saida"),
        forma_saida=data.get("forma_saida"),
        tt_saida=data.get("tt_saida"),
        ccc_saida=data.get("ccc_saida"),
        lcc_saida=data.get("lcc_saida"),
        ct_saida=data.get("ct_saida"),
        peso_saida=data.get("peso_saida"),
        marc_encon_saida=data.get("marc_encon_saida"),
        marc_coloc_saida=data.get("marc_coloc_saida"),
        praia=data.get("praia"),
        pdf=data.get("pdf"),
        procedimentos=data.get("procedimentos"),
        parametros_agua=data.get("parametrosAgua")
    )
    db.session.add(p)
    db.session.commit()
    return jsonify({"msg": "Salvo com sucesso!"}), 201


@app.route("/api/prontuarios", methods=["GET"])
def listar():
    lista = Prontuario.query.order_by(Prontuario.timestamp.desc()).all()
    resultado = [p.__dict__ for p in lista]
    for r in resultado:
        r.pop("_sa_instance_state", None)
        if r.get("timestamp"):
            r["timestamp"] = r["timestamp"].isoformat()
    return jsonify(resultado)


@app.route("/api/prontuarios/<int:id>", methods=["DELETE"])
def excluir(id):
    prontuario = Prontuario.query.get(id)
    if not prontuario:
        return jsonify({"erro": "Prontuário não encontrado"}), 404
    db.session.delete(prontuario)
    db.session.commit()
    return jsonify({"msg": "Prontuário excluído com sucesso"})


if __name__ == "__main__":
    with app.app_context():
        db.create_all()  # cria o SQLite automaticamente
    # roda na rede local
    app.run(host='0.0.0.0', port=5000, debug=True)
