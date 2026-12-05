#!/usr/bin/env python3
"""Correções v1.0.3: espanhol visível e português europeu.

Lê work/final_entries.jsonl (base v1.0.2) e escreve
work/final_entries_v3.jsonl, preservando comandos e quebras de linha.
"""

import json
import os

BASE = r'D:\Games\Nintendo\Nintendo DS\Projetos\Boundless Black 2\Dev\ptbr\work'
SRC = os.path.join(BASE, 'final_entries.jsonl')
DST = os.path.join(BASE, 'final_entries_v3.jsonl')

# Substituições seguras, aplicadas dentro de cada trecho de texto (sem tocar
# nos comandos [F000...] nem nas quebras [N]/[FFFF]).
GLOBAL = [
    # PT-PT -> PT-BR
    ('poderá', 'pode'), ('Poderá', 'Pode'),
    ('poderão', 'podem'), ('Poderão', 'Podem'),
    ('podes', 'pode'), ('Podes', 'Pode'),
    ('equipa', 'equipe'), ('Equipa', 'Equipe'),
    ('equipas', 'equipes'), ('Equipas', 'Equipes'),
    ('pontuación', 'pontuação'), ('Pontuación', 'Pontuação'),
    ('utilizador', 'usuário'), ('Utilizador', 'Usuário'),
    ('pastelaria', 'confeitaria'), ('Pastelaria', 'Confeitaria'),
    ('mercer', 'mercê'), ('Mercer', 'Mercê'),
    ('encontra-se a salvo', 'está a salvo'),
    ('Encontra-se a salvo', 'Está a salvo'),
    ('de modo que', 'então'), ('De modo que', 'Então'),
    ('espectáculo', 'espetáculo'), ('Espectáculo', 'Espetáculo'),
    ('rápidamente', 'rapidamente'), ('Rápidamente', 'Rapidamente'),
    ('sondagens', 'pesquisas'), ('Sondagens', 'Pesquisas'),
    ('ás vezes', 'às vezes'), ('Ás vezes', 'Às vezes'),
    ('fossémos', 'fôssemos'), ('Fossémos', 'Fôssemos'),
    ('pasteis', 'pastéis'), ('Pasteis', 'Pastéis'),
    ('meu irmãos', 'meus irmãos'),
    # Espanhol -> português
    ('Unión', 'União'), ('unión', 'união'),
    ('algunas', 'algumas'), ('Algunas', 'Algumas'),
    ('Ahora', 'Agora'), ('ahora', 'agora'),
    ('trabajo', 'trabalho'), ('Trabajo', 'Trabalho'),
    ('rango', 'rank'), ('Rango', 'Rank'),
    ('puedes', 'pode'), ('Puedes', 'Pode'),
    ('pueden', 'podem'), ('Pueden', 'Podem'),
    ('puedo', 'posso'), ('Puedo', 'Posso'),
    ('puede', 'pode'), ('Puede', 'Pode'),
    ('hacer', 'fazer'), ('Hacer', 'Fazer'),
    ('hacen', 'fazem'), ('Hacen', 'Fazem'),
    ('hace', 'faz'), ('Hace', 'Faz'),
    ('tienen', 'têm'), ('Tienen', 'Têm'),
    ('tienes', 'tem'), ('Tienes', 'Tem'),
    ('tiene', 'tem'), ('Tiene', 'Tem'),
    ('más', 'mais'), ('Más', 'Mais'),
    ('también', 'também'), ('También', 'Também'),
    ('usted', 'você'), ('Usted', 'Você'),
    ('apartir', 'a partir'), ('Apartir', 'A partir'),
    ('enquente', 'enquete'), ('Enquente', 'Enquete'),
    ('defesivos', 'defensivos'), ('Defesivos', 'Defensivos'),
    ('auténtica', 'autêntica'), ('Auténtica', 'Autêntica'),
    ('prodigio', 'prodígio'), ('Prodigio', 'Prodígio'),
    ('passáro', 'pássaro'), ('Passáro', 'Pássaro'),
    ('estavaaqui', 'estava aqui'), ('Estavaaqui', 'Estava aqui'),
    ('Vocêpode', 'Você pode'),
    ('caixade', 'caixa de'), ('Caixade', 'Caixa de'),
    ('missã a', 'missão da'), ('Missã a', 'Missão da'),
    ('estudio', 'escritório'), ('Estudio', 'Escritório'),
    ('MOVER RELEARRENTE', 'REAPRENDER'),
    ('Mover Relearrente', 'Reaprender'),
]

# Correções por entrada (aplicadas antes das globais).
ENTRY = {
    ('game', 51, 349): [
        ('Con cada rango nuevo, puedes', 'A cada novo rank, você pode'),
        ('encargarte de más sondeos', 'ficar responsável por mais sondagens'),
        ('Fala com o Diretor', 'Fale com o Diretor'),
        ('sondagens', 'pesquisas'),
    ],
    ('game', 51, 259): [
        ('Apartir de agora, podes dedicar-se', 'A partir de agora, fique à vontade'),
        ('a questionar sobre o que você quer saber.', 'para perguntar o que quiser.'),
        ('Continuo contando contigo!', 'Tenho grandes esperanças no seu futuro!'),
    ],
    ('game', 51, 268): [
        ('enquente', 'enquete'),
    ],
    ('game', 51, 278): [
        ('a está enquete', 'esta enquete'),
    ],
    ('game', 13, 37): [
        ('E a resposta esta... incorreta!', 'E a resposta está... incorreta!'),
    ],
    ('game', 23, 22): [
        ('encontra-se a', 'fica a'),
        ('estudio da', 'escritório da'),
        ('conservadora', 'curadora'),
        ('De qualquer forma, Lenora sonhava', 'Aliás, Lenora já foi'),
        ('ser Líder de Ginásio no passado.', 'Líder de Ginásio.'),
    ],
    ('game', 73, 10): [
        ('espectáculo', 'espetáculo'),
    ],
    ('game', 86, 40): [
        ('mercer', 'mercê'),
    ],
    ('game', 198, 24): [
        ('Qual filmes', 'Que filmes'),
    ],
    ('game', 198, 43): [
        ('criança prodigio', 'criança prodígio'),
        ('auténtica', 'autêntica'),
        ('estão a anos luz', 'estão a anos-luz'),
        ('Por não', 'Sem'),
        ('falar de que', 'falar que'),
    ],
    ('game', 198, 44): [
        ('criança prodigio', 'criança prodígio'),
        ('auténtica', 'autêntica'),
        ('estão a anos luz', 'estão a anos-luz'),
        ('Por não', 'Sem'),
        ('falar de que', 'falar que'),
        ('Desculpe-me, eu sou sua gerente, mas', 'Desculpe, sou a empresária dela e'),
        ('também ás vezes faço-me de intérprete.', 'às vezes também faço de intérprete.'),
    ],
    ('game', 552, 0): [
        ('Si não ovirem o tocar do sino', 'Se não ouvirem o sino tocar'),
        ('não poderão', 'não vão poder'),
    ],
    ('game', 415, 30): [
        ('estavaaqui', 'estava aqui'),
    ],
    ('game', 419, 0): [
        ('podes', 'pode'),
        ('passáro', 'pássaro'),
        ('Ás vezes', 'Às vezes'),
        ('topar', 'encontrar'),
    ],
    ('game', 412, 6): [
        ('missã a qual', 'missão da qual'),
        ('podes', 'pode'),
        ('por isso que não pode', 'por isso não pode'),
    ],
    ('game', 60, 3): [
        ('items', 'itens'),
        ('não se ver', 'não se veem'),
    ],
    ('game', 67, 14): [
        ('podes', 'pode'),
        ('poderá', 'pode'),
        ('tua', 'sua'),
        ('utilize', 'usa'),
        ('não tem que', 'não precisa'),
    ],
    ('game', 675, 44): [
        ('videos', 'vídeos'),
        ('pode-se buscar', 'pode buscar'),
        ('assinado um número', 'assinado com um número'),
        ('que publique', 'que publicar'),
        ('terá assinado', 'terá um'),
    ],
    ('game', 468, 47): [
        ('pontuación', 'pontuação'),
        ('items', 'itens'),
        ('tem que', 'precisa'),
    ],
    ('sys', 73, 150): [
        ('caixade', 'caixa de'),
        ('Vocêpode', 'Você pode'),
    ],
    ('sys', 439, 45): [
        ('utilizador', 'usuário'),
        ('consola', 'console'),
        ('guardados', 'salvos'),
        ('nãocoincidem', 'não coincidem'),
    ],
    ('sys', 381, 105): [
        ('Me alegra ter batalhado contigo e pulido minha técnica. Eu estou muito agradecida.',
         'Fico feliz por ter batalhado com você e aprimorado minha técnica. Sou muito grata.'),
    ],
    ('sys', 381, 622): [
        ('pequenino', 'pequeno'),
        ('Conto contigo', 'Conto com você'),
    ],
    ('sys', 381, 625): [
        ('pequenino', 'pequeno'),
        ('Conto contigo', 'Conto com você'),
    ],
    ('sys', 381, 628): [
        ('pequenino', 'pequeno'),
        ('Conto contigo', 'Conto com você'),
    ],
    ('sys', 470, 52): [('Gato Araña', 'Gato-Aranha')],
    ('sys', 470, 80): [('Ermitaño', 'Eremita')],
    ('sys', 470, 107): [('Puñetazo', 'Soco')],
    ('sys', 470, 368): [('Mar Del Sur', 'Mar do Sul')],
}

# Xtransceiver (sys 384): correções de frases recorrentes.
XTRANS = [
    ('me encantaria', 'eu adoraria'),
    ('me surpreendí', 'me surpreendi'),
    ('falavámos', 'falávamos'),
    ('iría', 'iria'),
    ('travesos', 'travessos'),
    ('cíumes', 'ciúmes'),
    ('meus irmãos pequenos', 'meus irmãos menores'),
    ('meu irmãos pequenos', 'meus irmãos menores'),
    ('meus compañeiros', 'meus companheiros'),
    ('agradecer em pessoa', 'agradecer pessoalmente'),
    ('o que acha', 'o que você acha'),
    ('Me caiu outro grátis', 'Ganhei outro de graça'),
    ('Se eu tivesse como encontrar contigo', 'Se eu pudesse te encontrar'),
    ('Me desculpe por que me chamou', 'Desculpe por ter me chamado'),
    ('quando não tocava', 'quando não era hora'),
    ('não tocava', 'não era hora'),
    ('Estava falando sozinho', 'Estava falando sozinha'),
    ("Tenh'", 'Tenho '),
    ('ai ouvir tua voz', 'ao ouvir sua voz'),
    ('Eu corri porque', 'Eu vim correndo porque'),
    ('não vou conectar a imagem', 'não vou ligar a imagem'),
    ('Se não fosse porque estou falando', 'Se não estivesse falando'),
    ('Se não fosse porque tenho que trabalhar', 'Se não fosse o trabalho'),
    ('eu o teria dado de presente', 'eu teria dado de presente'),
    ('um de meus companheiros', 'um dos meus companheiros'),
    ('por erro', 'por engano'),
    ('fossémos', 'fôssemos'),
    ('pasteis', 'pastéis'),
    ('Nunca havia provado', 'Nunca tinha provado'),
    ('pode-se usar', 'pode ser usado'),
]


def replace_segment(segment, replacements):
    for old, new in replacements:
        segment = segment.replace(old, new)
    return segment


def fix_raw(raw, replacements):
    out = []
    segment = []

    def flush():
        if segment:
            text = ''.join(segment)
            out.extend(ord(ch) for ch in replace_segment(text, replacements))
            segment.clear()

    for c in raw:
        if c >= 0xF000 or c in (0xFFFE, 0xFFFF):
            flush()
            out.append(c)
        else:
            segment.append(chr(c))
    flush()
    return out


def main():
    rows = [json.loads(line) for line in open(SRC, encoding='utf-8')]
    changed = 0
    by_file = {}

    for row in rows:
        key = (row['narc'], row['file'], row['entry'])
        reps = list(ENTRY.get(key, []))
        if row['narc'] == 'sys' and row['file'] == 384:
            reps += XTRANS
        reps += GLOBAL
        new_raw = fix_raw(row['raw'], reps)
        if new_raw != row['raw']:
            row['raw'] = new_raw
            changed += 1
            by_file[(row['narc'], row['file'])] = by_file.get((row['narc'], row['file']), 0) + 1

    with open(DST, 'w', encoding='utf-8', newline='\n') as f:
        for row in rows:
            f.write(json.dumps(row, ensure_ascii=False) + '\n')

    print('changed', changed)
    for k, v in sorted(by_file.items(), key=lambda kv: -kv[1])[:20]:
        print(' ', k, v)
    print('wrote', DST)


if __name__ == '__main__':
    main()
