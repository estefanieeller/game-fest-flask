from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Campeonato(db.Model):
    __tablename__ = "campeonatos"

    id = db.Column(db.Integer, primary_key=True)
    ancora = db.Column(db.String(30), unique=True, nullable=False)
    titulo = db.Column(db.String(100), nullable=False)
    destaque = db.Column(db.String(50), nullable=False)
    jogo = db.Column(db.String(80), nullable=False)
    categoria = db.Column(db.String(50), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    premiacao = db.Column(db.String(50), nullable=False)
    cor = db.Column(db.String(20), nullable=False)  # pink, cyan ou purple
    imagem_url = db.Column(db.String(255), nullable=False)
    vagas = db.Column(db.Integer, default=16)

    # Relacionamento 1-para-N: um campeonato possui várias inscrições
    inscricoes = db.relationship("InscricaoCampeonato", backref="campeonato", lazy=True)

    def __repr__(self):
        return f"<Campeonato {self.jogo}>"


class InscricaoCampeonato(db.Model):
    __tablename__ = "inscricoes_campeonato"

    id = db.Column(db.Integer, primary_key=True)
    nome_equipe = db.Column(db.String(100), nullable=False)
    capitao = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    campeonato_id = db.Column(db.Integer, db.ForeignKey("campeonatos.id"), nullable=False)
    data_inscricao = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"<InscricaoCampeonato {self.nome_equipe}>"


class ReservaIngresso(db.Model):
    __tablename__ = "reservas_ingresso"

    id = db.Column(db.Integer, primary_key=True)
    nome_completo = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    tipo_ingresso = db.Column(db.String(30), nullable=False)  # Basico, VIP ou Lenda
    quantidade = db.Column(db.Integer, nullable=False, default=1)
    valor_total = db.Column(db.Float, nullable=False)
    codigo_ingresso = db.Column(db.String(20), unique=True, nullable=False)
    data_reserva = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"<ReservaIngresso {self.codigo_ingresso}>"


class MensagemContato(db.Model):
    __tablename__ = "mensagens_contato"

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    assunto = db.Column(db.String(80), nullable=False)
    mensagem = db.Column(db.Text, nullable=False)
    data_envio = db.Column(db.DateTime, default=datetime.now)

    def __repr__(self):
        return f"<MensagemContato {self.nome} - {self.assunto}>"