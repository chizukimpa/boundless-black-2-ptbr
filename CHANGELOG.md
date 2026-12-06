# Changelog

## v1.0.7 — 2026-12-06

Segunda rodada de frases dos pedestres de Castelia.

### Castelia

- 24 falas atualizadas com referências de K-pop e memes: ILLIT (“You're under arrest...”), TWICE (“Fancy... you”), MEOVV (“Ddi-ro-ri”), NMIXX (“NMIXX, CHANGE UP!”), KiiiKiii (“Flip-flop, party's up”, “Pop off, pop off, flipsy, baby”, “KiiiKiii bring you magic”, “Candy pink magic hole flip phone”), “Ele vai roubar meu botijão...”, “Quero cagar...”, “Quero goonar...”, “Unabomber meu herói”, “Faz o L”, “Eles estão de olho em nós” etc.
- “Lucas Alves O meme” ficou em uma linha só (coube). “Candy pink magic hole flip phone na eotteokae” não cabia; usei a versão curta.

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `99CDDCB4` | `3555a4dd27bcd4ddcd94f6ab9261c8d1d4d534e501d741de05a1cf3ad5d3a413` |
| ROM PT-BR + header FullDex (`IREO`) | `2A803FE2` | `a333a1abb7edab1050ea8243bfc58b0b0ecd66c10df368781756a394b45574b2` |
| Patch de tradução | `BD12FB25` | `125f65de081ab18c8c5e9ea08a98af7f79e17194f42e72d35ebd6b9d9c39384a` |
| Patch FullDex | `A9B048C0` | `1051572720d0350220326ebc0a911c45b60f8dc5cdaa9e6ac8f0e689d22685ed` |

## v1.0.6 — 2026-12-06

Frases dos pedestres de Castelia City.

### Castelia

- 24 falas curtas de `game f209` (os “Ai!”, “Olá!”, “Desculpe.” etc.) trocadas por frases customizadas, incluindo “Tenho que jogar LoL”, “Jogo do Mengão já vai começar”, “Lucas Alves” e “O meme)”.
- O banco é compartilhado por todos os pedestres; usei formas neutras (“Tô em cima da hora!”, “Tô na correria!”, “Perdi a hora!”) para não errar o gênero. Nenhum “(a)” aparece no jogo.

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `D1E5D2FA` | `16205979e8acd9ce58801b9fd51a90bb415016c8ffdc173035c5ffdfd927186e` |
| ROM PT-BR + header FullDex (`IREO`) | `62A831AC` | `57bc8fb676fded84acc4d2ffb677ae8f208237319a7f90742f90c3f428649fc1` |
| Patch de tradução | `34D45A3E` | `2d90db65af10ecbe757878c228a76eded610a6b033fbb63f8ea93a1427f88e92` |
| Patch FullDex | `511B37DD` | `333c1485464489c4c497af9a05d59254a73a0f8c2fbce16c98c6bc17314b174c` |

## v1.0.5 — 2026-12-06

Correção de páginas em branco nos diálogos.

### Correções

- NPC da Battle Company (`sys 381/2019`): fala não fica mais com página vazia; termina em “cumprir nossas cotas!”.
- 4.538 diálogos com quebras duplicadas (`BE01` + `BE00`) foram reflowados para no máximo 2 linhas por página, preservando texto e comandos.
- 1 entrada que começa com comando/variável foi mantida como estava.

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `C84F293E` | `5a923d1698a65cc9607f264c48319a7ab4d9fb30c7f6594e1068731c69134064` |
| ROM PT-BR + header FullDex (`IREO`) | `7B02CA68` | `0509c090efeced4ce2f7dd7ee052a178c2ab5a647d8a734521a4aef11553b6bc` |
| Patch de tradução | `77D6FB9E` | `48c23cc3ca7dcd3443ac6ed0c4ebf50546e5a3596dc6a6f3163cf8212ea0b612` |
| Patch FullDex | `7A43D148` | `b02fb8dc472055343af543ee9529f6d9720f812cbfa0fe99e976ecc9f459fb34` |

## v1.0.4 — 2026-12-05

Correção de terminologia nas descrições.

### Correções

- `objetivo` → `alvo` nas descrições de golpes, itens e habilidades: **325 entradas** (`sys 402` 263, `sys 63` 57, `sys 375` 4, `sys 442` 1).
- A palavra “objetivo” foi mantida nos diálogos/Pokédex em que significa meta/plano.

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `6DD670ED` | `16da7d8d286f4329be40ff9bbec82b6ed7f68f9316cc1e6462a8c6a5ffc9f508` |
| ROM PT-BR + header FullDex (`IREO`) | `DE9B93BB` | `a13c53dca1213358629c50a4c676a88af9f4b8792f3ba13d0e0488f9ac3d3f14` |
| Patch de tradução | `49C3F23B` | `734c97696443bbde3a12e621e32ae9545a6a2cc0a03d261cd4146dcefa734b07` |
| Patch FullDex | `CAC3D999` | `6b0463592e741c1ef7b5f5c692fcc68a806a54e2472e0906fe673ce980cab53b` |

## v1.0.3 — 2026-12-05

Ajustes de idioma e revisão PT-BR. Nenhuma outra parte da tradução mudou.

### Correções

- Menu do Pokémon: `MOVER RELEARRENTE` → `REAPRENDER`.
- 600 entradas ajustadas: espanhol visível (`puede`, `hacer`, `ahora`, `trabajo`, `rango`, `Unión` etc.) e português europeu (`poderá`, `poderão`, `podes`, `equipa`, `utilizador`, `pastelaria`, `mercer`, `enquente`, `sondagens` etc.).
- Xtransceiver/Videomisor, pesquisas do Centro de Estatística, descrições de golpes, categorias de Pokémon e diálogos de ginásio revisados.
- Os bancos de texto de outros idiomas (espanhol, italiano, francês, alemão etc.), usados só quando o jogo está naquele idioma, permanecem como estavam.

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `B47D051F` | `46fdb337fdfb11c86b77a323aca683bafdd540bbe75e1ef953591d5b7d208dc6` |
| ROM PT-BR + header FullDex (`IREO`) | `0730E649` | `44c6db3603827f72d9945c72230650cdc5b845237de0df6ab0d4526b0ff25a70` |
| Patch de tradução | `06FBEAF6` | `05758d974f325348ad6862f5badea926b4251edca63ffb3512d3d8e58df55606` |
| Patch FullDex | `F4545F26` | `dfeb5c8b8b00a32c213000e2d8ae2bfcd10a9094ddf51ad54136edf12064a4f3` |

## v1.0.2 — 2026-12-05

Correções de texto. Nenhuma outra parte da tradução mudou.

### Correções

- Menu/resumo do Pokémon: `ARTIGO` → `ITEM` (e `Artigo` → `Item`) em 6 entradas de UI (`sys 13/102`, `121/39`, `165/67`, `178/120`, `415/79`, `179/4`).
- Mensagens de batalha: os 1.656 textos de “usou [golpe]” de `sys 16` agora usam o nome do golpe em inglês, igual ao menu. As 21 entradas que já eram iguais (Surf, Clamp, Magnitude, Twister, Embargo, Avalanche, Wide Guard, Inferno) ficaram como estavam.
- Descrições de golpes continuam em português.

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `D2B712FD` | `a4839c7b71c3cd126bb22979926c5314e27d9d6075e4009ada2ef660efd8af4b` |
| ROM PT-BR + header FullDex (`IREO`) | `61FAF1AB` | `6d7c72f5e1245d27a049bc944a890660412aadce2a8d1ec2d91c25bdec2314a6` |
| Patch de tradução | `37A13EED` | `60a10eb0ef692d8f802d6a2e701cb6dc3697fd5815da8f51213ffaefaf0595e7` |
| Patch FullDex | `C599B8DC` | `1bcf3bdb001866a7292617008e4d8089502493fc036e58b30b6d1c9c9f514f6b` |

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
