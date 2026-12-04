import logging
import os
import secrets
from flask import Flask, render_template, redirect, url_for, flash, request
from dotenv import load_dotenv
from models import db, Campeonato, InscricaoCampeonato, ReservaIngresso, MensagemContato
from forms import ContatoForm, InscricaoCampeonatoForm, ReservaIngressoForm

# Caminho absoluto da pasta do projeto (evita problemas no PythonAnywhere)
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

# Carrega variáveis do arquivo .env
load_dotenv(os.path.join(BASE_DIR, ".env"))

app = Flask(__name__)

# Configurações do Flask e do SQLAlchemy
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "chave-padrao-desenvolvimento")
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///" + os.path.join(BASE_DIR, "gamefest.db")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# ==========================================================
# CONFIGURAÇÃO DE LOGS PARA DEBUG (Requisito obrigatório)
# ==========================================================
LOG_DIR = os.path.join(BASE_DIR, "logs")
os.makedirs(LOG_DIR, exist_ok=True)
LOG_FILE = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger("GameFest2026")

# Inicializa o SQLAlchemy
db.init_app(app)

# Preços exatos do Trabalho 1
PRECOS_PASSES = {
    "Basico": 100.00,
    "VIP": 250.00,
    "Lenda": 500.00,
}

NOMES_PASSES = {
    "Basico": "Passe Básico",
    "VIP": "Passe VIP",
    "Lenda": "Passe Lenda",
}

# Dados do cronograma (mantidos do Trabalho 1, agora filtráveis por dia)
CRONOGRAMA = [
    {
        "dia": "1",
        "titulo": "DIA 1 - START",
        "data": "10 de Novembro, 2026",
        "cor_barra": "bg-cyan",
        "cor_texto": "text-neonCyan",
        "atividades": [
            "10:00 - Cerimônia de Abertura",
            "13:00 - Palestra: O Futuro dos Gráficos",
            "16:00 - Fase de Grupos: EA FC 26",
            "20:00 - Showmatch de Influenciadores",
        ],
    },
    {
        "dia": "2",
        "titulo": "DIA 2 - BATTLE",
        "data": "11 de Novembro, 2026",
        "cor_barra": "bg-purple",
        "cor_texto": "text-neonPurple",
        "atividades": [
            "11:00 - Seletivas de Street Fighter 6",
            "14:00 - Painel: Mulheres nos Games",
            "17:00 - Semifinais: Valorant",
            "21:00 - Festa Neon Exclusiva VIP",
        ],
    },
    {
        "dia": "3",
        "titulo": "DIA 3 - BOSS FIGHT",
        "data": "12 de Novembro, 2026",
        "cor_barra": "bg-pink",
        "cor_texto": "text-neonPink",
        "atividades": [
            "12:00 - Finais de EA FC & SF6",
            "15:00 - Concurso Maior Cosplay",
            "18:00 - Grande Final: Valorant",
            "21:30 - Premiação e Encerramento",
        ],
    },
]

# Dados das atrações (mantidos do Trabalho 1)
ATRACOES = [
    {
        "icone": "🦸‍♀️",
        "titulo": "Concurso Cosplay Showdown",
        "descricao": "Traga seu melhor personagem à vida! Desfile no palco principal com jurados internacionais e prêmios épicos para as melhores caracterizações.",
        "borda": "border-cyan",
        "icone_cor": "cyan-icon",
    },
    {
        "icone": "🤝",
        "titulo": "Meet & Greet com Pro Players",
        "descricao": "Conheça de perto os maiores nomes do cenário competitivo, pegue autógrafos, tire fotos e bata um papo com seus ídolos.",
        "borda": "border-purple",
        "icone_cor": "purple-icon",
    },
    {
        "icone": "🕹️",
        "titulo": "Área Retro & Indie",
        "descricao": "Uma viagem no tempo com fliperamas clássicos liberados (free play) e uma vitrine com jogos independentes de desenvolvedores promissores.",
        "borda": "border-pink",
        "icone_cor": "pink-icon",
    },
    {
        "icone": "🎁",
        "titulo": "Loot Drops Exclusivos",
        "descricao": "Durante todo o evento, sorteios surpresas acontecerão nos painéis, presenteando o público com periféricos gamers, skins e colecionáveis.",
        "borda": "border-yellow",
        "icone_cor": "yellow-icon",
    },
]


def inicializar_banco():
    """Cria as tabelas e insere os 3 campeonatos do Trabalho 1 caso o banco esteja vazio."""
    db.create_all()
    if Campeonato.query.count() == 0:
        iniciais = [
            Campeonato(
                ancora="valorant",
                titulo="Copa Radiante",
                destaque="Valorant",
                jogo="Valorant",
                categoria="FPS Tático",
                descricao="Premiação de R$ 50.000,00. Forme sua equipe de 5 jogadores e domine o mapa nas seletivas abertas.",
                premiacao="🏆 R$ 50k Pool",
                cor="pink",
                imagem_url="https://placehold.co/600x400/121212/ff007c?text=VALORANT&font=Oswald",
                vagas=16,
            ),
            Campeonato(
                ancora="eafc",
                titulo="Rei dos Gramados",
                destaque="EA FC",
                jogo="EA FC 26",
                categoria="Esportes",
                descricao="Mostre suas habilidades nos gramados virtuais em combates X1 e leve o grande troféu e prêmios da Game Fest.",
                premiacao="🏆 R$ 15k Pool",
                cor="cyan",
                imagem_url="https://placehold.co/600x400/121212/00f3ff?text=EA+FC+26&font=Oswald",
                vagas=32,
            ),
            Campeonato(
                ancora="sf6",
                titulo="Arena Kombat",
                destaque="SF6",
                jogo="Street Fighter 6",
                categoria="Luta Arcade",
                descricao="Combates 1v1 intensos com controles arcade e painéis. Inscrições abertas para todos os níveis de lutadores.",
                premiacao="🏆 R$ 20k Pool",
                cor="purple",
                imagem_url="https://placehold.co/600x400/121212/bc13fe?text=STREET+FIGHTER+6&font=Oswald",
                vagas=32,
            ),
        ]
        db.session.add_all(iniciais)
        db.session.commit()
        logger.info("Banco SQLite inicializado com %d campeonatos padrão.", len(iniciais))


# Garante criação automática do banco também no servidor WSGI (PythonAnywhere)
with app.app_context():
    inicializar_banco()


# ==========================================================
# ROTAS DA APLICAÇÃO (8 rotas)
# ==========================================================

# ROTA 1: Página Inicial + Formulário de Contato (GET e POST)
@app.route("/", methods=["GET", "POST"])
def index():
    form = ContatoForm()

    if form.validate_on_submit():
        nova_msg = MensagemContato(
            nome=form.nome.data.strip(),
            email=form.email.data.strip(),
            assunto=form.assunto.data,
            mensagem=form.mensagem.data.strip(),
        )
        db.session.add(nova_msg)
        db.session.commit()
        logger.info(
            "Nova mensagem de contato salva: nome='%s', assunto='%s'",
            nova_msg.nome,
            nova_msg.assunto,
        )
        flash(
            "✅ Missão Concluída! Sua mensagem foi salva no nosso QG com sucesso. Aguarde nosso retorno!",
            "success",
        )
        return redirect(url_for("index", _anchor="contato"))
    elif request.method == "POST":
        logger.warning("Falha na validação do formulário de contato: %s", form.errors)

    logger.debug("Acesso à rota / (index)")
    total_equipes = InscricaoCampeonato.query.count()
    total_passes = db.session.query(
        db.func.coalesce(db.func.sum(ReservaIngresso.quantidade), 0)
    ).scalar()
    total_mensagens = MensagemContato.query.count()

    return render_template(
        "index.html",
        form=form,
        total_equipes=total_equipes,
        total_passes=total_passes,
        total_mensagens=total_mensagens,
    )


# ROTA 2: Programação (com filtro dinâmico ?dia=1, ?dia=2, ?dia=3)
@app.route("/programacao")
def programacao():
    dia_filtro = request.args.get("dia", "todos")
    logger.debug("Acesso à rota /programacao (filtro dia=%s)", dia_filtro)

    if dia_filtro in ("1", "2", "3"):
        dias_exibidos = [d for d in CRONOGRAMA if d["dia"] == dia_filtro]
    else:
        dias_exibidos = CRONOGRAMA

    return render_template("programacao.html", dias=dias_exibidos, dia_filtro=dia_filtro)


# ROTA 3: Atrações Especiais
@app.route("/atracoes")
def atracoes():
    logger.debug("Acesso à rota /atracoes")
    return render_template("atracoes.html", atracoes=ATRACOES)


# ROTA 4: Campeonatos + Formulário de Inscrição (GET e POST)
@app.route("/campeonatos", methods=["GET", "POST"])
def campeonatos():
    lista_campeonatos = Campeonato.query.all()
    form = InscricaoCampeonatoForm()
    form.campeonato_id.choices = [(c.id, f"{c.jogo} — {c.titulo}") for c in lista_campeonatos]

    if form.validate_on_submit():
        nova_inscricao = InscricaoCampeonato(
            nome_equipe=form.nome_equipe.data.strip(),
            capitao=form.capitao.data.strip(),
            email=form.email.data.strip(),
            campeonato_id=form.campeonato_id.data,
        )
        db.session.add(nova_inscricao)
        db.session.commit()
        logger.info(
            "Nova inscrição em campeonato: equipe='%s', campeonato_id=%d",
            nova_inscricao.nome_equipe,
            nova_inscricao.campeonato_id,
        )
        flash(
            f"⚔️ Equipe '{nova_inscricao.nome_equipe}' inscrita com sucesso no campeonato!",
            "success",
        )
        return redirect(url_for("campeonatos", _anchor="inscricoes"))
    elif request.method == "POST":
        logger.warning("Erro de validação no formulário de campeonato: %s", form.errors)

    logger.debug("Acesso à rota /campeonatos")
    inscricoes = InscricaoCampeonato.query.order_by(InscricaoCampeonato.data_inscricao.desc()).all()
    return render_template(
        "campeonatos.html",
        campeonatos=lista_campeonatos,
        form=form,
        inscricoes=inscricoes,
    )


# ROTA 5: Ingressos + Formulário de Reserva (GET e POST)
@app.route("/ingressos", methods=["GET", "POST"])
def ingressos():
    form = ReservaIngressoForm()

    if form.validate_on_submit():
        tipo = form.tipo_ingresso.data
        qtd = form.quantidade.data
        valor_total = PRECOS_PASSES.get(tipo, 100.00) * qtd
        codigo = "GF26-" + secrets.token_hex(3).upper()

        nova_reserva = ReservaIngresso(
            nome_completo=form.nome_completo.data.strip(),
            email=form.email.data.strip(),
            tipo_ingresso=NOMES_PASSES.get(tipo, tipo),
            quantidade=qtd,
            valor_total=valor_total,
            codigo_ingresso=codigo,
        )
        db.session.add(nova_reserva)
        db.session.commit()
        logger.info(
            "Reserva de passe criada: codigo=%s, tipo=%s, qtd=%d, total=R$%.2f",
            codigo,
            nova_reserva.tipo_ingresso,
            qtd,
            valor_total,
        )
        flash(
            f"🎟️ Reserva confirmada! Seu código de acesso é {codigo} ({qtd}x {nova_reserva.tipo_ingresso} — Total: R$ {valor_total:.2f}).",
            "success",
        )
        return redirect(url_for("ingressos", _anchor="form-reserva"))
    elif request.method == "POST":
        logger.warning("Erro de validação no formulário de ingresso: %s", form.errors)

    logger.debug("Acesso à rota /ingressos")
    return render_template("ingressos.html", form=form)


# ROTA 6: Painel de Persistência (visualiza tudo que foi gravado no SQLite)
@app.route("/painel")
def painel():
    logger.debug("Acesso à rota /painel")
    reservas = ReservaIngresso.query.order_by(ReservaIngresso.data_reserva.desc()).all()
    inscricoes = InscricaoCampeonato.query.order_by(InscricaoCampeonato.data_inscricao.desc()).all()
    mensagens = MensagemContato.query.order_by(MensagemContato.data_envio.desc()).all()
    return render_template(
        "painel.html",
        reservas=reservas,
        inscricoes=inscricoes,
        mensagens=mensagens,
    )


# ROTA 7: Cancelar/excluir uma reserva de ingresso
@app.route("/cancelar-reserva/<int:reserva_id>", methods=["POST"])
def cancelar_reserva(reserva_id):
    reserva = db.get_or_404(ReservaIngresso, reserva_id)
    codigo = reserva.codigo_ingresso
    db.session.delete(reserva)
    db.session.commit()
    logger.info("Reserva excluída do banco: codigo=%s (id=%d)", codigo, reserva_id)
    flash(f"Reserva {codigo} cancelada e removida do banco de dados.", "warning")
    return redirect(url_for("painel"))


# ROTA 8: Cancelar/excluir uma inscrição em campeonato
@app.route("/cancelar-inscricao/<int:inscricao_id>", methods=["POST"])
def cancelar_inscricao(inscricao_id):
    inscricao = db.get_or_404(InscricaoCampeonato, inscricao_id)
    nome = inscricao.nome_equipe
    db.session.delete(inscricao)
    db.session.commit()
    logger.info("Inscrição de equipe excluída do banco: equipe='%s' (id=%d)", nome, inscricao_id)
    flash(f"Inscrição da equipe '{nome}' removida do banco de dados.", "warning")
    return redirect(url_for("painel"))


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "False").lower() == "true"
    logger.info("Iniciando aplicação Flask Game Fest 2026 (debug=%s)", debug_mode)
    app.run(debug=debug_mode)