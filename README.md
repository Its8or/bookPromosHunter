# 📚 Radar de Livros em Promoção — Brasil

> [!IMPORTANT]
> Esse site foi feito para procurar livros que minha namorada gosta.

Vitrine web de página única (`index.html`) para acompanhar livros em promoção baseados nos seus autores e séries favoritos.

## Estrutura do Projeto

- `index.html` — Página completa (HTML, CSS e JavaScript em arquivo único) com tema claro/escuro automático, filtros, ordenação, contagem regressiva para a Black Friday e atualização a cada 24h.
- `ofertas.json` — Arquivo de dados lido pela página (com fallback embutido caso não carregue).
- `novas_ofertas.json` — Arquivo de entrada com as ofertas coletadas/verificadas antes da validação.
- `atualizar_ofertas.py` — Script Python que valida preços reais (`p < o`), quantidade (15 a 30 itens), compara novidades desde a atualização anterior (`n`) e marca itens da sua lista (`w`).
- `.github/workflows/atualizar-ofertas.yml` — Workflow agendado do GitHub Actions para rodar o script diariamente às 08h (UTC-3) e fazer commit automático do `ofertas.json`.
