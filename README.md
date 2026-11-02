# LexBrasil

Portal de pesquisa jurídica e integração MCP.

## Estrutura

- `apps/web`: portal Next.js com identidade própria.
- `apps/mcp`: instruções para executar o motor MCP original.

## Desenvolvimento web

```bash
cd apps/web
npm install
npm run dev
```

## Servidor MCP

```bash
uvx leis-mcp index
uvx leis-mcp serve
# Alternativa HTTP
uvx leis-mcp serve --transport streamable-http --port 8000
```

**Estado:** interface inicial implementada; API de consulta e conexão com o acervo ainda pendentes. A página de pesquisa não apresenta resultados fictícios.

## Créditos e licença

Motor original: [mazulo/leis-mcp](https://github.com/mazulo/leis-mcp), licença MIT. Acervo: [ctresb/leis](https://github.com/ctresb/leis). Ao incorporar o código upstream, manter os avisos de licença e copyright. Textos convertidos automaticamente podem conter erros e não substituem a publicação oficial.
