# v1.0.1 — Compatibilidade com o Pokémon FullDex

Atualização **opcional** para jogar a tradução PT-BR no **Pokémon FullDex 1.8.0**. Nenhum texto da tradução mudou: o patch `Boundless Black 2 v1.0.9 PT-BR.xdelta` da v1.0.0 continua sendo o mesmo.

## O que foi corrigido

### 1. FullDex não reconhecia o hack

O Boundless troca o *game code* da ROM para `IMWE`. O FullDex identifica o jogo pelo código e não conhece `IMWE`, então a ROM aparecia como não jogável e sem o layout widescreen.

- Header da ROM PT-BR: `IMWE` → `IREO` (Black 2 USA).
- CRC do header recalculado (CRC-16/MODBUS).
- Novo patch: `Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta` (2.016 bytes).
- Aplicar sobre a ROM PT-BR (`D617441D`) → ROM com header `IREO` (`655AA74B`).

### 2. Save de 1 MB não carregava / “Erro ao salvar”

O save do celular tem 1 MB porque o melonDS, com o código `IMWE` desconhecido, usa o fallback de 1 MB. Depois do header `IREO`, o FullDex passou a esperar 512 KB, não encontrou o save e o jogo só mostrava **Novo Jogo**; ao salvar, dava **“Erro ao salvar.”**.

- Patch no `Pokemon Fulldex.exe` 1.8.0: a entrada `IREO` passa de `SaveMemType 6` (512 KB) para `SaveMemType 7` (1 MB).
- Script: `tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"`.
- Backup automático: `Pokemon Fulldex.exe.bak-antes-save-1mb`.

O aviso **“This Save Has A Problem”** do launcher continua aparecendo porque ele fixa 512 KB para qualquer save de DS. Com o executável patcheado, clique em **Play Anyway**: o jogo vê 1 MB, carrega o save inteiro e salva normalmente. O aviso é cosmético.

> Não corte o save para 512 KB. A segunda metade contém dados do jogo.

## Download

- **Patch FullDex:** `Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta` (2 KB) — anexo desta release.
- **Tradução (v1.0.0):** `Boundless Black 2 v1.0.9 PT-BR.xdelta` — anexo da release v1.0.0.

## Ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução PT-BR → ROM PT-BR (`D617441D`).
4. **Opcional, para FullDex:** patch FullDex → ROM com header `IREO` (`655AA74B`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `D617441D` | `e4c655d455beeb2726b6bd4c108004e3208d7342000c5d845bb9d29bff030a53` |
| ROM PT-BR + header FullDex (`IREO`) | `655AA74B` | `c850bd81ee6c409019dfa2c399f025ca9241675b1658fab707c95a87f22e849c` |
| Patch FullDex | `E2427A1C` | `d6e355b815fc4fbe9b466953494eebae23dd854bb1a6334d9c5b87cef595b63f` |

## Notas

- Testado com **FullDex 1.8.0**. Em outras versões, o offset/padrão pode mudar; o script recusa em vez de corromper.
- O patch do executável não altera a ROM, o save nem a tradução.
- Se o FullDex for atualizado, o patch do executável pode ser perdido; reaplique ou peça ao autor uma opção de save de 1 MB por jogo.
- Se você já iniciou um novo jogo antes do patch e ainda não salvou por cima, restaure o backup do save original antes de continuar.

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
