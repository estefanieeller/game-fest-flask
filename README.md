# 🎮 Game Fest 2026

Aplicação Web dinâmica do projeto acadêmico/fictício de evento gamer **Game Fest 2026**, desenvolvida para o Trabalho 2 da disciplina de Desenvolvimento Web (curso de Sistemas de Informação — UFF), a partir da evolução do site estático apresentado no Trabalho 1.

## Preâmbulo

* **Nome do Grupo:** Game Fest 2026
* **Componentes:**
  * Sandy Fortes Cabral
  * Estéfani Nogueira Pedroza Eller
* **Divisão de Tarefas:**
  * **Sandy Fortes Cabral:** Criação e validação dos formulários com Flask-WTF (`forms.py`), adaptação das páginas do Trabalho 1 para templates com herança Jinja2 (`templates/`), integração de estilos e scripts (`static/`) e revisão da documentação (`README.md`).
  * **Estéfani Nogueira Pedroza Eller:** Arquitetura da aplicação Flask, desenvolvimento das rotas e configuração do sistema de logs para debug (`app.py`), modelagem e persistência do banco de dados SQLite com SQLAlchemy (`models.py`), configuração de variáveis de ambiente (`.env`), versionamento no GitHub e deploy no PythonAnywhere.
* **Aplicação em execução (PythonAnywhere):** [https://estefanieeller.pythonanywhere.com](https://estefanieeller.pythonanywhere.com)
* **Código-fonte (GitHub):** [https://github.com/estefanieeller/game-fest-flask](https://github.com/estefanieeller/game-fest-flask)

---

## Sobre o Projeto

O **Game Fest 2026** é um evento fictício voltado à comunidade gamer. Nesta segunda etapa, o site estático do Trabalho 1 foi transformado em uma aplicação Web completa com back-end em **Flask**, renderização dinâmica via **Jinja2**, formulários validados com **Flask-WTF**, persistência real em banco de dados **SQLite (SQLAlchemy)**, gerenciamento de variáveis de ambiente com **python-dotenv** e registro de eventos em arquivo de **log** para debug.

### Tecnologias Utilizadas
- Python 3
- Flask 3
- Jinja2
- Flask-SQLAlchemy (SQLite)
- Flask-WTF / WTForms (`email-validator`)
- python-dotenv
- Logging (biblioteca padrão do Python)
- HTML5, CSS3, JavaScript e Bootstrap 5

### Rotas da Aplicação (8 rotas)
- `/` — Página inicial, estatísticas em tempo real do banco e formulário de contato (`GET`, `POST`)
- `/programacao` — Cronograma de 3 dias com filtro dinâmico via query string (`GET`)
- `/atracoes` — Exibição dinâmica das atrações especiais do evento (`GET`)
- `/campeonatos` — Listagem de torneios do banco, formulário de inscrição e tabela de equipes inscritas (`GET`, `POST`)
- `/ingressos` — Passes disponíveis e formulário de reserva com cálculo de valor e código único (`GET`, `POST`)
- `/painel` — Painel de consulta de todos os dados persistidos no banco SQLite (`GET`)
- `/cancelar-reserva/<id>` — Cancelamento e remoção de uma reserva de passe (`POST`)
- `/cancelar-inscricao/<id>` — Remoção de uma inscrição em campeonato (`POST`)

---

## Organização da Aplicação

```text
game-fest-flask/
├── app.py                  # Aplicação principal (rotas, configurações, dotenv, seed do banco e logging)
├── models.py               # Definição dos 4 models SQLAlchemy do banco de dados
├── forms.py                # Definição dos 3 formulários Flask-WTF com validações e proteção CSRF
├── requirements.txt        # Lista de bibliotecas Python necessárias para executar o projeto
├── .env                    # Variáveis de ambiente locais/produção (ignorado no Git por segurança)
├── .env.example            # Modelo de configuração das variáveis de ambiente
├── .gitignore              # Regras de arquivos/pastas não versionados pelo Git
├── gamefest.db             # Banco de dados SQLite gerado automaticamente na execução (ignorado no Git)
├── README.md               # Documentação do projeto e guia do usuário
├── logs/
│   └── app.log             # Arquivo gerado em execução com registros de debug, avisos e auditoria
├── static/
│   ├── css/
│   │   └── style.css       # Folha de estilos neon/gamer migrada do Trabalho 1
│   └── js/
│       └── script.js       # Scripts de menu ativo, fechamento mobile e atalhos para os formulários
└── templates/
    ├── base.html           # Template base Jinja2 (navbar, alertas flash e rodapé compartilhados)
    ├── index.html          # Página inicial com contadores em tempo real e formulário de contato
    ├── programacao.html    # Cronograma dos 3 dias com botões de filtro dinâmico
    ├── atracoes.html       # Cards das atrações especiais renderizados via Jinja2
    ├── campeonatos.html    # Cards dos campeonatos do banco, formulário de inscrição e lista de equipes
    ├── ingressos.html      # Tabela de passes (Básico, VIP e Lenda) e formulário de reserva
    └── painel.html         # Painel administrativo para consultar e gerenciar registros do SQLite
```

### Descrição Detalhada dos Arquivos e Diretórios

* **`app.py`:** Ponto de entrada da aplicação. Carrega as variáveis do arquivo `.env` via `python-dotenv`, configura o SQLAlchemy e o sistema de logs (`logs/app.log`), inicializa automaticamente o banco SQLite com os 3 campeonatos padrão (*Valorant*, *EA FC 26* e *Street Fighter 6*) e implementa as 8 rotas do aplicativo.
* **`models.py`:** Define 4 modelos relacionais persistidos no SQLite:
  * `Campeonato`: armazena os torneios, categorias, premiações, imagens e limite de vagas.
  * `InscricaoCampeonato`: armazena as equipes/jogadores inscritos, relacionados a um `Campeonato` via chave estrangeira (`campeonato_id`).
  * `ReservaIngresso`: registra as reservas de passes, quantidade, valor total calculado e código único de acesso (`GF26-...`).
  * `MensagemContato`: grava as mensagens enviadas pelo formulário de contato.
* **`forms.py`:** Define 3 formulários com validação de campos obrigatórios, e-mail, tamanho mínimo/máximo, faixa numérica e proteção CSRF: `ContatoForm`, `InscricaoCampeonatoForm` e `ReservaIngressoForm`.
* **`static/`:** Concentra os arquivos estáticos servidos pelo Flask: `css/style.css` preserva a identidade visual dark/neon do Trabalho 1 e `js/script.js` destaca a rota ativa no menu, fecha o menu mobile após o clique e conecta os botões dos cards diretamente aos formulários de inscrição e reserva.
* **`templates/`:** Armazena os templates HTML renderizados pelo motor **Jinja2**. Todas as páginas herdam estrutura, navegação, mensagens `flash` e rodapé do arquivo `base.html`, evitando repetição de código.
* **`logs/`:** Diretório criado automaticamente pela aplicação para salvar o arquivo `app.log`, registrando eventos de níveis `DEBUG`, `INFO` e `WARNING` (acessos às rotas, falhas de validação, gravações e exclusões no banco).
* **`.env` / `.env.example` / `.gitignore`:** Mantêm configurações sensíveis (`SECRET_KEY` e `FLASK_DEBUG`) fora do código-fonte e impedem o envio de credenciais, ambiente virtual (`venv/`), banco local e logs ao repositório público.

---

## Guia do Usuário

1. **Página Inicial (`/`):**
   * Apresenta o evento, atalhos rápidos para ingressos e campeonatos e **contadores em tempo real** (Passes Reservados, Equipes Inscritas e Mensagens no QG) consultados diretamente do banco de dados.
   * Na seção **Inicie um Comunicador**, informe nome, e-mail, assunto e mensagem (mínimo de 10 caracteres) e clique em **ENVIAR MENSAGEM 📡**. Caso haja algum erro de preenchimento, o formulário exibe o aviso no campo correspondente; se estiver válido, salva no banco e mostra um alerta de confirmação no topo da página.

2. **Programação (`/programacao`):**
   * Mostra o cronograma completo dos 3 dias de evento (*Dia 1 - Start*, *Dia 2 - Battle* e *Dia 3 - Boss Fight*).
   * Utilize os botões acima dos cards para filtrar dinamicamente as atividades de um dia específico ou retornar a **Todos os Dias**.

3. **Atrações (`/atracoes`):**
   * Exibe as atrações paralelas do festival: *Concurso Cosplay Showdown*, *Meet & Greet com Pro Players*, *Área Retro & Indie* e *Loot Drops Exclusivos*.

4. **Campeonatos (`/campeonatos`):**
   * Lista os torneios oficiais (*Valorant*, *EA FC 26* e *Street Fighter 6*) com premiação e contagem dinâmica de vagas ocupadas.
   * Clique em **Inscrever-se →** em qualquer jogo para rolar automaticamente até o formulário com aquele campeonato selecionado. Preencha o nome da equipe/nickname, capitão e e-mail e clique em **CONFIRMAR INSCRIÇÃO ⚔️**.
   * A equipe passa a aparecer imediatamente na tabela **Equipes Inscritas** ao lado do formulário.

5. **Ingressos (`/ingressos`):**
   * Apresenta as classes de passe (**Básico — R\$ 100/dia**, **VIP — R\$ 250/dia** e **Lenda — R\$ 500/3 dias**) e seus benefícios.
   * Clique no botão do passe escolhido para selecioná-lo automaticamente no formulário **Finalizar Reserva de Passe**, preencha nome completo, e-mail e quantidade (1 a 10 passes) e clique em **GARANTIR MEU PASSE 🎟️**.
   * O sistema calcula o valor total e exibe um alerta com o código único da reserva (ex.: `GF26-A1B2C3`).

6. **Painel DB (`/painel`):**
   * Acessível pelo link **Painel DB** na barra de navegação. Lista todas as reservas de passes, inscrições em campeonatos e mensagens de contato salvas no banco SQLite.
   * Permite clicar em **Cancelar** (reservas) ou **Remover** (inscrições) para excluir registros diretamente do banco de dados.

---

## Como Executar Localmente

```bash
git clone [https://github.com/estefanieeller/game-fest-flask.git](https://github.com/estefanieeller/game-fest-flask.git)
cd game-fest-flask
python3 -m venv venv
source venv/bin/activate   # No Windows: .\venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env
python3 app.py
```

Após iniciar o servidor, acesse `http://127.0.0.1:5000` no navegador.
