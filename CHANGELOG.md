# Changelog

## v1.0.1 — 2026-12-05

Compatibilidade com o **Pokémon FullDex 1.8.0**. Nenhum texto da tradução mudou.

### FullDex

- Header da ROM PT-BR: game code `IMWE` → `IREO`, com CRC recalculado. Sem isso o FullDex não reconhece o hack e não ativa o layout widescreen.
- Novo patch opcional `Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta` (2.016 bytes): aplica sobre a ROM PT-BR (`D617441D`) e gera a ROM com header `IREO` (`655AA74B`).
- Novo script `tools/fulldex_fix.py`: corrige o header da ROM e a entrada `IREO` do executável do FullDex para usar save de 1 MB (`SaveMemType 7`), necessário para saves criados no celular.
- Documentação: `docs/FULLDEX.md`.

### Conhecido

- O aviso “This Save Has A Problem” do launcher do FullDex continua aparecendo (ele fixa 512 KB para saves de DS). Com o executável patcheado, clique em **Play Anyway**: o jogo carrega e salva o save de 1 MB normalmente.
- O patch do executável é específico do FullDex 1.8.0; em outras versões o script recusa se não encontrar o padrão.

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
