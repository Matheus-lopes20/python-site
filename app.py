
from flask import Flask, request, redirect, url_for, make_response

app = Flask(__name__)

# Basic HTML builder to keep everything in Python
def page(title, body):
    html = f"""
    <!doctype html>
    <html lang="pt-BR">
    <head>
        <meta charset="utf-8">
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>{title}</title>
        <style>
            :root {{ font-family: system-ui, -apple-system, Segoe UI, Roboto, Ubuntu, Cantarell, "Helvetica Neue", Arial; }}
            body {{ margin: 0; background: #0f172a; color: #e2e8f0; }}
            header {{ padding: 24px; background: #111827; position: sticky; top: 0; }}
            a {{ color: #93c5fd; text-decoration: none; }}
            a:hover {{ text-decoration: underline; }}
            .container {{ max-width: 960px; margin: 0 auto; padding: 24px; }}
            .card {{ background: #111827; border: 1px solid #1f2937; border-radius: 16px; padding: 20px; box-shadow: 0 10px 20px rgba(0,0,0,.25); }}
            .grid {{ display: grid; gap: 16px; }}
            .grid-2 {{ grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); }}
            input, textarea {{ width: 100%; padding: 12px 14px; border-radius: 12px; border: 1px solid #374151; background: #0b1022; color: #e5e7eb; }}
            button {{ padding: 10px 16px; border-radius: 12px; border: 0; background: #2563eb; color: white; cursor: pointer; }}
            button:hover {{ filter: brightness(1.1); }}
            nav a {{ margin-right: 16px; }}
            footer {{ padding: 24px; text-align: center; opacity: .7; }}
            .badge {{ display: inline-block; padding: 4px 10px; background: #1d4ed8; border-radius: 999px; font-size: 12px; }}
            .list li {{ margin: 8px 0; }}
        </style>
    </head>
    <body>
        <header>
            <div class="container">
                <nav>
                    <a href="/">Início</a>
                    <a href="/sobre">Sobre</a>
                    <a href="/contato">Contato</a>
                    <a href="/anotacoes">Anotações</a>
                </nav>
            </div>
        </header>
        <main class="container">
            {body}
        </main>
        <footer>Feito 100% em Python com Flask • <span class="badge">sem arquivos HTML</span></footer>
    </body>
    </html>
    """
    return html

# Fake "database" em memória
NOTES = []

@app.get("/")
def home():
    items = "".join(f"<li>• {n}</li>" for n in NOTES) or "<li>Nenhuma anotação ainda.</li>"
    body = f"""
    <section class="grid grid-2">
        <div class="card">
            <h1>Bem-vindo 👋</h1>
            <p>Este site foi construído só com <strong>código Python</strong>, gerando todo o HTML via strings.</p>
            <p>Tecnologias: Flask + Python 3.x</p>
            <p><a href="/anotacoes">Crie uma anotação</a> e veja tudo atualizar sem recarregar arquivos estáticos.</p>
        </div>
        <div class="card">
            <h2>Anotações recentes</h2>
            <ul class="list">{items}</ul>
        </div>
    </section>
    """
    return page("Início", body)

@app.get("/sobre")
def about():
    body = """
    <div class="card">
        <h1>Sobre</h1>
        <p>Exemplo educativo mostrando como gerar páginas somente com Python.</p>
        <ul class="list">
            <li>Sem templates Jinja separados</li>
            <li>Sem arquivos .html ou .css externos</li>
            <li>Rotas simples e um "banco" em memória</li>
        </ul>
    </div>
    """
    return page("Sobre", body)

@app.route("/contato", methods=["GET", "POST"])
def contact():
    message = ""
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        email = request.form.get("email", "").strip()
        msg = request.form.get("mensagem", "").strip()
        if nome and email and msg:
            message = f"<p>Valeu, <strong>{nome}</strong>! Te retorno em breve no e-mail {email}.</p>"
        else:
            message = "<p>Preencha todos os campos.</p>"

    body = f"""
    <div class="card">
        <h1>Contato</h1>
        {message}
        <form method="post" class="grid">
            <input name="nome" placeholder="Seu nome" />
            <input name="email" placeholder="Seu e-mail" />
            <textarea name="mensagem" rows="4" placeholder="Sua mensagem"></textarea>
            <button type="submit">Enviar</button>
        </form>
    </div>
    """
    return page("Contato", body)

@app.route("/anotacoes", methods=["GET", "POST"])
def notes():
    feedback = ""
    if request.method == "POST":
        nota = request.form.get("nota", "").strip()
        if nota:
            NOTES.append(nota)
            feedback = "<p>Anotação adicionada!</p>"
        else:
            feedback = "<p>Digite algo antes de salvar.</p>"
    items = "".join(f"<li>• {n}</li>" for n in NOTES) or "<li>Nenhuma anotação ainda.</li>"
    body = f"""
    <div class="card">
        <h1>Anotações</h1>
        {feedback}
        <form method="post" class="grid">
            <textarea name="nota" rows="3" placeholder="Escreva sua anotação..."></textarea>
            <button type="submit">Salvar</button>
        </form>
        <h3>Lista</h3>
        <ul class="list">{items}</ul>
    </div>
    """
    return page("Anotações", body)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
