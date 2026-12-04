from flask_wtf import FlaskForm
from wtforms import StringField, SelectField, IntegerField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Email, Length, NumberRange


class ContatoForm(FlaskForm):
    nome = StringField(
        "Player Name (Seu Nome)",
        validators=[
            DataRequired(message="Informe seu nome."),
            Length(min=2, max=100, message="O nome deve ter entre 2 e 100 caracteres."),
        ],
    )
    email = StringField(
        "Email de Contato",
        validators=[
            DataRequired(message="Informe seu e-mail."),
            Email(message="Digite um endereço de e-mail válido."),
        ],
    )
    assunto = SelectField(
        "Quest (Assunto)",
        choices=[
            ("", "Selecione um tópico..."),
            ("ingressos", "Dúvida sobre Ingressos"),
            ("campeonatos", "Inscrição em Campeonatos"),
            ("imprensa", "Credenciamento de Imprensa/Criador"),
            ("outros", "Outros"),
        ],
        validators=[DataRequired(message="Selecione um assunto.")],
    )
    mensagem = TextAreaField(
        "Mensagem",
        validators=[
            DataRequired(message="Escreva sua mensagem."),
            Length(min=10, max=1000, message="A mensagem deve ter pelo menos 10 caracteres."),
        ],
    )
    submit = SubmitField("ENVIAR MENSAGEM 📡")


class InscricaoCampeonatoForm(FlaskForm):
    nome_equipe = StringField(
        "Nome da Equipe ou Nickname",
        validators=[
            DataRequired(message="Informe o nome da equipe ou jogador."),
            Length(min=2, max=100, message="Use entre 2 e 100 caracteres."),
        ],
    )
    capitao = StringField(
        "Nome do Capitão / Player",
        validators=[
            DataRequired(message="Informe o nome do responsável."),
            Length(min=2, max=100, message="Use entre 2 e 100 caracteres."),
        ],
    )
    email = StringField(
        "E-mail de Contato",
        validators=[
            DataRequired(message="Informe um e-mail."),
            Email(message="Digite um e-mail válido."),
        ],
    )
    campeonato_id = SelectField(
        "Selecione o Campeonato",
        coerce=int,
        validators=[DataRequired(message="Escolha um campeonato.")],
    )
    submit = SubmitField("CONFIRMAR INSCRIÇÃO ⚔️")


class ReservaIngressoForm(FlaskForm):
    nome_completo = StringField(
        "Nome Completo",
        validators=[
            DataRequired(message="Informe seu nome completo."),
            Length(min=3, max=120, message="Use entre 3 e 120 caracteres."),
        ],
    )
    email = StringField(
        "E-mail para envio do passe",
        validators=[
            DataRequired(message="Informe seu e-mail."),
            Email(message="Digite um e-mail válido."),
        ],
    )
    tipo_ingresso = SelectField(
        "Classe do Passe",
        choices=[
            ("Basico", "Passe Básico — R$ 100,00 /dia"),
            ("VIP", "Passe VIP — R$ 250,00 /dia"),
            ("Lenda", "Passe Lenda — R$ 500,00 /3 dias"),
        ],
        validators=[DataRequired(message="Escolha uma classe de passe.")],
    )
    quantidade = IntegerField(
        "Quantidade de Passes",
        default=1,
        validators=[
            DataRequired(message="Informe a quantidade."),
            NumberRange(min=1, max=10, message="Escolha entre 1 e 10 passes por reserva."),
        ],
    )
    submit = SubmitField("GARANTIR MEU PASSE 🎟️")