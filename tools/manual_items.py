import json, re, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from config import WORK as BASE
names = [l.strip() for l in open(f'{BASE}/names_item.txt', encoding='utf-8') if l.strip()]
nd = json.load(open(f'{BASE}/name_dicts.json', encoding='utf-8'))
types = dict(nd['type']); types['Fairy'] = 'Fada'
natures = json.load(open(f'{BASE}/manual_ui.json', encoding='utf-8'))

manual = {
'Elixir':'Elixir','Super Repel':'Super Repelente','Up-Grade':'Upgrade','Protector':'Protetor',
'Dowsing MCHN':'Detector','SquirtBottle':'SquirtBottle','Level Ball':'Bola Nível','Casteliacone':'Casteliacone',
'Colress MCHN':'Máquina do Colress','Linking Cord':'Corda de Conexão','Sachet':'Sachê','Whipped Dream':'Sonho Batido',
'Tart Apple':'Maçã Azeda','Sweet Apple':'Maçã Doce','Syrupy Apple':'Maçã Xaroposa','Metal Alloy':'Liga Metálica',
'Auspicious Armor':'Armadura Auspiciosa','Malicious Armor':'Armadura Maliciosa','Ice Stone':'Pedra de Gelo',
'Peat Block':'Bloco de Turfa','Booster Energy':'Energia de Impulso','Black Augurite':'Augurita Negra',
'Cracked Pot':'Pote Rachado','Unremarkable Cup':'Taça Comum','Strawberry Sweet':'Doce de Morango',
'Gimmighoul Coin':'Moeda Gimmighoul','Darkness Scroll':'Pergaminho das Trevas','Ability Capsule':'Cápsula de Habilidade',
'Ability Patch':'Patch de Habilidade','Adamant Crystal':'Cristal Adamante','Lustrous Globe':'Globo Brilhante',
'Rusted Sword':'Espada Enferrujada','Rusted Shield':'Escudo Enferrujado','Wellspring Mask':'Máscara da Nascente',
'Hearthflame Mask':'Máscara da Chama','Cornerstone Mask':'Máscara da Pedra','Teal Mask':'Máscara Turquesa',
'Prison Bottle':'Garrafa Prisão','Terrain Extender':'Extensor de Campo','Reins of Unity':'Rédeas da União',
'Red Nectar':'Néctar Vermelho','Yellow Nectar':'Néctar Amarelo','Pink Nectar':'Néctar Rosa','Purple Nectar':'Néctar Roxo',
'Scroll of Waters':'Pergaminho das Águas','Bottle Cap':'Tampa de Garrafa','Gold Bottle Cap':'Tampa de Garrafa Dourada',
'Assault Vest':'Colete de Assalto','Heavy-Duty Boots':'Botas Reforçadas','Weakness Policy':'Política de Fraqueza',
'Safety Goggles':'Óculos de Segurança','Galarica Cuff':'Bracelete Galarica','Galarica Wreath':'Coroa Galarica',
'Electric Seed':'Semente Elétrica','Psychic Seed':'Semente Psíquica','Misty Seed':'Semente Nebulosa',
'Grassy Seed':'Semente Gramada','Fresh Start Mochi':'Mochi de Recomeço','Rock Star Costume':'Fantasia de Estrela do Rock',
'Belle Costume':'Fantasia de Bela','Pop Star Costume':'Fantasia de Pop Star','Ph.D. Costume':'Fantasia de Doutor',
'Libre Costume':'Fantasia de Luta Livre','Ultranecrozium Z':'Ultranecrozium Z','Inf. Rare Candy':'Doce Raro Infinito',
'Lumiose Galette':'Galette de Lumiose','Key Stone':'Pedra-Chave',"Oak's Letter":'Carta do Oak',
'Mt. Silver Pass':'Passe do Monte Silver','Old Sea Map':'Mapa do Mar Antigo',
'Charizardite X':'Charizardita X','Charizardite Y':'Charizardita Y','Pixie Plate':'Placa da Fada',
'N-Solarizer':'N-Solarizador','N-Lunarizer':'N-Lunarizador',
}
overrides = {
'Blastoisinite':'Blastoisita','Mewtwonite X':'Mewtwonita X','Mewtwonite Y':'Mewtwonita Y',
'Garchompite':'Garchompita','Latiasite':'Latiasita','Latiosite':'Latiosita','Diancite':'Diancita',
'Clefablite':'Clefablita','Starminite':'Starminita','Dragoninite':'Dragoninita','Meganiumite':'Meganiumita',
'Feraligite':'Feraligita','Skarmorite':'Skarmorita','Heatranite':'Heatranita','Darkranite':'Darkranita',
'Emboarite':'Emboarita','Excadrite':'Excadrita','Scolipite':'Scolipita','Scraftinite':'Scraftinita',
'Eelektrossite':'Eelektrossita','Chandelurite':'Chandelurita','Chesnaughtite':'Chesnaughtita',
'Delphoxite':'Delphoxita','Greninjite':'Greninjita','Pyroarite':'Pyroarita','Floettite':'Floettita',
'Malamarite':'Malamarita','Barbaracite':'Barbaracita','Dragalgite':'Dragalgita','Hawluchanite':'Hawluchanita',
'Zygardite':'Zygardita','Drampanite':'Drampanita','Zeraorite':'Zeraorita','Falinksite':'Falinksita',
'Raichunite X':'Raichunita X','Raichunite Y':'Raichunita Y','Chimechite':'Chimechita','Absolite Z':'Absolita Z',
'Staraptite':'Staraptita','Garchompite Z':'Garchompita Z','Lucarionite Z':'Lucarionita Z','Golurkite':'Golurkita',
'Meowsticite':'Meowsticita','Crabominite':'Crabominita','Golisopite':'Golisopita','Magearnite':'Magearnita',
'Scovillainite':'Scovillainita','Baxcalibrite':'Baxcalibrita','Tatsugirinite':'Tatsugirinita',
'Glimmoranite':'Glimmoranita','Terapagosite':'Terapagosite',
'Pikachunite G':'Pikachunita G','Machampite G':'Machampita G','Snorlaxite G':'Snorlaxita G',
'Eeveeite G':'Eeveeita G','Charizardite G':'Charizardita G','Butterfreeite G':'Butterfreeita G',
'Venusaurite G':'Venusaurita G','Blastoisinite G':'Blastoisita G','Meowthite G':'Meowthita G',
'Gengarite G':'Gengarita G','Kinglerite G':'Kinglerita G','Laprasite G':'Laprasita G','Garbodorite G':'Garbodorita G',
'Melmetalite G':'Melmetalita G','Rillaboomite G':'Rillaboomita G','Cinderacite G':'Cinderacita G',
'Inteleonite G':'Inteleonita G','Corviknightite G':'Corviknightita G','Orbeetlite G':'Orbeetlita G',
'Drednawite G':'Drednawita G','Coalossalite G':'Coalossalita G','Sandacondite G':'Sandacondita G',
'Hatterenite G':'Hatterenita G','Duraludonite G':'Duraludonita G','Centiskorchite G':'Centiskorchita G',
'Grimmsnarlite G':'Grimmsnarlita G','Copperajite G':'Copperajita G','Toxtricite G':'Toxtricita G',
'Urshifite G':'Urshifita G','Alcremite G':'Alcremita G',
}

def translate(name):
    if name in manual:
        return manual[name]
    if name in overrides:
        return overrides[name]
    if name.endswith(' Mint'):
        nat = name[:-5]
        return 'Menta ' + natures.get(nat, nat)
    if name.endswith(' Memory'):
        typ = name[:-7]
        return 'Memória de ' + types.get(typ, typ)
    if name.endswith('ite'):
        return name[:-3] + 'ita'
    if name.endswith('ite G'):
        return name[:-5] + 'ita G'
    return None

out = {}
missing = []
for n in names:
    t = translate(n)
    if t is None:
        missing.append(n)
    else:
        out[n] = t
print('mapped', len(out), 'missing', len(missing))
for m in missing: print('  MISSING', m)
json.dump(out, open(f'{BASE}/manual_items.json','w',encoding='utf-8'), ensure_ascii=False, indent=1)
