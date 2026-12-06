# v1.0.6 — Frases dos pedestres de Castelia

Os NPCs que ficam correndo pelas ruas de Castelia City agora têm falas customizadas. O banco é o mesmo para todos os pedestres da cidade, então as frases aparecem aleatoriamente em qualquer rua.

## O que mudou

As 24 falas curtas de `game f209` (as entradas `e34`–`e57`, onde ficavam “Ai!”, “Olá!”, “Desculpe.” etc.) foram trocadas por:

- “Tenho que jogar LoL”
- “Jogo do Mengão já vai começar”
- “Lucas Alves”
- “O meme)”
- “Tô em cima da hora!”
- “Como assim, já são 9h?!”
- “Opa, tudo bem? Tô na correria!”
- “Perdi a hora!”
- “Ai, meu joelho!”
- “Oi! Tô na correria, depois converso!”
- “Ai, meu pé!”
- “Fome... cadê o café?”
- “Um, dois, três... corre!”
- “O que é isso, meu Deus?”
- “Como vai? Tô indo pro trampo!”
- “Lalala... não quero trabalhar.”
- “Yujuuu, sexta-feira!”
- “Agora não, tô correndo!”
- “Sai da frente, tô correndo!”
- “Mmm... café.”
- “Espere! Meu café!”
- “Fiiiuuu! Chegando!”
- “Mais rápido, pessoal!”
- “Ha, ha, ha... o chefe não viu.”

## Sobre o “atrasado(a)”

O banco dos pedestres é compartilhado: a mesma fala pode ser usada por homem ou mulher, e o texto não tem um campo de gênero. Por isso, em vez de “atrasado(a)” (ou arriscar “atrasada” na boca de um NPC masculino), usei formas neutras: **“Tô em cima da hora!”**, **“Tô na correria!”** e **“Perdi a hora!”**. Nenhum “(a)” aparece no jogo.

Se quiser “atrasado”/“atrasada” de verdade, seria necessário separar os NPCs por gênero nos scripts do mapa — dá para fazer, mas é uma alteração maior.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `D1E5D2FA` | `16205979e8acd9ce58801b9fd51a90bb415016c8ffdc173035c5ffdfd927186e` |
| ROM PT-BR + header FullDex (`IREO`) | `62A831AC` | `57bc8fb676fded84acc4d2ffb677ae8f208237319a7f90742f90c3f428649fc1` |
| Patch de tradução | `34D45A3E` | `2d90db65af10ecbe757878c228a76eded610a6b033fbb63f8ea93a1427f88e92` |
| Patch FullDex | `511B37DD` | `333c1485464489c4c497af9a05d59254a73a0f8c2fbce16c98c6bc17314b174c` |

## Download e ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução **v1.0.6** → ROM PT-BR (`D1E5D2FA`, header `IMWE`).
4. **Opcional, para FullDex:** patch FullDex **v1.0.6** → ROM com header `IREO` (`62A831AC`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

Os patches substituem os das versões anteriores. Quem já aplicou uma versão antiga precisa reaplicar o patch de tradução **sobre a ROM do hack** (não sobre a ROM já traduzida) e, se usar FullDex, o patch de header novo.

## Notas

- O save não muda e continua compatível.
- As frases são compartilhadas por todos os pedestres de Castelia; não são por rua específica.
- Se quiser trocar/adicionar alguma frase, é só pedir.

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
