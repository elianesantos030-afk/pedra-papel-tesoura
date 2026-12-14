# Jogo Pedra, Papel e Tesoura — Java

Versão Android nativa em Java baseada no enunciado enviado.

**Tecnologias:** Java/Android Studio + FastAPI + SQLite + HTTP/JSON.

### Executar API
```bash
cd api
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Executar aplicativo
Abra o projeto no Android Studio e rode em um emulador Android. O código usa `http://10.0.2.2:8000` para acessar a API do computador.

### Fluxo
Java → POST /rodadas → API sorteia servidor → API calcula resultado → SQLite → HTTP 201 → aplicativo mostra resultado.

O histórico usa GET /rodadas e o placar é calculado a partir das rodadas salvas.

**Observação:** o enunciado original pede React Native. Esta é uma adaptação nativa em Java, mantendo a arquitetura e as regras funcionais.
