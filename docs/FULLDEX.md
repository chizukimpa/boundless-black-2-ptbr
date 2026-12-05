# Pokémon FullDex — compatibilidade com o Boundless Black 2 PT-BR

Este documento cobre os dois ajustes necessários para jogar a tradução no **Pokémon FullDex**:

| Problema | Correção |
|---|---|
| O FullDex não reconhece o hack e mostra o jogo como não jogável | Trocar o *game code* do header de `IMWE` para `IREO` e recalcular o CRC |
| O save de 1 MB do celular não é carregado e o jogo dá “Erro ao salvar” | Patch no `Pokemon Fulldex.exe` para a entrada `IREO` usar save de 1 MB |

Os dois ajustes são **opcionais**: quem joga no melonDS normal ou no celular não precisa deles. Eles não alteram nenhum texto da tradução.

## 1. Por que o FullDex não reconhece o hack

O FullDex identifica o jogo pelo *game code* do header da ROM. O Boundless troca o código original da Black 2 (`IREO`) por `IMWE`. Como `IMWE` não está na tabela do FullDex, o jogo não recebe o layout widescreen e aparece como não jogável.

A correção é voltar o código para `IREO` (Black 2 USA) e recalcular o CRC do header. O FullDex passa a usar a tabela de funções da Black 2 (`data/funcs/IREO.txt`) e o layout widescreen funciona.

### O que muda na ROM

| Offset | Antes | Depois |
|---|---|---|
| `0x0C`–`0x0F` | `IMWE` | `IREO` |
| `0x15E`–`0x15F` | CRC do header | CRC recalculado |

O CRC do logo (`0x15C`) deve continuar `CF56`. Ele não muda.

### Algoritmo do CRC

O CRC do header do NDS, neste caso, é o **CRC-16/MODBUS**:

- polinômio `0xA001` (refletido), init `0xFFFF`, sem XOR final;
- calculado sobre os bytes `0x00`–`0x15D`;
- gravado em little-endian em `0x15E`.

O CRC do logo (`0xC0`–`0x15B`) usa o mesmo algoritmo e deve resultar em `CF56`. Isso serve de teste: se o logo continuar `CF56`, o header está consistente.

### Opção A — script

```bash
python tools/fulldex_fix.py --rom "Boundless Black 2 v1.0.9 PT-BR.nds"
```

O script:

- confere o logo (`CF56`);
- faz backup do header em `<rom>.header.bak`;
- troca `IMWE` por `IREO`;
- recalcula o CRC;
- é idempotente (se já estiver `IREO` com CRC válido, não faz nada).

### Opção B — patch xdelta

Aplique `patch/Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta` sobre a ROM PT-BR (`6DD670ED`):

```bash
xdelta3 -d -s "Boundless Black 2 v1.0.9 PT-BR.nds" "Boundless Black 2 v1.0.9 PT-BR FullDex.xdelta" "Boundless Black 2 v1.0.9 PT-BR FullDex.nds"
```

Resultado: ROM com header `IREO`, CRC32 `DE9B93BB`.

## 2. Por que o save de 1 MB não funciona

O save do celular tem **1.048.576 bytes (1 MB)**. Ele foi criado no melonDS com o código original do hack (`IMWE`). Como `IMWE` não está na lista de ROMs, o melonDS usa o fallback de 1 MB. A segunda metade do arquivo contém dados usados pelo jogo (a seção `B2DEXEXT` aparece em `0x80000`).

Depois de corrigir o header para `IREO`, o FullDex passa a usar a entrada oficial da Black 2 na tabela do melonDS: **SaveMemType 6 = 512 KB**. Resultado:

- o FullDex avisa que o save tem 1024 KB, mas o jogo espera 512 KB;
- o jogo não encontra o save e mostra só **Novo Jogo**;
- ao tentar salvar, aparece **“Erro ao salvar.”**.

A correção é dizer ao FullDex que a entrada `IREO` usa **SaveMemType 7 = 1 MB**, igual ao save que já funcionava no celular.

### O patch do executável

No FullDex **1.8.0**, a entrada da tabela fica assim (12 bytes):

```text
49 52 45 4F   00 00 00 20   06 00 00 00
I  R  E  O                   SaveMemType 6 (512 KB)
```

Depois do patch:

```text
49 52 45 4F   00 00 00 20   07 00 00 00
I  R  E  O                   SaveMemType 7 (1 MB)
```

No executável testado, o `06` fica no offset `0x1382328`. O script procura o padrão de 12 bytes, então não depende do offset:

```bash
# feche o FullDex antes
python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"
```

O script:

- faz backup em `Pokemon Fulldex.exe.bak-antes-save-1mb`;
- troca somente o `SaveMemType` da entrada `IREO`;
- recusa se o padrão não for encontrado (versão diferente do FullDex);
- é idempotente.

### O aviso “This Save Has A Problem” continua

O launcher do FullDex tem uma checagem própria que fixa **512 KB para qualquer save de DS** (`SaveHealthOfData`, em `frontend/saves_page.h`). Ela é separada da tabela do melonDS e continua mostrando o aviso mesmo depois do patch do executável.

Depois do patch, clique em **Play Anyway** (Jogar Assim Mesmo). É seguro: o jogo vê um cartucho de 1 MB, carrega o save inteiro e salva normalmente. O aviso é cosmético.

> **Não** escolha Cancelar e **não** corte o save para 512 KB. A segunda metade contém dados do jogo; truncar pode perder progresso.

Se você já tinha aberto um novo jogo antes de aplicar o patch e ainda não salvou por cima, feche o FullDex e restaure o backup `Backups\Boundless Black 2 PT-BR.sav.bak-2026-12-05` antes de continuar. O backup é o save original de 1 MB.

## 3. Passo a passo completo

1. Aplique o patch de tradução na ROM do Boundless v1.0.9 (`362B6CC1`) → ROM PT-BR (`6DD670ED`).
2. Se for jogar no FullDex, aplique o patch de header (ou rode o script com `--rom`) → ROM com header `IREO` (`DE9B93BB`).
3. Feche o FullDex.
4. Rode o script com `--exe` para a entrada `IREO` usar 1 MB.
5. Coloque a ROM na pasta de ROMs do FullDex e abra o jogo.
6. Se aparecer o aviso do save, clique em **Play Anyway**.
7. Confira se o jogo mostra **Continuar** com o save antigo.
8. Salve uma vez no jogo para confirmar.

## 4. Como verificar

Header da ROM:

```bash
python tools/fulldex_fix.py --rom "Boundless Black 2 v1.0.9 PT-BR FullDex.nds" --check
```

Saída esperada:

```text
Game code: IREO
CRC do logo: CF56 (valido)
CRC do header: 0310 (valido)
```

Executável:

```bash
python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe" --check
```

Saída esperada:

```text
Entrada IREO: SaveMemType 7 (1 MB) - ja patcheado.
```

Save:

```text
1.048.576 bytes (1 MB)
```

## 5. Como reverter

- **ROM:** restaure o header salvo em `<rom>.header.bak` (primeiros 512 bytes) ou aplique novamente o patch de tradução sobre a ROM do hack.
- **Executável:** renomeie `Pokemon Fulldex.exe.bak-antes-save-1mb` de volta para `Pokemon Fulldex.exe`.
- **Save:** mantenha o backup de 1 MB. Não converta para 512 KB.

## 6. Notas

- Testado com **FullDex 1.8.0**. Em outras versões, o offset e o padrão podem mudar; o script recusa em vez de corromper.
- O patch do executável é específico do FullDex; não altera a ROM nem o save.
- O header `IREO` é o que faz o FullDex reconhecer o jogo. Se uma atualização do hack mudar o código de novo, repita o processo.
- Se o FullDex for atualizado, o patch do executável pode ser perdido. Guarde o backup e reaplique (ou peça ao autor uma opção de save de 1 MB por jogo).
- O patch de tradução é atualizado junto com as correções; use sempre o patch da release mais recente (v1.0.2 ou superior).

## 7. Sintomas e soluções rápidas

| Sintoma | Causa | Solução |
|---|---|---|
| FullDex mostra “Not Playable” | game code `IMWE` | aplicar o patch de header `IREO` |
| “This Save Has A Problem — It is 1024 KB, but this game's saves are 512 KB” | FullDex espera 512 KB para `IREO` | patch do executável para 1 MB; clicar em Play Anyway |
| Só aparece “Novo Jogo” | o jogo não achou o save de 1 MB | patch do executável + reiniciar o FullDex |
| “Erro ao salvar.” | cartucho de 512 KB com save de 1 MB | patch do executável + reiniciar o FullDex |
| Layout widescreen não carrega | FullDex não reconheceu `IREO` | conferir o header e o CRC |

## 8. Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (header `IMWE`) | `6DD670ED` | `16da7d8d286f4329be40ff9bbec82b6ed7f68f9316cc1e6462a8c6a5ffc9f508` |
| ROM PT-BR + header FullDex (`IREO`) | `DE9B93BB` | `a13c53dca1213358629c50a4c676a88af9f4b8792f3ba13d0e0488f9ac3d3f14` |
| Patch FullDex (xdelta) | `CAC3D999` | `6b0463592e741c1ef7b5f5c692fcc68a806a54e2472e0906fe673ce980cab53b` |
