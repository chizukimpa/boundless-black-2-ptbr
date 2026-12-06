# v1.0.5 — Correção de páginas em branco nos diálogos

Correção do bug em que uma fala mostrava uma página em branco e não terminava. O caso reportado foi o NPC da **Battle Company**, mas o padrão aparecia em vários diálogos.

## O que causava

O texto traduzido tinha **duas quebras de página** no mesmo diálogo: uma `BE01` (página nova) e uma `BE00` (quebra usada pelo texto original). Isso criava uma página extra vazia e travava a fala.

## O que foi corrigido

- **NPC da Battle Company** (`sys 381/2019`): removida a quebra duplicada; a fala agora termina em “cumprir nossas cotas!”.
- **4.538 diálogos** com o mesmo padrão (`BE01` + `BE00`) foram reflowados para no máximo **2 linhas por página**, preservando o texto e os comandos. Nenhuma fala perdeu conteúdo.
- **1 entrada** que começa com comando/variável (sem texto na primeira página) foi mantida como estava, para não quebrar o comando.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `C84F293E` | `5a923d1698a65cc9607f264c48319a7ab4d9fb30c7f6594e1068731c69134064` |
| ROM PT-BR + header FullDex (`IREO`) | `7B02CA68` | `0509c090efeced4ce2f7dd7ee052a178c2ab5a647d8a734521a4aef11553b6bc` |
| Patch de tradução | `77D6FB9E` | `48c23cc3ca7dcd3443ac6ed0c4ebf50546e5a3596dc6a6f3163cf8212ea0b612` |
| Patch FullDex | `7A43D148` | `b02fb8dc472055343af543ee9529f6d9720f812cbfa0fe99e976ecc9f459fb34` |

## Download e ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução **v1.0.5** → ROM PT-BR (`C84F293E`, header `IMWE`).
4. **Opcional, para FullDex:** patch FullDex **v1.0.5** → ROM com header `IREO` (`7B02CA68`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

Os patches substituem os das versões anteriores. Quem já aplicou uma versão antiga precisa reaplicar o patch de tradução **sobre a ROM do hack** (não sobre a ROM já traduzida) e, se usar FullDex, o patch de header novo.

## Notas

- O save não muda e continua compatível.
- O aviso “This Save Has A Problem” do FullDex continua cosmético; clique em **Play Anyway**.
- Se encontrar outra fala que fique em branco ou não termine, anote o **NPC/cidade** e o texto para corrigirmos.

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
