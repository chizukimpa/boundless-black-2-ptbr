# Notas técnicas

Este documento resume o formato de texto do Pokémon Black 2 / Boundless Black 2 e o pipeline usado para gerar o patch.

## 1. Onde ficam os textos

| Caminho | Conteúdo |
|---|---|
| `a/0/0/2` | Textos de sistema: menus, itens, golpes, habilidades, espécies, localizações, treinadores, batalha etc. |
| `a/0/0/3` | Textos de jogo/história, incluindo os arquivos novos do hack (Johto, PWT, DexNav etc.). |

Cada NARC contém centenas de arquivos de mensagem. Cada arquivo tem várias entradas (strings).

## 2. Formato de um arquivo de mensagem

Cabeçalho:

```text
u16 numSections      (normalmente 1)
u16 numEntries
u32 sectionSize[0]
u32 unknown          (0 nos arquivos do jogo)
u32 sectionOffset[0] (normalmente 0x10)
```

Seção 0:

```text
u32 sectionSize
por entrada:
  u32 offset        (relativo ao início da seção)
  u16 charCount
  u16 unknown
dados: charCount words (u16) por entrada
```

Cada string é uma sequência de words UTF-16 (0x20 a 0xFFF0), com:

- `0xFFFE` = quebra de linha
- `0xFFFF` = terminador
- `0xF000` = prefixo de comando (cor, variável, quebra de página, som etc.)
- comandos de 3 words (`BE00`, `BE01`, `BE04`, `BE07`) ou 4 words (demais)

## 3. Ofuscação XOR

As strings não ficam em texto puro. Cada entrada é ofuscada com uma chave rotativa:

```text
encode: raw[i] = text[i] ^ key
        key = ROL3(key)
decode: key = raw[last] ^ 0xFFFF
        para i de last até 0: text[i] = raw[i] ^ key; key = ROR3(key)
```

Por isso a chave inicial de cada entrada é preservada ao reencodar. Usar chave zero em tudo pode funcionar em alguns casos, mas **não** é seguro: o jogo pode usar a chave original da entrada.

## 4. Compressão opcional

Se a string decodificada começa com `0xF100`, ela está comprimida com um esquema de 9 bits. O decoder expande até encontrar `0x1FF`.

Ao reencodar:

- strings comprimidas foram expandidas para texto puro;
- o terminador `0xFFFF` é **acrescentado** se não existir;
- a chave original da entrada é usada;
- o `charCount` é recalculado.

Sem acrescentar o terminador, o decoder do jogo lê a string errada e nomes de treinadores, por exemplo, viram caracteres aleatórios. Esse foi um dos bugs corrigidos durante o desenvolvimento.

## 5. Pipeline do projeto

| Etapa | Script |
|---|---|
| Ler a ROM e o FNT/FAT sem carregar 512 MB na RAM | `tools/romfs.py` |
| Decodificar/reencodar bancos de texto | `tools/gen5text.py` |
| Tokenizar comandos, renderizar placeholders e reflow | `tools/game_text.py` |
| Extrair textos do hack, da ROM original e da tradução Zambrakas | `tools/extract.py` |
| Alinhar as três ROMs e montar a memória de tradução | `tools/build_todo.py`, `tools/plan.py` |
| Traduzir o que falta (lote + cache) | `tools/gtrans.py`, `tools/translate_generic.py` |
| Proteger nomes próprios | `tools/noun_protect.py` |
| Dicionários de nomes (golpes, itens, habilidades, locais, UI) | `tools/names.py`, `tools/manual_*.py` |
| Montar as entradas finais | `tools/assemble.py` |
| Corrigir ITEM/ARTIGO e nomes de golpes na batalha | `tools/fix_text_issues.py` |
| Gerar a ROM e o patch | `tools/build_variant.py`, `tools/make_all_names_en.py` |

## 6. Números do projeto

| Métrica | Valor |
|---|---|
| Entradas de texto totais | 95.139 |
| Entradas reaproveitadas da tradução Zambrakas | 28.470 |
| Páginas únicas traduzidas | 37.109 |
| Entradas de nomes/UI tratadas por dicionário | 5.756 |
| Entradas mantidas (nomes próprios) | 2.280 |
| Falas traduzidas manualmente | 2 |

## 7. Reflow

As traduções novas são quebradas em linhas com largura estimada de **185 px** (medida conservadora para a caixa de texto do jogo), no máximo 2 linhas por página de diálogo. Quando o texto não cabe, uma quebra de página (`F000 BE01 0000`) é inserida.

Descrições (Pokédex, itens, golpes e habilidades) usam até 3–4 linhas, sem paginação forçada.

## 8. Limitações

- O conteúdo novo foi traduzido automaticamente e revisado por amostragem; podem existir frases literais.
- A base do Zambrakas é de 2015 e mistura português europeu e brasileiro.
- Bancos de outros idiomas e debug permanecem como estavam.
- Nomes de golpes, itens/Poké Bolas e habilidades ficam em inglês por escolha do projeto.

## 9. Como reproduzir

Os scripts em `tools/` são a versão usada no projeto, mas contêm caminhos absolutos do ambiente original (`<PASTA_DO_PROJETO>\...`). Para reproduzir:

1. Instale as dependências: `ndspy`, `requests`, `deep-translator`, `pyahocorasick`.
2. Ajuste os caminhos no topo dos scripts.
3. Coloque a ROM do hack, a ROM original da Black 2 e a ROM traduzida pelo Zambrakas nos caminhos esperados.
4. Rode `assemble.py` e depois `make_all_names_en.py`.

O patch final é gerado com:

```bash
xdelta3 -e -S none -s "Boundless Black 2 v1.0.9.nds" "Boundless Black 2 v1.0.9 PT-BR.nds" "Boundless Black 2 v1.0.9 PT-BR.xdelta"
```
