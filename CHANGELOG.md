# Changelog

## v1.0.0 — 2026-12-04

Primeira versão pública da tradução PT-BR para **Pokémon Boundless Black 2 v1.0.9**.

### Tradução

- 95.139 entradas de texto no total.
- 37.109 páginas únicas traduzidas/adaptadas além da base humana do Zambrakas.
- Base humana: tradução PT-BR do Zambrakas (2015).
- História de Johto, PWT, DexNav, seguidores, Pokédex nova e conteúdo do hack traduzidos.
- Todas as descrições em PT-BR: Pokédex, itens, TM/HM, golpes e habilidades.
- Nomes de golpes, itens/Poké Bolas e habilidades mantidos em inglês (escolha do projeto).
- Duas falas do evento do “monstro humanoide” traduzidas manualmente.

### Técnico

- Leitura/gravação dos bancos de mensagem do Gen 5 (`a/0/0/2` e `a/0/0/3`).
- Preservação das chaves de ofuscação XOR por entrada.
- Correção de entradas comprimidas (`0xF100`) que estavam sem terminador `0xFFFF`.
- Reflow para a caixa de texto do jogo (largura conservadora de 185 px).
- Patch xdelta sem compressão secundária, compatível com Delta Patcher e RomPatcher.js.
- Validação de comandos e contagem de entradas.
- Boot testado em melonDS e BizHawk (core melonDS).

### Conhecido

- Conteúdo novo traduzido automaticamente e revisado por amostragem; podem existir frases literais.
- Bancos de outros idiomas e debug permanecem como estavam.
- Cinco linhas do banco duplicado de Pokédex em inglês (`sys 444`), não usado no jogo normal.
