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
9. `make_all_names_en.py` — aplica a escolha final (golpes/itens/habilidades em inglês) e gera a ROM.
10. `validate_raw.py` / `compare_roms.py` — valida comandos e contagem de entradas.

## Observações

- A tradução em lote usa endpoints gratuitos do Google Translate; pode haver limite de requisições.
- O cache fica em `work/generic_cache.json`.
- O patch final é a única coisa necessária para jogar; as ferramentas são para quem quiser entender ou refazer o processo.
