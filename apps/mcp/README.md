# LexBrasil MCP

O servidor MCP do projeto é inicialmente fornecido pelo pacote original `leis-mcp` (MIT):

```bash
uvx leis-mcp index
uvx leis-mcp serve
```

Para HTTP:

```bash
uvx leis-mcp serve --transport streamable-http --port 8000
```

Próxima etapa: integrar a API HTTP do motor ao portal web, mantendo os limites de recursos da hospedagem e preservando a licença upstream.
