# RetroAchievements — Boundless Black 2 (normal e PT-BR)

Este documento reúne o que é necessário para colocar o **Pokémon Boundless Black 2** e a **tradução PT-BR** no RetroAchievements (RA).

> O RA é mantido pela comunidade: não basta enviar a ROM. É preciso uma **conta de desenvolvedor** e um **set de conquistas** criado/testado no RAIntegration. Este documento prepara o pedido e os hashes; a publicação depende da conta/desenvolvedor.

## Situação atual

- O RA já tem set da **Pokémon Black Version 2** (game `5853`, 187 conquistas).
- Existe um pedido/tópico recente no fórum da RA para **~Hack~ Pokémon Boundless Black 2** (Nintendo DS), criado em 5/dez/2026. Confira o status antes de abrir outro pedido.
- O Boundless é uma conversão de história/dificuldade com Johto, PWT, DexNav, Ultra Space e novos mapas. Pela regra de hacks do RA, ele provavelmente precisa de **set próprio**, e não de link com o set da Black 2.
- A tradução PT-BR só muda texto (e o header). Pela regra de **translation patches**, ela pode ser adicionada como **hash extra do set do Boundless**, sem set separado, desde que os endereços de memória usados pelas conquistas sejam iguais.

## Hashes

Use sempre a versão **IMWE** da tradução para o RA. A versão **IREO** é só para o FullDex: o header muda o tamanho do save e pode afetar a experiência no emulador do RA.

| Versão | CRC32 | MD5 | SHA1 |
|---|---|---|---|
| Boundless v1.0.9 (normal) | `362B6CC1` | `3fd775dc51bb707c5402ef481b4da4d6` | `991eeed0106c972e325f1da3c90b2760769712ff` |
| Boundless PT-BR v1.0.4 (`IMWE`) | `6DD670ED` | `42e86b58acd651472d866af11572606b` | `096c59afeacd35a97e7f1a6a2b4c048c9a468f78` |
| Boundless PT-BR FullDex (`IREO`) | `DE9B93BB` | `b0fa97b1bd3a18be1d024a195adad053` | `9cf032cf78b0c8e730b2169fed25fc916c55a2ad` |

Tamanho das três: `536870912` bytes.

## Caminho recomendado

1. **Verifique a página do jogo** no RA: procure por `~Hack~ Pokémon Boundless Black 2`. Se ela já existir, não crie outra; use o tópico oficial do jogo.
2. **Peça o hash PT-BR no set do Boundless** (regra de translation patch). O pedido deve informar:
   - que é a tradução PT-BR do Boundless v1.0.9;
   - que o gameplay/memória é o mesmo do Boundless normal;
   - o MD5 `42e86b58acd651472d866af11572606b` e o CRC32 `6DD670ED`;
   - que a versão `IREO` do FullDex **não** deve ser usada no RA.
3. **Se o set do Boundless ainda não existir**, o caminho é:
   - pedir a página do jogo (New Game Page Requests) com os dados abaixo;
   - pedir/autorizar um desenvolvedor para criar o set;
   - desenvolver as conquistas no RAIntegration com o core melonDS, testar e submeter.
4. **Depois do set pronto**, adicionar o hash PT-BR ao mesmo set e testar as conquistas nas duas versões.

## Modelo de pedido (fórum/New Game Page Requests)

```text
Game: ~Hack~ Pokémon Boundless Black 2
System: Nintendo DS
Base game: Pokémon Black Version 2 (USA)
Hack version: v1.0.9
Hack site: https://magickappy.github.io/boundless-black-2/
Hashes:
- Normal: MD5 3fd775dc51bb707c5402ef481b4da4d6 (CRC32 362B6CC1)
- PT-BR translation: MD5 42e86b58acd651472d866af11572606b (CRC32 6DD670ED)

The PT-BR version is a text-only translation patch of the same hack.
Please add its hash to the same set if the memory addresses match.
The IREO/FullDex variant should not be used for RA.
```

## Ideias de conquistas

Só para orientar o set; os endereços e a lógica precisam ser testados no RAIntegration.

- Chegar a Johto.
- Derrotar o primeiro líder de ginásio de Johto.
- Conquistar as 8 insígnias de Johto.
- Vencer a Liga de Johto.
- Vencer um torneio do PWT.
- Usar o DexNav para encontrar um Pokémon escondido.
- Conseguir um Pokémon seguidor.
- Entrar no Ultra Space.
- Completar a Pokédex de uma região.
- Derrotar um líder de ginásio sem nenhum Pokémon desmaiar.
- Terminar a história principal.
- Desafios opcionais (Nuzlocke, monotype etc.) como subset.

## O que falta para publicar

- Conta RA com status de **Achievement Developer**.
- RAIntegration instalado e o core melonDS disponível.
- Um desenvolvedor disposto a criar/testar o set (ou o próprio usuário, seguindo o guia do RA).
- Aprovação do Developer Compliance/QA para o set do hack, se necessário.

## Links

- Guia de hacks: <https://docs.retroachievements.org/guidelines/content/achievements-for-rom-hacks.html>
- Como virar desenvolvedor: <https://docs.retroachievements.org/developer-docs/how-to-become-an-achievement-developer.html>
- Guia de criação: <https://docs.retroachievements.org/developer-docs/getting-started-as-an-achievement-developer.html>
- Set da Black 2: <https://retroachievements.org/game/5853>
