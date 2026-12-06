# Pokémon Boundless Black 2 — Tradução PT-BR

![Plataforma](https://img.shields.io/badge/plataforma-Nintendo%20DS-blue)
![Idioma](https://img.shields.io/badge/idioma-PT--BR-green)
![Hack](https://img.shields.io/badge/hack-Boundless%20Black%202%20v1.0.9-orange)
![Status](https://img.shields.io/badge/status-completo-success)

Tradução de **Pokémon Boundless Black 2 v1.0.9** para português do Brasil, distribuída como patch **xdelta**.

> Projeto de fã, sem afiliação com Nintendo, Game Freak ou Creatures. A ROM não é distribuída aqui: use o patch sobre a sua própria ROM do hack.

## ⚠️ Ordem dos patches (importante)

A tradução **não** é aplicada na Black 2 original. A ordem é esta:

1. Tenha uma ROM limpa de **Pokémon Black 2 (USA)**.
2. Vá ao site oficial do hack: **[magickappy.github.io/boundless-black-2](https://magickappy.github.io/boundless-black-2/)** → **Download**.
3. Aplique o **patch oficial do Boundless v1.0.9** (`boundless-black-2-v1.0.9.xdelta`) na ROM limpa. O resultado é a **Boundless Black 2 v1.0.9** (CRC32 `362B6CC1`).
4. **Só depois** aplique o patch de tradução `Boundless Black 2 v1.0.9 PT-BR.xdelta` sobre a ROM do hack.

```text
Pokémon Black 2 (USA) limpa
        │
        │  patch oficial do Boundless v1.0.9
        ▼
Boundless Black 2 v1.0.9  (CRC32 362B6CC1)
        │
        │  patch de tradução PT-BR (este repositório)
        ▼
Boundless Black 2 v1.0.9 PT-BR
```

> Se você aplicar a tradução direto na Black 2 original, o patch não vai funcionar. Ele depende dos arquivos de texto da ROM já patcheada do Boundless.

![Tela de título do Boundless Black 2](docs/screenshots/title.png)

## Destaques

- **95.139 entradas de texto** no total.
- **~37 mil trechos únicos** traduzidos/adaptados além da base humana do Zambrakas.
- **História de Johto** e todo o conteúdo novo do hack traduzidos.
- **Todas as descrições em PT-BR**: Pokédex, itens, TM/HM, golpes e habilidades.
- **Nomes de golpes, itens, Poké Bolas e habilidades em inglês** (escolha do projeto).
- Formatação de linha refeita para caber na caixa do jogo, com paginação automática.
- Correções técnicas: chaves de ofuscação do Gen 5, entradas comprimidas e terminadores `0xFFFF`.
- Duas falas do evento do “monstro humanoide” traduzidas manualmente.
- **Correção v1.0.2:** o menu/resumo do Pokémon mostra **ITEM** (não mais “ARTIGO”).
- **Correção v1.0.2:** as mensagens de batalha “usou [golpe]” usam o nome do golpe em inglês, igual ao menu.
- **Correção v1.0.3:** `MOVER RELEARRENTE` virou **REAPRENDER**.
- **Correção v1.0.3:** resquícios de espanhol e português europeu revisados em 600 entradas (Xtransceiver, pesquisas, golpes e menus).
- **Correção v1.0.4:** “objetivo” virou **alvo** nas descrições de golpes, itens e habilidades (325 entradas).
- **Correção v1.0.5:** páginas em branco em diálogos corrigidas; 4.538 falas com quebras duplicadas foram reflowadas.
- **Correção v1.0.6:** frases dos pedestres de Castelia (LoL, Mengão, “Lucas Alves”, “O meme)”, “Tô na correria!” etc.).
- **Correção v1.0.7:** novas frases dos pedestres de Castelia com K-pop e memes (ILLIT, TWICE, MEOVV, NMIXX, KiiiKiii, “botijão”, “Unabomber”, “Faz o L” etc.).

## Screenshots

| Intro | Diálogo |
|---|---|
| ![Professor Juniper e seu Pokémon](docs/screenshots/juniper.png) | ![Diálogo em português](docs/screenshots/dialogo.png) |

## O que está em português

- Diálogos de história, NPCs, ginásios, PWT, DexNav e seguidores.
- Menus, opções, telas de status, hall da fama, Pokédex.
- **Descrições de Pokédex, itens, TM/HM, golpes e habilidades.**
- Naturezas, tipos, localizações, insígnias e classes de treinador.
- Conteúdo novo do hack (Johto, Ultra Space, novos itens e habilidades).

## O que permanece em inglês

- **Nomes de golpes, itens/Poké Bolas e habilidades** — por escolha do projeto.
- **Nomes próprios**: Pokémon (Bulbasaur, Chikorita...), treinadores (Elena, Cheren...), formas em maiúsculas etc.
- Bancos de **outros idiomas** (japonês, coreano, francês, alemão, italiano, espanhol) e textos de debug, que não aparecem no jogo normal.
- Apenas 5 linhas do banco duplicado de Pokédex em inglês (`sys 444`), que o jogo normal não usa.

O relatório completo está em [`docs/RELATORIO-INGLES.txt`](docs/RELATORIO-INGLES.txt).

## Download

- **Patch:** [`patch/Boundless Black 2 v1.0.9 PT-BR.xdelta`](patch/Boundless%20Black%202%20v1.0.9%20PT-BR.xdelta) (6,32 MB)
- **Patch FullDex (opcional):** [`patch/Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta`](patch/Boundless%20Black%202%20v1.0.9%20PT-BR%20FullDex.xdelta) (2 KB)
- **Checksums:** [`docs/SHA256.txt`](docs/SHA256.txt)

### Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM de origem (Boundless v1.0.9) | `362B6CC1` | — |
| ROM final PT-BR (`IMWE`) | `99CDDCB4` | `3555a4dd27bcd4ddcd94f6ab9261c8d1d4d534e501d741de05a1cf3ad5d3a413` |
| Patch xdelta | `BD12FB25` | `125f65de081ab18c8c5e9ea08a98af7f79e17194f42e72d35ebd6b9d9c39384a` |
| ROM PT-BR + header FullDex (`IREO`) | `2A803FE2` | `a333a1abb7edab1050ea8243bfc58b0b0ecd66c10df368781756a394b45574b2` |
| Patch FullDex | `A9B048C0` | `1051572720d0350220326ebc0a911c45b60f8dc5cdaa9e6ac8f0e689d22685ed` |

## Como aplicar

> Antes da tradução, a ROM precisa ser a **Boundless Black 2 v1.0.9** já patcheada. Se você ainda tem a Black 2 limpa, volte à seção **Ordem dos patches** e aplique primeiro o patch oficial do site do Boundless.

### Delta Patcher

1. Abra o **Delta Patcher**.
2. Em *Original file*, selecione `Boundless Black 2 v1.0.9.nds` (a ROM do hack, já patcheada).
3. Em *XDelta patch*, selecione `Boundless Black 2 v1.0.9 PT-BR.xdelta`.
4. Clique em **Apply patch**.

### RomPatcher.js

1. Abra o [RomPatcher.js](https://www.marcrobledo.com/RomPatcher.js/).
2. Selecione a ROM `Boundless Black 2 v1.0.9.nds` e o patch `Boundless Black 2 v1.0.9 PT-BR.xdelta`.
3. Aplique e baixe a ROM traduzida.

### Linha de comando

```bash
# 1) primeiro, o patch oficial do hack (site do Boundless)
xdelta3 -d -s "Black 2 (USA) limpa.nds" "boundless-black-2-v1.0.9.xdelta" "Boundless Black 2 v1.0.9.nds"

# 2) depois, a tradução PT-BR
xdelta3 -d -s "Boundless Black 2 v1.0.9.nds" "Boundless Black 2 v1.0.9 PT-BR.xdelta" "Boundless Black 2 v1.0.9 PT-BR.nds"
```

## Compatibilidade

- **ROM de entrada da tradução:** Boundless Black 2 v1.0.9 (CRC32 `362B6CC1`), obtida aplicando o **patch oficial do Boundless** na Black 2 (USA) limpa.
- **Não funciona na Black 2 original.** O patch de tradução depende dos arquivos de texto da ROM já patcheada do hack.
- **Emuladores testados:** melonDS e BizHawk (core melonDS).
- **FullDex 1.8.0:** funciona com o patch de header + patch do executável descritos em [`docs/FULLDEX.md`](docs/FULLDEX.md).
- **Não testado:** flashcarts e hardware real.
- Não altera saves existentes; o patch só troca os bancos de texto.

## RetroAchievements

Hashes da versão normal e da PT-BR, regras de *translation patch* e modelo de pedido: [`docs/RETROACHIEVEMENTS.md`](docs/RETROACHIEVEMENTS.md).

> O set depende de uma conta de desenvolvedor no RA; o documento prepara o pedido e os hashes.

## Pokémon FullDex (opcional)

O FullDex identifica o jogo pelo *game code*. O hack usa `IMWE`, que o FullDex não conhece, então a ROM aparece como não jogável. Para jogar no FullDex:

1. Aplique `patch/Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta` sobre a ROM PT-BR (`99CDDCB4`) → ROM com header `IREO` (`2A803FE2`).
2. Feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para a entrada `IREO` usar save de 1 MB (necessário para saves criados no celular).
3. Se aparecer **This Save Has A Problem**, clique em **Play Anyway**. Com o patch, o jogo carrega e salva o save de 1 MB normalmente; o aviso é cosmético.

Detalhes, verificação e como reverter: [`docs/FULLDEX.md`](docs/FULLDEX.md).

## Teste da cadeia completa

A cadeia foi executada do zero com `xdelta3`:

| Etapa | Arquivo | CRC32 |
|---|---|---|
| 1. Black 2 (USA) limpa | ROM original usada no teste | `D4427FD1` |
| 2. + patch oficial Boundless v1.0.9 | Boundless Black 2 v1.0.9 (idêntica à ROM do hack) | `362B6CC1` |
| 3. + patch de tradução PT-BR | Boundless Black 2 v1.0.9 PT-BR (`IMWE`) | `99CDDCB4` |
| 4. + patch FullDex (opcional) | Boundless Black 2 v1.0.9 PT-BR com header `IREO` | `2A803FE2` |

Cada etapa produziu um arquivo **byte a byte idêntico** ao esperado. A ROM final da cadeia foi testada no **BizHawk (core melonDS)** e bootou normalmente, com menus e diálogos em português. A etapa 4 é opcional, só troca o header e foi validada no **FullDex 1.8.0**.

> Aplicar o patch de tradução direto na Black 2 original não funciona. Ele precisa da ROM intermediária do Boundless.

## Como foi feito

O jogo usa os bancos de mensagem do Gen 5 em `a/0/0/2` (sistema) e `a/0/0/3` (jogo), com texto em UTF-16, ofuscação XOR com chave rotativa e compressão opcional (`0xF100`).

O pipeline deste projeto:

1. Extrai e decodifica todos os bancos de texto.
2. Reaproveita a tradução PT-BR humana do **Zambrakas** (2015) para o conteúdo da Black 2.
3. Traduz o restante (história de Johto, PWT, Pokédex nova, itens, golpes etc.) em lote com Google Translate + glossário de nomes próprios.
4. Revisa nomes de itens, golpes, habilidades, localizações, ginásios, insígnias e naturezas.
5. Refaz a quebra de linha e a paginação para a caixa de texto do jogo.
6. Reencoda preservando as **chaves de ofuscação originais**, os campos `unknown` e os terminadores `0xFFFF` — inclusive em entradas comprimidas.

Detalhes técnicos: [`docs/TECNICO.md`](docs/TECNICO.md).

## Créditos

- **Hack:** magickappy e equipe de Boundless Black 2.
- **Tradução base PT-BR:** Zambrakas (2015).
- **Tradução do conteúdo novo, adaptação e montagem:** projeto Boundless Black 2 PT-BR.
- **Ferramentas:** ndspy, xdelta3, Google Translate (para o conteúdo novo).

## Aviso legal

Este é um projeto de fã, gratuito e sem fins lucrativos. Pokémon é © Nintendo, Creatures e Game Freak. Nenhuma ROM é distribuída neste repositório; o patch exige que você possua a ROM do hack. Não venda nem redistribua ROMs modificadas.
