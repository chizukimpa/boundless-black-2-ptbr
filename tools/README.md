# Ferramentas do projeto

Estes são os scripts usados para gerar o patch. Eles são disponibilizados para estudo e reprodução do processo — **não** são necessários para jogar.

## Aviso

Os scripts contêm caminhos absolutos do ambiente original, por exemplo:

```text
<PASTA_DO_PROJETO>\...
```

Ajuste os caminhos no topo de cada script antes de rodar.

## Dependências

```bash
pip install -r requirements.txt
```

- `ndspy` — leitura/gravação de NARC e ROM
- `requests` + `deep-translator` — tradução em lote
- `pyahocorasick` — proteção de nomes próprios

## Ordem do pipeline

1. `extract.py` — extrai os textos do hack, da ROM original e da ROM traduzida pelo Zambrakas.
2. `build_todo.py` — alinha as três ROMs e monta a lista do que falta traduzir.
3. `plan.py` — define o que será reaproveitado, traduzido ou mantido.
4. `prep_generic.py` — separa páginas únicas para tradução.
5. `translate_generic.py` — traduz em lote com cache.
6. `audit_cache.py` — audita placeholders e vazamentos.
7. `fix_cache.py` — corrige placeholders que o Google alterou.
8. `assemble.py` — monta as entradas finais (PT-BR, nomes, descrições, reflow).
9. `fix_text_issues.py` — corrige o rótulo ITEM/ARTIGO e os nomes de golpes nas mensagens de batalha (v1.0.2).
10. `make_all_names_en.py` — aplica a escolha final (golpes/itens/habilidades em inglês) e gera a ROM.
11. `validate_raw.py` / `compare_roms.py` — valida comandos e contagem de entradas.

### Correções de texto (v1.0.2)

```bash
python tools/fix_text_issues.py --plan work/plan.jsonl \
    --final work/final_entries.jsonl --out work/final_entries_fixed.jsonl
```

O `make_all_names_en.py` deve usar `final_entries_fixed.jsonl` no lugar de `final_entries.jsonl`.

### Revisão de idioma (v1.0.3)

```bash
python tools/qa_language.py
python tools/fix_text_issues_v3.py
```

`qa_language.py` lista os resquícios de espanhol e português europeu no `final_entries.jsonl`. `fix_text_issues_v3.py` aplica as correções da v1.0.3 (incluindo o rótulo `REAPRENDER`) e grava `final_entries_v3.jsonl`.

### Terminologia (v1.0.4)

```bash
python tools/fix_target_term.py
```

Troca `objetivo` por `alvo` nas descrições de golpes, itens e habilidades, mantendo “objetivo” quando significa meta/plano.

### Páginas em branco (v1.0.5)

```bash
python tools/fix_page_breaks.py
```

Remove as quebras duplicadas (`BE01` + `BE00`) e reflowa cada página para no máximo 2 linhas, preservando texto e comandos.

### Frases dos pedestres (v1.0.6)

```bash
python tools/custom_castelia.py
```

Troca as 24 falas curtas dos pedestres de Castelia (`game f209`, entradas 34–57) pelas frases customizadas.

### Frases dos pedestres v2 (v1.0.7)

```bash
python tools/custom_castelia_v2.py
```

Segunda rodada: referências de K-pop e memes nas mesmas 24 entradas.

## FullDex

`fulldex_fix.py` não faz parte do pipeline de tradução. É um utilitário opcional para jogar no **Pokémon FullDex 1.8.0**:

- `--rom`: troca o game code `IMWE` → `IREO` e recalcula o CRC do header;
- `--exe`: troca a entrada `IREO` da tabela do FullDex de 512 KB para 1 MB (save do celular);
- `--check`: só verifica, sem alterar.

```bash
python tools/fulldex_fix.py --rom "Boundless Black 2 v1.0.9 PT-BR.nds" --check
python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"
```

Detalhes: [`docs/FULLDEX.md`](../docs/FULLDEX.md).

## Observações

- A tradução em lote usa endpoints gratuitos do Google Translate; pode haver limite de requisições.
- O cache fica em `work/generic_cache.json`.
- O patch final é a única coisa necessária para jogar; as ferramentas são para quem quiser entender ou refazer o processo.
