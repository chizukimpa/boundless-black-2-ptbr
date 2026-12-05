# v1.0.3 — Ajustes de idioma e revisão PT-BR

Atualização de texto com duas frentes: corrigir resquícios de espanhol/português europeu e melhorar rótulos e falas visíveis. Nenhuma outra parte da tradução mudou.

## Correções

### 1. “MOVER RELEARRENTE” → **REAPRENDER**

No menu do Pokémon, a opção que ensina movimentos esquecidos agora se chama **REAPRENDER**. O nome antigo era uma tradução literal de “MOVE RELEARNER”.

### 2. Resquícios de espanhol e português europeu

Foram ajustadas **600 entradas** no total, incluindo:

- espanhol visível: `puede`, `hacer`, `ahora`, `trabajo`, `rango`, `Unión`, `algunas`, `encargarte`, `sondeos`, `establecer`;
- português europeu: `poderá`, `poderão`, `podes`, `equipa`, `utilizador`, `pastelaria`, `mercer`, `enquente`, `sondagens`, `ás vezes`, `fossémos`, `pasteis` etc.;
- falas do Xtransceiver (Videomisor), pesquisas do Centro de Estatística, descrições de golpes, categoria de Pokémon e diálogos de ginásio.

Exemplos:

```text
antes:  Con cada rango nuevo, puedes encargarte de más sondeos.
depois: A cada novo rank, você pode ficar responsável por mais pesquisas.

antes:  MOVER RELEARRENTE
depois: REAPRENDER

antes:  Pokémon Gato Araña / Ermitaño / Puñetazo / Mar Del Sur
depois: Pokémon Gato-Aranha / Eremita / Soco / Mar do Sul
```

### 3. Observação sobre os bancos de outros idiomas

O jogo tem bancos de texto em espanhol, italiano, francês, alemão etc. que só são usados quando o jogo está configurado naquele idioma (ou para entradas de Pokédex de Pokémon estrangeiros). Eles **não aparecem na campanha em inglês/PT-BR** e permanecem como estavam. Esta atualização corrige todo o texto **visível/used** da campanha, menus, batalhas e Xtransceiver.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `B47D051F` | `46fdb337fdfb11c86b77a323aca683bafdd540bbe75e1ef953591d5b7d208dc6` |
| ROM PT-BR + header FullDex (`IREO`) | `0730E649` | `44c6db3603827f72d9945c72230650cdc5b845237de0df6ab0d4526b0ff25a70` |
| Patch de tradução | `06FBEAF6` | `05758d974f325348ad6862f5badea926b4251edca63ffb3512d3d8e58df55606` |
| Patch FullDex | `F4545F26` | `dfeb5c8b8b00a32c213000e2d8ae2bfcd10a9094ddf51ad54136edf12064a4f3` |

## Download e ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução **v1.0.3** → ROM PT-BR (`B47D051F`, header `IMWE`).
4. **Opcional, para FullDex:** patch FullDex **v1.0.3** → ROM com header `IREO` (`0730E649`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

Os patches substituem os da v1.0.0/v1.0.1/v1.0.2. Quem já aplicou uma versão antiga precisa reaplicar o patch de tradução **sobre a ROM do hack** (não sobre a ROM já traduzida) e, se usar FullDex, o patch de header novo.

## Notas

- O save não muda e continua compatível: as correções são só de texto.
- O aviso “This Save Has A Problem” do FullDex continua cosmético; clique em **Play Anyway**.
- O texto novo foi revisado por marcadores de idioma e conferência manual nas partes visíveis; ainda pode haver frases literais em conteúdo opcional. Anote a cidade/NPC e o texto para uma próxima revisão.
- O patch do executável do FullDex continua o mesmo (`tools/fulldex_fix.py`).

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
