# v1.0.4 — “objetivo” → **alvo** nas descrições

Correção de terminologia nas descrições de golpes, itens e habilidades. O inglês usa “target”; a tradução estava usando “objetivo” (que em português significa meta/plano). Agora usa **alvo**.

## O que mudou

Foram ajustadas **325 entradas**:

| Banco | Entradas | Conteúdo |
|---|---|---|
| `sys 402` | 263 | descrições de golpes |
| `sys 63` | 57 | descrições de golpes/itens |
| `sys 375` | 4 | descrições de habilidades |
| `sys 442` | 1 | Pokédex que fala de alvo |

Exemplos:

```text
antes:  O Pokémon recupera a metade do HP arrebatado pelo objetivo.
depois: O Pokémon recupera a metade do HP arrebatado pelo alvo.

antes:  Uma armadilha de rochas que flutua no ar e inflige dano aos objetivos.
depois: Uma armadilha de rochas que flutua no ar e inflige dano aos alvos.
```

A palavra “objetivo” foi mantida nos diálogos e Pokédex em que significa **meta/plano** (ex.: “o objetivo da Equipe Plasma”, “objetivos de jornada”), e não alvo de um golpe.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `6DD670ED` | `16da7d8d286f4329be40ff9bbec82b6ed7f68f9316cc1e6462a8c6a5ffc9f508` |
| ROM PT-BR + header FullDex (`IREO`) | `DE9B93BB` | `a13c53dca1213358629c50a4c676a88af9f4b8792f3ba13d0e0488f9ac3d3f14` |
| Patch de tradução | `49C3F23B` | `734c97696443bbde3a12e621e32ae9545a6a2cc0a03d261cd4146dcefa734b07` |
| Patch FullDex | `CAC3D999` | `6b0463592e741c1ef7b5f5c692fcc68a806a54e2472e0906fe673ce980cab53b` |

## Download e ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução **v1.0.4** → ROM PT-BR (`6DD670ED`, header `IMWE`).
4. **Opcional, para FullDex:** patch FullDex **v1.0.4** → ROM com header `IREO` (`DE9B93BB`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

Os patches substituem os das versões anteriores. Quem já aplicou uma versão antiga precisa reaplicar o patch de tradução **sobre a ROM do hack** (não sobre a ROM já traduzida) e, se usar FullDex, o patch de header novo.

## Notas

- O save não muda e continua compatível.
- O aviso “This Save Has A Problem” do FullDex continua cosmético; clique em **Play Anyway**.
- Se ainda aparecer “objetivo” em alguma descrição de golpe, anote o golpe e o texto para corrigirmos.

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
