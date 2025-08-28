
# Site "só com código Python"

Este exemplo cria um site com **todo o HTML gerado dentro do Python**, sem arquivos `.html`/`.css` separados.
Usa **Flask** para as rotas.

## Como rodar

1) Crie e ative um venv (opcional mas recomendado):
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate
```

2) Instale a dependência:
```bash
pip install flask
```

3) Execute o app:
```bash
python app.py
```

4) Acesse em: http://localhost:5000

## Estrutura
- `app.py` – rotas e HTML gerado em strings Python.
