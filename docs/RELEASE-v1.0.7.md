# v1.0.7 — Mais frases dos pedestres de Castelia

Segunda rodada de frases dos pedestres de Castelia City, agora com referências de K-pop e memes.

## Novas falas

- “Ele vai roubar meu botijão...”
- “You're under arrest...” (ILLIT — *You're Under Arrest*)
- “Fancy... you” (TWICE — *Fancy*)
- “Ddi-ro-ri” (MEOVV)
- “NMIXX, CHANGE UP!”
- “Lucas Alves O meme” (uma linha só; coube)
- “Eles estão de olho em nós”
- “Candy pink magic hole flip phone” (KiiiKiii — a versão completa com “na eotteokae” não cabia; usei a curta, como você autorizou)
- “Quero cagar...”
- “Quero goonar...”
- “Unabomber meu herói”
- “Faz o L”
- “Flip-flop, party's up” (KiiiKiii)
- “Pop off, pop off, flipsy, baby” (KiiiKiii)
- “KiiiKiii bring you magic”
- “Tenho que jogar LoL”
- “Jogo do Mengão já vai começar”
- “Tô em cima da hora!”
- “Tô na correria!”
- “Perdi a hora!”
- “Ai, meu joelho!”
- “Fome... cadê o café?”
- “Yujuuu, sexta-feira!”
- “Ha, ha, ha... o chefe não viu.”

## Observações

- O banco é compartilhado por todos os pedestres de Castelia; as frases aparecem aleatoriamente em qualquer rua.
- “Lucas Alves O meme” ficou em uma linha só porque coube. Se um dia não couber, a alternativa é separar em “Lucas Alves” e “O meme”.
- As falas de “atrasado” continuam neutras (“Tô em cima da hora!”, “Tô na correria!”, “Perdi a hora!”), sem “(a)”.
- Se alguma referência não aparecer no jogo, pode ser o limite de largura/fonte; me avise que eu ajusto.

## Checksums

| Item | CRC32 | SHA256 |
|---|---|---|
| ROM PT-BR (`IMWE`) | `99CDDCB4` | `3555a4dd27bcd4ddcd94f6ab9261c8d1d4d534e501d741de05a1cf3ad5d3a413` |
| ROM PT-BR + header FullDex (`IREO`) | `2A803FE2` | `a333a1abb7edab1050ea8243bfc58b0b0ecd66c10df368781756a394b45574b2` |
| Patch de tradução | `BD12FB25` | `125f65de081ab18c8c5e9ea08a98af7f79e17194f42e72d35ebd6b9d9c39384a` |
| Patch FullDex | `A9B048C0` | `1051572720d0350220326ebc0a911c45b60f8dc5cdaa9e6ac8f0e689d22685ed` |

## Download e ordem de aplicação

1. ROM limpa de **Pokémon Black 2 (USA)**.
2. Patch oficial do **Boundless v1.0.9** → Boundless Black 2 v1.0.9 (`362B6CC1`).
3. Patch de tradução **v1.0.7** → ROM PT-BR (`99CDDCB4`, header `IMWE`).
4. **Opcional, para FullDex:** patch FullDex **v1.0.7** → ROM com header `IREO` (`2A803FE2`).
5. **Opcional, para FullDex:** feche o FullDex e rode `python tools/fulldex_fix.py --exe "Pokemon Fulldex.exe"` para usar save de 1 MB.

Os patches substituem os das versões anteriores. Quem já aplicou uma versão antiga precisa reaplicar o patch de tradução **sobre a ROM do hack** (não sobre a ROM já traduzida) e, se usar FullDex, o patch de header novo.

## Notas

- O save não muda e continua compatível.
- O aviso “This Save Has A Problem” do FullDex continua cosmético; clique em **Play Anyway**.

## Créditos

- Hack: magickappy e equipe de Boundless Black 2.
- Tradução base PT-BR: Zambrakas (2015).
- Conteúdo novo, adaptação e montagem: projeto Boundless Black 2 PT-BR.
- FullDex: mamesj.
