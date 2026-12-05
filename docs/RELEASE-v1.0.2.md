# v1.0.2 — Correções de texto: ITEM e golpes na batalha

Atualização de tradução com duas correções pontuais. Nenhuma outra parte do texto mudou.

## Correções

### 1. “ARTIGO” no menu Pokémon

No resumo/party do Pokémon, o rótulo **ITEM** estava saindo como **ARTIGO** (o cache genérico traduziu “item” como “article”). Foram corrigidas as 6 entradas de UI:

| Banco | Entrada | Antes | Depois |
|---|---|---|---|
| `sys 13` | 102 | `ARTIGO` | `ITEM` |
| `sys 121` | 39 | `ARTIGO` | `ITEM` |
| `sys 165` | 67 | `ARTIGO` | `ITEM` |
| `sys 178` | 120 | `ARTIGO` | `ITEM` |
| `sys 415` | 79 | `ARTIGO` | `ITEM` |
| `sys 179` | 4 | `Artigo` | `Item` |

### 2. Nome dos golpes nas mensagens de batalha

O menu de golpes já estava em inglês, mas a mensagem “Tepig usou Investida!” usava o nome em português vindo da base do Zambrakas. As **1.656 entradas** de `sys 16` (3 variantes por golpe: normal, selvagem e inimigo) agora usam o nome em inglês, igual ao menu:

```text
antes:  [Pokémon] usou[N]Investida!
depois: [Pokémon] usou[N]Tackle!
```

As 21 entradas que já eram iguais em inglês e português (Surf, Clamp, Magnitude, Twister, Embargo, Avalanche, Wide Guard, Inferno) ficaram como estavam. As descrições dos golpes continuam em português.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `D2B712FD` | `a4839c7b71c3cd126bb22979926c5314e27d9d6075e4009ada2ef660efd8af4b` |
| ROM PT-BR + header FullDex (`IREO`) | `61FAF1AB` | `6d7c72f5e1245d27a049bc944a890660412aadce2a8d1ec2d91c25bdec2314a6` |
| Patch de tradução | `37A13EED` | `60a10eb0ef692d8f802d6a2e701cb6dc3697fd5815da8f51213ffaefaf0595e7` |
| Patch FullDex | `C599B8DC` | `1bcf3bdb001866a7292617008e4d8089502493fc036e58b30b6d1c9c9f514f6b` |

## Download e ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução **v1.0.2** → ROM PT-BR (`D2B712FD`, header `IMWE`).
4. **Opcional, para FullDex:** patch FullDex **v1.0.2** → ROM com header `IREO` (`61FAF1AB`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

Os patches substituem os da v1.0.0/v1.0.1. Quem já aplicou a versão antiga precisa reaplicar o patch de tradução **sobre a ROM do hack** (não sobre a ROM já traduzida) e, se usar FullDex, o patch de header novo.

## Notas

- O save não muda e continua compatível: as correções são só de texto.
- O aviso “This Save Has A Problem” do FullDex continua cosmético; clique em **Play Anyway**.
- O script `tools/fulldex_fix.py` continua o mesmo e serve para o header e para o save de 1 MB.

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
