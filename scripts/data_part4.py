# Part 4 of 4: Heroes 34-44

HEROES_PART_4 = [{'slug': 'sinclair',
  'name': 'Sinclair',
  'medieval_title': 'O Casal no Manequim Amaldiçoado',
  'quote': "Henry: 'Solte o cajado, querida, você está errando!' — Savannah: 'Cale a boca e segure o chapéu antes que "
           "nos transformem em lenha!'",
  'image': 'assets/images/heroes/sinclair.png',
  'faction': 'Corte Carmesim',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Ilusionista', 'Duas Almas', 'Maldição'],
  'lore_original': 'Henry e Savannah Sinclair eram mágicos de palco casados cujas almas foram ligadas por um místico '
                   'de sangue e aprisionadas juntas dentro de um único corpo de manequim após um acidente fatal de '
                   'espetáculo.\n'
                   '\n'
                   'Eles se detestam ferozmente enquanto dividem o mesmo corpo, são aconselhados por Dynamo a fazer '
                   'terapia, recebem simpatia de Holliday pelo divórcio, elogios de Mirage e Mo & Krill, e uma oferta '
                   'de Venator para separar suas almas.',
  'lore_medieval': 'Dois ilusionistas de teatro real cuja ambição acabou em tragédia: um pacto rompido fundiu as almas '
                   'de Henrique e Savana dentro de um manequim articulado de madeira laqueada vestido com cartola e '
                   'fraque.\n'
                   '\n'
                   'Vivem discutindo em voz alta enquanto fazem truques impressionantes, transformando guardas em '
                   'coelhos e invocando um assistente espectral para atacar pelo flanco — desesperados por um '
                   'exorcista ou ritual que devolva um corpo a cada um.',
  'connections': [{'target_slug': 'venator',
                   'relation_type': 'Promessa Arriscada',
                   'description': 'Padre Venator ofereceu separar suas almas por rito sagrado — embora ambos temam que '
                                  'o preço seja a morte de um deles.'},
                  {'target_slug': 'dynamo',
                   'relation_type': 'Conselheiro Improvável',
                   'description': 'Dynamo insiste que, antes de desfazer a maldição, os dois precisam aprender a '
                                  'conversar sem gritar.'},
                  {'target_slug': 'holliday',
                   'relation_type': 'Empatia Conjugal',
                   'description': 'A xerife entende melhor do que ninguém a dor de um casamento que virou prisão.'},
                  {'target_slug': 'baba',
                   'relation_type': 'Crítica Ácida',
                   'description': 'Baba não se impressiona nem um pouco com os truques de cartola do casal.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Suporte (Support)',
                  'description': 'Um manequim articulado de cartola e olhos brilhantes onde duas vozes brigam a cada '
                                 'gesto mágico.',
                  'motives_tactics': 'Confundir o campo com projéteis duplos, transformar ameaças em coelhos '
                                     'inofensivos e copiar os golpes mais fortes dos próprios inimigos.',
                  'difficulty': 14,
                  'threshold_major': 9,
                  'threshold_severe': 19,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Descargas de Varinha & Cartola',
                  'weapon_range': 'Distante',
                  'weapon_damage': '2d6+4 mág.',
                  'experiences': [{'label': 'Ilusionismo Teatral', 'bonus': 4},
                                  {'label': 'Discussão de Casal', 'bonus': 2}],
                  'features': [{'name': 'Raio Atormentador',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Vexing Bolt',
                                'text': 'Dispara um projétil arcano curvo em alcance Distante (2d8+3 mágico; ganha '
                                        '+1d6 se o alvo estiver em alcance Distante). Sempre que ativo, o Assistente '
                                        'Espectral dispara outro raio simultâneo.'},
                               {'name': 'Assistente Espectral',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Spectral Assistant',
                                'text': 'Invoca um espectro de cartola em alcance Próximo que repete ataques à '
                                        'distância; como Reação (1 Estresse), Sinclair pode trocar instantaneamente de '
                                        'posição com o Assistente.'},
                               {'name': 'Feitiço Lagomórfico',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Rabbit Hex',
                                'text': 'Transforma até dois alvos em alcance Próximo em coelhos fofos e frágeis até o '
                                        'fim da próxima ação deles (não podem atacar nem lançar magias; Teste Instinto '
                                        '14 evita).'},
                               {'name': 'Participação do Público',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Audience Participation',
                                'text': 'Rouba e conjura imediatamente uma versão mágica do último ataque ou poder '
                                        'especial usado por um PJ ou inimigo na cena, com dano total de 2d10+4.'}]},
  'gm_observations': {'non_combat_use': 'NPC incrível para festas nobres ou feiras no Nível 1! Apresentam um show '
                                        'ilusionista com diálogos cômicos de briga interna e depois pedem '
                                        'discretamente aos PJs para achar o místico que os amaldiçoou.',
                      'world_hooks': ["O 'divórcio mágico' exige que os dois concordem em uma única coisa ao mesmo "
                                      'tempo — o que quase nunca acontece.',
                                      'O assistente espectral pode ser a alma de um terceiro aprendiz esquecido no '
                                      'teatro.'],
                      'encounter_tip': 'Interprete as duas vozes alternando frases na mesma cena! Feitiço Lagomórfico '
                                       'gera risadas e tensão imediatas na mesa.'}},
 {'slug': 'solomon',
  'name': 'Solomon',
  'medieval_title': 'O Mestre do Tabuleiro da Praça',
  'quote': 'Pressa é coisa de peão que não enxerga três jogadas à frente. Sente-se, jovem — as brancas são suas.',
  'image': 'assets/images/heroes/solomon.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Estrategista', 'Xadrez', 'Mentor'],
  'lore_original': 'Um jogador de xadrez tranquilo do Central Park que oferece conselhos sábios a moradores, '
                   'criminosos e magnatas igualmente. Está em paz com sua vida e não teme a morte.\n'
                   '\n'
                   'É velho amigo de Baba, Bebop, Miss Shelly e Celeste; conhece a verdadeira natureza de The Doorman; '
                   'aconselha McGinnis quando visita o parque e venceu Billy numa aposta de xadrez.',
  'lore_medieval': 'Um senhor sereno de manto simples que passa as tardes diante de um tabuleiro de pedra na praça '
                   'central. Reis, ladrões, artífices e bruxas sentam diante dele em busca de perspectiva antes de '
                   'tomar decisões que mudam o reino.\n'
                   '\n'
                   'Quando forçado a defender os inocentes da praça, as peças entalhadas de seu tabuleiro crescem em '
                   'mármore vivo — bispos, cavalos, torres e uma rainha implacável que executa tiranos.',
  'connections': [{'target_slug': 'the-doorman',
                   'relation_type': 'Verdade Conhecida',
                   'description': 'É um dos raros mortais que reconhecem a natureza cósmica do Porteiro da Estalagem.'},
                  {'target_slug': 'baba',
                   'relation_type': 'Companheiro de Praça',
                   'description': 'Divide a sombra dos mesmos carvalhos com Baba há mais tempo do que os registros da '
                                  'cidade.'},
                  {'target_slug': 'mcginnis',
                   'relation_type': 'Confidente Técnico',
                   'description': 'Ouve os desabafos de McGinnis sobre as exigências impossíveis da Casa Fairfax.'},
                  {'target_slug': 'billy',
                   'relation_type': 'Partida Inesquecível',
                   'description': 'Deu um xeque-mate limpo em Billy — que jura até hoje ter sido vítima de trapaça.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Líder (Leader)',
                  'description': 'Um ancião sereno com um tabuleiro de xadrez de mármore cujas peças levitam ao '
                                 'estalar de seus dedos.',
                  'motives_tactics': 'Posicionar peças no campo antes do confronto, proteger aliados com cavaleiros de '
                                     'pedra e encerrar batalhas com a Rainha.',
                  'difficulty': 17,
                  'threshold_major': 17,
                  'threshold_severe': 32,
                  'hp': 7,
                  'stress': 6,
                  'atk_bonus': 3,
                  'weapon_name': 'Peças de Mármore Arcano',
                  'weapon_range': 'Distante',
                  'weapon_damage': '3d8+4 mág.',
                  'experiences': [{'label': 'Sabedoria Estratégica', 'bonus': 5},
                                  {'label': 'Leitura de Intenções', 'bonus': 4}],
                  'features': [{'name': 'Preparar Bispo',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Setup Bishop',
                                'text': 'Coloca um Bispo de mármore em um ponto do campo (alcance Distante). Como ação '
                                        'livre depois, dispara-o em diagonal causando 3d6+3 de dano mágico e '
                                        'lentidão.'},
                               {'name': 'Cavalo do Rei',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Kingside Knight',
                                'text': 'Concede a um aliado em alcance Próximo uma armadura de mármore (absorve 1d10 '
                                        'de dano) e um salto livre em L para escapar de cercos.'},
                               {'name': 'Torres Dobradas',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Rook Battery',
                                'text': 'Dispara duas Torres deslizantes que ricocheteiam em paredes e se dividem em '
                                        'ângulo reto, causando 3d8+3 de dano e Imobilizando quem for encurralado.'},
                               {'name': 'Desenvolver Rainha',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Develop Queen',
                                'text': 'Uma Rainha colossal de obsidiana desaba sobre alcance Distante causando '
                                        '3d12+5 de dano mágico em cruz e executando alvos feridos com 1 PV '
                                        'restante.'}]},
  'gm_observations': {'non_combat_use': 'O grande conselheiro neutro da campanha desde o Nível 1! Sempre que os '
                                        'jogadores estiverem perdidos sobre qual facção apoiar, podem jogar uma '
                                        'partida com Solomon na praça para ouvir perguntas certas.',
                      'world_hooks': ['Cada peça do tabuleiro dele representa uma figura real poderosa no seu mundo — '
                                      'e uma peça branca desapareceu ontem.',
                                      'Solomon sabe que vai morrer em breve, mas espera treinar um sucessor antes de '
                                      'encerrar seu último jogo.'],
                      'encounter_tip': 'Solomon só luta para defender inocentes ou testar discípulos sem intenção '
                                       'letal; prefira usar suas peças para prender inimigos em formação de xadrez.'}},
 {'slug': 'venator',
  'name': 'Venator',
  'medieval_title': 'O Inquisidor de São Bento',
  'quote': 'A misericórdia de Deus é infinita. A minha acaba onde começa o pacto com o demônio.',
  'image': 'assets/images/heroes/venator.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Inquisidor', 'Caçador', 'Fogo Sagrado'],
  'lore_original': 'Padre Quinn Rourke, sacerdote irlandês exterminador de monstros sancionado pelo Vaticano, membro '
                   'dos Venadores de São Bento.\n'
                   '\n'
                   'Enfrentou um incidente sombrio ao lado de Abrams, abomina Calico, jurou destruir Lady Geist e '
                   'Oathkeeper, duvida de Shiv, odeia visceralmente Drifter, ora ao lado de Holliday, sente o poder '
                   'antigo de The Doorman e ofereceu separar as almas de Sinclair.',
  'lore_medieval': 'Um clérigo guerreiro de batina blindada, rosário de prata e besta pesada carregada com estacas '
                   'consagradas pela Catedral Suprema. Onde outros padres apenas rezam contra trevas, Venator entra '
                   'nas criptas com fogo sagrado e aço.\n'
                   '\n'
                   'Seu zelo absoluto faz dele um aliado implacável contra demônios e vampiros — mas se algum '
                   'personagem do grupo carregar sangue amaldiçoado ou pacto sombrio, o inquisidor vira o antagonista '
                   'mais temido do reino.',
  'connections': [{'target_slug': 'lady-geist',
                   'relation_type': 'Alvo de Expurgo',
                   'description': 'Conhece o pacto demoníaco de Lady Geist e espera a ordem ou brecha certa para '
                                  'executá-la.'},
                  {'target_slug': 'drifter',
                   'relation_type': 'Ódio Cruzado',
                   'description': 'Considera o vampiro feral uma abominação ambulante que zomba de tudo o que é '
                                  'sagrado.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Camarada de Trincheira',
                   'description': 'Lutou lado a lado com Abrams em um caso sombrio; confia no coração dele apesar do '
                                  'sangue infernal.'},
                  {'target_slug': 'holliday',
                   'relation_type': 'Confessor de Fé',
                   'description': 'Acompanha as orações da xerife Holliday pelos mortos da fronteira.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Solo',
                  'description': 'Um sacerdote blindado de olhar severo, segurando uma besta pesada e estacas '
                                 'consagradas em chama branca.',
                  'motives_tactics': 'Fechar rotas de fuga com armadilhas rúnicas, queimar heréticos com fogo sagrado '
                                     'e finalizar alvos amaldiçoados com a terceira estaca.',
                  'difficulty': 18,
                  'threshold_major': 19,
                  'threshold_severe': 35,
                  'hp': 10,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Besta-Escopeta Consagrada',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '3d10+4 fís.',
                  'experiences': [{'label': 'Exorcismo e Doutrina', 'bonus': 4},
                                  {'label': 'Caça Inquisitorial', 'bonus': 4}],
                  'features': [{'name': 'Implacável (2)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Venator pode receber foco até 2 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Granada da Consagração',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Consecrating Grenade',
                                'text': 'Lança frasco de óleo bento que ricocheteia e explode em fogo branco em '
                                        'alcance Distante (3d8+3 mágico). Alvos queimando irradiam dano sagrado para '
                                        'aliados adjacentes.'},
                               {'name': 'Tiro de Escopeta',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Gutshot',
                                'text': 'Dispara tiro pesado à queima-roupa em alcance Muito Próximo empurrando o alvo '
                                        '(3d8+4 de dano físico); se colidir contra parede ou pilar, sofre +1d8 extra e '
                                        'fica Atordoado.'},
                               {'name': 'Armadilha Santa',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Hex-Lined Snap Trap',
                                'text': 'Arma no chão em alcance Próximo um cepo consagrado com runas invisíveis: o '
                                        'primeiro inimigo que pisar sofre 3d8+2 de dano mágico e fica Imobilizado.'},
                               {'name': 'Ira Domini',
                                'kind': 'Ação',
                                'cost': '2 Medo',
                                'source_ability': 'Ira Domini',
                                'text': 'Carrega três estacas abençoadas e dispara em sequência até alcance Distante: '
                                        'as duas primeiras causam 3d8+4 cada; a terceira estaca sagrada ignora '
                                        'armaduras e causa 4d10 de dano puro (executa alvos com 2 PV ou menos).'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, pode ser o padre rigoroso que contrata o grupo para purificar uma '
                                        'capela profanada ou interrogar suspeitos de heresia — criando tensão se algum '
                                        'PJ for bruxo, tiefling ou vampiro.',
                      'world_hooks': ['Um bispo corrupto da própria igreja pode estar vendendo indulgências a Lady '
                                      'Geist, colocando Venator em crise de fé.',
                                      'Se o grupo ajudá-lo a separar Sinclair ou salvar inocentes, ele passa a fechar '
                                      "os olhos para certos 'pecados' dos PJs."],
                      'encounter_tip': 'Use Armadilha Santa antes do confronto para prender quem tentar flanquear, '
                                       'mantendo Venator sempre alinhado para empurrar inimigos contra pilares com '
                                       'Tiro de Escopeta.'}},
 {'slug': 'victor',
  'name': 'Victor',
  'medieval_title': 'O Cadáver Remendado',
  'quote': 'Eu acordei numa mesa de pedra sem saber de quem são essas mãos... mas sei que alguém vai responder por '
           'cada costura.',
  'image': 'assets/images/heroes/victor.png',
  'faction': 'Corte Carmesim',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Morto-Vivo', 'Raio', 'Imortal'],
  'lore_original': 'Um homem costurado a partir de cadáveres desconhecidos que acordou sobre uma mesa de necrotério '
                   'sem lembrar quem o criou ou por quê. Percorre a cidade buscando alguém que reconheça qualquer '
                   'pedaço de seu corpo.\n'
                   '\n'
                   "Criou laço imediato com Kelvin como outro 'cadáver ambulante', tem péssima opinião sobre seu "
                   'criador desaparecido e despertou uma paixão inesperada em Paige.',
  'lore_medieval': 'Um gigante melancólico feito de membros costurados com fio de cobre e despertado por relâmpagos '
                   'alquímicos em uma torre abandonada. Veste um casaco rasgado para esconder as cicatrizes e vaga por '
                   'cemitérios e tavernas sombrias.\n'
                   '\n'
                   'Embora gentil quando não provocado, sua dor acumulada explode em descargas elétricas e uma aura de '
                   'sofrimento tão intensa que até a própria morte se recusa a mantê-lo caído.',
  'connections': [{'target_slug': 'kelvin',
                   'relation_type': 'Irmão de Condição',
                   'description': 'Compartilha com Kelvin o estranho silêncio de quem não pertence mais ao mundo dos '
                                  'vivos.'},
                  {'target_slug': 'paige',
                   'relation_type': 'Afeto Inesperado',
                   'description': 'Paige o vê com ternura trágica, como um herói de romance gótico incompreendido.'},
                  {'target_slug': 'nurse-harrow',
                   'relation_type': 'Curiosidade Anatômica',
                   'description': 'Harrow tenta convencê-lo a deixar que examine as suturas mágicas que o mantêm '
                                  'vivo.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Um homem colossal costurado de peças diferentes cujo peito pulsa eletricidade '
                                 'dolorosa através das suturas.',
                  'motives_tactics': 'Absorver golpes para carregar energia, caminhar no meio do grupo irradiando dor '
                                     'e voltar dos mortos num clarão elétrico.',
                  'difficulty': 16,
                  'threshold_major': 20,
                  'threshold_severe': 36,
                  'hp': 10,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Punhos Costurados & Descarga',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '3d10+4 fís.',
                  'experiences': [{'label': 'Tolerância à Dor', 'bonus': 4},
                                  {'label': 'Busca pelas Origens', 'bonus': 3}],
                  'features': [{'name': 'Pilhado',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Pain Battery',
                                'text': 'Cada vez que Victor marca PV, acumula 1 carga elétrica (máx. 3). Ele pode '
                                        'descarregar todas em alcance Próximo causando 2d8 + 1d8 por carga de dano '
                                        'mágico.'},
                               {'name': 'Energizar',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Jumpstart',
                                'text': 'Choca o próprio coração (marca 1 Estresse) para ganhar velocidade dobrada e '
                                        'recuperar 2 PV ao longo do turno seguinte.'},
                               {'name': 'Aura do Sofrimento',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Aura of Suffering',
                                'text': 'Por 2 turnos, emite ondas crescentes de dor em alcance Muito Próximo: '
                                        'inimigos na área sofrem 2d8+3 de dano mágico por turno (Victor também marca 1 '
                                        'Estresse por turno ativo).'},
                               {'name': 'Reanimação Chocante',
                                'kind': 'Reação',
                                'cost': '1 Medo',
                                'source_ability': 'Shocking Reanimation',
                                'text': 'Uma vez por cena, quando Victor cair a 0 PV, uma descarga retarda quem '
                                        'estiver ao redor e após 1 turno ele se ergue com 5 PV, causando 3d12+4 de '
                                        'dano mágico e Atordoando todos em alcance Próximo!'}]},
  'gm_observations': {'non_combat_use': 'Encontro de estrada ou cemitério perfeito no Nível 1! Em vez de lutar, Victor '
                                        'mostra um anel ou tatuagem em um de seus braços costurados e pergunta '
                                        "suavemente: 'Vocês reconhecem esse brasão?'",
                      'world_hooks': ['Um dos braços ou olhos de Victor pode pertencer a um herói famoso dado como '
                                      'morto — ou ao irmão de um PJ!',
                                      'Seu criador pode ser um alquimista da Casa Fairfax ou da Academia tentando '
                                      'fabricar soldados imortais.'],
                      'encounter_tip': 'Se virar combate, Reanimação Chocante cria um momento de terror clássico: os '
                                       'jogadores acham que venceram até os raios o erguerem de volta.'}},
 {'slug': 'vindicta',
  'name': 'Vindicta',
  'medieval_title': 'O Espírito da Forca de Salem',
  'quote': 'Eles me enforcaram por medo do que não entendiam. Hoje eu voo alto demais para qualquer corda me alcançar.',
  'image': 'assets/images/heroes/vindicta.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Atiradora', 'Voo', 'Fantasma'],
  'lore_original': 'Espírito de uma vítima dos julgamentos das bruxas de Salem, executada pelo juiz John Hathorne e '
                   'despertada durante o Primeiro Maelstrom.\n'
                   '\n'
                   'É aliada fiel de Grey Talon na caça implacável ao grupo extremista Friends of Humanity.',
  'lore_medieval': 'O fantasma vingativo de uma jovem camponesa injustamente queimada e enforcada durante antigas '
                   'caças às bruxas. Retornou descalça, pálida e flutuante, com olhos que brilham em azul espectral e '
                   'um mosquete longo gravado com nomes de juízes corruptos.\n'
                   '\n'
                   'Voa silenciosamente acima dos telhados acompanhada de um corvo mensageiro, cravando estacas no '
                   'chão para prender perseguidores e executando qualquer alvo ferido à distância.',
  'connections': [{'target_slug': 'grey-talon',
                   'relation_type': 'Irmão de Vingança',
                   'description': 'Forma uma dupla letal com Grey Talon caçando os líderes dos fanáticos humanos.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Respeito Distante',
                   'description': 'Tolera Abrams por ajudar vítimas inocentes de seitas, embora não confie na lei '
                                  'mortal.'},
                  {'target_slug': 'graves',
                   'relation_type': 'Contrastes da Morte',
                   'description': 'Detesta necromantes que tratam mortos como ferramentas, preferindo caçar seus '
                                  'próprios algozes.'}],
  'daggerheart': {'tier': 2,
                  'type': 'À Distância (Ranged)',
                  'description': 'Uma aparição esguia de pele azul-acinzentada que flutua descalça apontando uma '
                                 'carabina espectral.',
                  'motives_tactics': 'Manter altitude máxima longe do alcance corpo a corpo, prender o tanque com '
                                     'estacas e executar alvos já feridos.',
                  'difficulty': 15,
                  'threshold_major': 9,
                  'threshold_severe': 18,
                  'hp': 5,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Mosquete Longo Espectral',
                  'weapon_range': 'Muito Distante',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Tiro de Longa Distância', 'bonus': 4},
                                  {'label': 'Rancor dos Julgamentos', 'bonus': 3}],
                  'features': [{'name': 'Estaca',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Stake',
                                'text': 'Crava uma estaca espiritual em alcance Distante: inimigos em alcance Muito '
                                        'Próximo ficam presos por correntes etéreas e não podem se afastar do ponto '
                                        'por 1 turno.'},
                               {'name': 'Voo',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Flight',
                                'text': 'Ergue-se em voo sustentado acima do campo de batalha por 2 turnos; seus '
                                        'disparos de mosquete causam +1d6 de dano mágico adicional.'},
                               {'name': 'Familiar Corvino',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Crow Familiar',
                                'text': 'Envia seu corvo até alcance Distante causando 2d6+2 de dano mágico, reduzindo '
                                        'armadura e deixando o alvo sangrando por 1d4 por turno.'},
                               {'name': 'Assassinar',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Assassinate',
                                'text': 'Mira através de todo o campo em alcance Muito Distante: causa 2d12+4 de dano '
                                        'mágico; se o alvo estiver abaixo da metade dos PV, o dano sobe para '
                                        '3d12+6!'}]},
  'gm_observations': {'non_combat_use': "No Nível 1, pode ser a 'assombração' de uma torre arruinada que na verdade só "
                                        'está caçando um nobre descendente de seu antigo juiz — permitindo que os PJs '
                                        'negociem ou ajudem sua vingança.',
                      'world_hooks': ['Um juiz ou bispo importante do seu reino descende diretamente da linhagem de '
                                      'John Hathorne.',
                                      'Se encontrar justiça verdadeira pelos crimes do passado, o espírito de Vindicta '
                                      'pode finalmente descansar.'],
                      'encounter_tip': 'Com apenas 5 PV, Vindicta depende de altura e cobertura. Force os PJs a usar '
                                       'cobertura, escalar torres ou derrubá-la do céu.'}},
 {'slug': 'violet',
  'name': 'Violet',
  'medieval_title': 'A Pintora da Tinta Viva',
  'quote': 'Meus pais queriam uma filha obediente num convento ou num banco. Eu preferi pintar as paredes da cidade '
           'até elas ganharem vida.',
  'image': 'assets/images/heroes/violet.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Artista', 'Tinta Viva', 'Controle'],
  'lore_original': 'Jovem imigrante chinesa que se mudou para Nova York aos 12 anos e hoje estuda artes na Jamie West '
                   'Art School. Afastada dos pais decepcionados com sua escolha artística, usa tinta mágica para lutar '
                   'pelo que acredita.\n'
                   '\n'
                   'É amiga e companheira de protestos de Billy; seu amigo de infância Nicholas Tsai foi tratado por '
                   'Nurse Harrow.',
  'lore_medieval': 'Filha de mercadores rigorosos vindos do Oriente que rompeu com a família ao descobrir o segredo da '
                   'caligrafia arcana — a arte de pintar com tinta misturada a pó de alma. Armada com um pincel '
                   'gigante e frascos de nanquim vivo.\n'
                   '\n'
                   'Traça muros de tinta no ar que bloqueiam flechas, desliza sobre rastros coloridos ao lado dos '
                   'rebeldes e aprisiona tiranos dentro de paisagens pintadas.',
  'connections': [{'target_slug': 'billy',
                   'relation_type': 'Dupla de Protesto',
                   'description': 'Enquanto Billy quebra barreiras nos motins, Violet pinta murais mágicos e cobre a '
                                  'retirada.'},
                  {'target_slug': 'nurse-harrow',
                   'relation_type': 'Elos de Infância',
                   'description': 'Conhece Nurse Harrow porque a enfermeira cuidou de seu melhor amigo de infância, '
                                  'Nicholas.'},
                  {'target_slug': 'paige',
                   'relation_type': 'Afinidade Criativa',
                   'description': 'Compartilha com Paige o dom raro de transformar arte (tinta e livros) em magia '
                                  'viva.'}],
  'daggerheart': {'tier': 1,
                  'type': 'À Distância (Ranged)',
                  'description': 'Uma jovem pintora de boina manchada de tinta empunhando um pincel enorme e frascos '
                                 'de pigmento brilhante.',
                  'motives_tactics': 'Criar corredores escorregadios de tinta, desenhar escudos contra flechas no ar e '
                                     'isolar ameaças em círculos pintados.',
                  'difficulty': 12,
                  'threshold_major': 6,
                  'threshold_severe': 12,
                  'hp': 5,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Pinceladas & Esferas de Tinta',
                  'weapon_range': 'Distante',
                  'weapon_damage': '1d8+3 mág.',
                  'experiences': [{'label': 'Caligrafia Arcana', 'bonus': 4},
                                  {'label': 'Arte de Rua Rebelde', 'bonus': 3}],
                  'features': [{'name': 'Tinta Viva',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Living Ink',
                                'text': 'Dispara projéteis teleguiados de nanquim em alcance Distante (1d8+3 mágico em '
                                        'área pequena) OU risca um traço suspenso no ar que bloqueia flechas inimigas '
                                        'até o próximo turno.'},
                               {'name': 'Estado de Fluxo',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Flow State',
                                'text': 'Arrasta o pincel criando uma trilha azulada até alcance Próximo: aliados '
                                        'deslizam o dobro da distância sobre ela enquanto inimigos escorregam por '
                                        '1d6+2 de dano.'},
                               {'name': 'Natureza Morta',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Still Life',
                                'text': 'Pinta um esboço rápido mantendo o olhar fixo em um alvo em alcance Próximo: '
                                        'causa 1d6+2 contínuo e detona ao final por mais 1d8+2.'},
                               {'name': 'Paisagem Abstrata',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Abstract Landscape',
                                'text': 'Traça um grande domo de tinta opaca em alcance Próximo: bloqueia a visão de '
                                        'fora, fortalece magias aliadas dentro e silencia/fere por 1d10+3 qualquer '
                                        'inimigo que tentar sair.'}]},
  'gm_observations': {'non_combat_use': 'Contato jovem super acessível para Nível 1! Pode pintar retratos falados '
                                        'mágicos para ajudar o grupo a encontrar vilões, ou pedir proteção enquanto '
                                        'faz um mural contra um lorde corrupto.',
                      'world_hooks': ['Seu amigo Nicholas Tsai está internado com uma maldição vinda de uma pintura '
                                      'antiga comprada por um colecionador.',
                                      'Os pais dela oferecem ouro ao grupo para convencê-la a largar a rebelião e '
                                      'voltar para casa.'],
                      'encounter_tip': 'Paisagem Abstrata muda totalmente o mapa tático — perfeito para dar cobertura '
                                       'contra arqueiros ou prender um conjurador.'}},
 {'slug': 'viscous',
  'name': 'Viscous',
  'medieval_title': 'O Emissário das Profundezas',
  'quote': 'Bloop! Olá, amigos terrestres! Vocês parecem muito legais para serem devorados pelo Adversário do Abismo!',
  'image': 'assets/images/heroes/viscous.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Gosma', 'Psíquico', 'Protetor'],
  'lore_original': "Uma anêmona-do-mar psíquica vinda das profundezas oceânicas ('The Deep') pilotando um corpo de "
                   'ectoplasma verde para buscar ajuda na superfície contra a entidade conhecida como O Adversário.\n'
                   '\n'
                   'Quase ninguém entende seu jeito excêntrico, exceto Haze — que leva muito a sério seu alerta sobre '
                   'o Adversário.',
  'lore_medieval': 'Uma criatura abissal simpática e translúcida — na verdade uma anêmona telepática flutuando dentro '
                   'de uma armadura gelatinosa de limo alquímico verde-esmeralda. Subiu dos fossos do oceano após sua '
                   'cidade submarina ser atacada por um horror antigo.\n'
                   '\n'
                   'Apesar da voz borbulhante e da alegria infantil diante de coisas terrestres como pão e espadas, '
                   'possui poderes psíquicos que erguem cubos curativos impenetráveis para salvar amigos.',
  'connections': [{'target_slug': 'haze',
                   'relation_type': 'Alerta Levado a Sério',
                   'description': 'Haze é a única agente da Coroa que investiga seriamente as mensagens de Viscous '
                                  'sobre o Adversário.'},
                  {'target_slug': 'rem',
                   'relation_type': 'Amizade Estranha',
                   'description': 'As duas criaturas não-humanas se entendem imediatamente sem precisar explicar '
                                  'origens.'},
                  {'target_slug': 'kelvin',
                   'relation_type': 'Curiosidade de Águas',
                   'description': 'Pergunta sempre se o gelo ártico de Kelvin é só água que esqueceu como dançar.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Suporte (Support)',
                  'description': 'Um corpo humanoide translúcido de gosma verde brilhante com uma pequena criatura '
                                 'marinha flutuando no crânio.',
                  'motives_tactics': 'Salvar aliados em perigo dentro do Cubo, atrapalhar o terreno com poças '
                                     'escorregadias e rolar esmagando linhas inimigas.',
                  'difficulty': 13,
                  'threshold_major': 11,
                  'threshold_severe': 22,
                  'hp': 7,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Jatos de Ectoplasma',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '2d6+3 mág.',
                  'experiences': [{'label': 'Segredos do Abismo', 'bonus': 4},
                                  {'label': 'Otimismo Borbulhante', 'bonus': 3}],
                  'features': [{'name': 'Poça Grudenta',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Splatter',
                                'text': 'Arremessa uma bola de gosma em alcance Próximo que quica e explode em 2d8+3 '
                                        'de dano mágico, deixando poças pegajosas que reduzem o movimento inimigo.'},
                               {'name': 'O Cubo',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'The Cube',
                                'text': 'Quando um aliado em alcance Próximo for sofrer dano letal ou controle mental, '
                                        'envolve-o em um cubo gelatinoso indestrutível até o próximo turno: anula todo '
                                        'dano e cura 2 PV!'},
                               {'name': 'Soco Pegajoso',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Puddle Punch',
                                'text': 'Materializa um punho gigante de gosma em qualquer parede ou chão até alcance '
                                        'Distante, lançando inimigos pelo ar por 2d8+2 de dano físico.'},
                               {'name': 'Bola de Gosma',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Goo Ball',
                                'text': 'Transforma-se numa esfera maciça e elástica por 2 turnos ganhando resistência '
                                        'alta a ataques enquanto atropela e atordoa quem estiver no caminho por 2d10+4 '
                                        'de dano.'}]},
  'gm_observations': {'non_combat_use': 'Aliado adorável para portos e cidades costeiras no Nível 1! Pode pedir ajuda '
                                        'para recuperar uma concha telepática no cais enquanto tenta entender costumes '
                                        'humanos de forma cômica.',
                      'world_hooks': ["O 'Adversário' do oceano profundo pode ser o verdadeiro grande mal cósmico "
                                      'escondido sob os mares do seu cenário.',
                                      'Alquimistas querem capturá-lo achando que seu corpo é uma poção viva de '
                                      'imortalidade.'],
                      'encounter_tip': 'O Cubo salva vidas de forma épica — apenas lembre o jogador que o aliado preso '
                                       'no cubo não pode atacar durante aquela rodada enquanto se cura.'}},
 {'slug': 'vyper',
  'name': 'Vyper',
  'medieval_title': 'A Górgona Fora-da-Lei',
  'quote': 'Sabe qual é a melhor parte da prisão? Quebrar as grades na mesma noite. E a segunda melhor? Roubar a '
           'carteira do carcereiro.',
  'image': 'assets/images/heroes/vyper.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Górgona', 'Veneno', 'Ladra'],
  'lore_original': 'Uma górgona criminosa contumaz e especialista em fugas da prisão que simplesmente ama quebrar a '
                   'lei.\n'
                   '\n'
                   'É obcecada por Lash, flerta com Billy, já foi presa várias vezes por Silver (de quem copiou a '
                   'ideia das boleadeiras), roubou a sala de pôquer de Wraith e a loja do Shopkeeper, foi capturada '
                   "por Ivy, apelidou Paige de 'Red' e gosta de Mo & Krill mesmo sem ser correspondida.",
  'lore_medieval': 'Uma mulher-serpente de cauda ágil e língua afiada que desliza pelos ladrilhos molhados mais rápido '
                   'do que cavalos em galope. Não rouba por necessidade nem por ideologia — rouba porque fechaduras a '
                   'insultam e prisões são tédio.\n'
                   '\n'
                   'Carrega adagas envenenadas que doem ainda mais quando a vítima já está sangrando, além de uma '
                   'boleadeira encantada capaz de petrificar guardas no meio da corrida.',
  'connections': [{'target_slug': 'silver',
                   'relation_type': 'Carcereira Frequente',
                   'description': 'Foi capturada dezenas de vezes por Silver — e roubou dela o truque da boleadeira.'},
                  {'target_slug': 'wraith',
                   'relation_type': 'Assalto Ousado',
                   'description': 'Teve a audácia de roubar o salão de pôquer da chefe Wraith, ganhando um contrato '
                                  'pela própria cabeça.'},
                  {'target_slug': 'lash',
                   'relation_type': 'Paixão Obsessiva',
                   'description': 'Persegue o gladiador Lash achando-o o homem mais incrível e bonito do reino.'},
                  {'target_slug': 'ivy',
                   'relation_type': 'Inveja Furtiva',
                   'description': 'Morre de inveja da fama de protetora de Ivy desde que a gárgula a entregou à '
                                  'guarda.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Furtivo (Skulk)',
                  'description': 'Uma górgona esguia de cabelos serpentinos que desliza pelo chão em velocidade '
                                 'absurda atirando dardos e veneno.',
                  'motives_tactics': 'Deslizar em círculos para flanquear, injetar veneno em alvos feridos e '
                                     'petrificar o perseguidor mais perigoso antes de fugir.',
                  'difficulty': 15,
                  'threshold_major': 9,
                  'threshold_severe': 19,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Agulheiro Rápido & Presas',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '2d8+3 fís.',
                  'experiences': [{'label': 'Fuga de Masmasmorras', 'bonus': 4},
                                  {'label': 'Descaro Absoluto', 'bonus': 3}],
                  'features': [{'name': 'Adaga Serrada',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Screwjab Dagger',
                                'text': 'Lança adaga envenenada em alcance Próximo causando 2d6+2 de dano e lentidão '
                                        'cumulativa a cada acerto.'},
                               {'name': 'Veneno Letal',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Lethal Venom',
                                'text': 'Injeta toxina retardada em Corpo a Corpo ou Muito Próximo: após 1 turno, o '
                                        'veneno explode causando 2d8+4 de dano mágico (aumenta para 3d8+4 se o alvo '
                                        'estiver abaixo da metade dos PV).'},
                               {'name': 'Escorregadia',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Slither',
                                'text': 'Vyper desliza sem perder velocidade em qualquer terreno ou ladeira; ataques '
                                        'feitos contra ela enquanto se move sofrem -2.'},
                               {'name': 'Bola Petrificante',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Petrifying Bola',
                                'text': 'Arremessa boleadeira de olhar de górgona em alcance Distante: explode em área '
                                        '(2d8+3 mágico e lentidão) e em acerto direto petrifica o alvo em pedra sólida '
                                        'até passar em Instinto (15) ou sofrer um golpe!'}]},
  'gm_observations': {'non_combat_use': 'Companheira de cela hilária no Nível 1! Se o grupo for preso por engano ou '
                                        'invadir uma masmorra, encontra Vyper já abrindo as grades com um grampo e '
                                        'propondo dividir o saque.',
                      'world_hooks': ['Ela roubou um cofre de Wraith contendo cartas comprometendo metade dos nobres '
                                      'da corte — e não sabe ler metade delas.',
                                      'Se estiver devendo um favor aos PJs, aparece na pior hora possível para '
                                      "'ajudar' causando mais confusão."],
                      'encounter_tip': 'Use Bola Petrificante no tanque do grupo e deslize imediatamente para longe '
                                       'rindo e provocando.'}},
 {'slug': 'warden',
  'name': 'Warden',
  'medieval_title': 'O Guardião do Juramento Quebrado',
  'quote': 'Meus pais me criaram desde o berço para impedir o fim do mundo... mas o verdadeiro perigo são os próprios '
           'deuses que exigem o ritual.',
  'image': 'assets/images/heroes/warden.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Paladino', 'Antimagia', 'Alquimista'],
  'lore_original': 'Criado rigorosamente desde a infância para evitar um apocalipse místico após seus pais '
                   'negligenciarem seu dever ancestral. Diferente dos outros, ele participa do ritual com o objetivo '
                   'oculto de destruir ou frustrar os próprios Patronos.\n'
                   '\n'
                   'Consegue ocultar suas verdadeiras intenções até da telepatia dos Patronos, e nutre profundo '
                   'respeito por Grey Talon.',
  'lore_medieval': 'Um capitão-paladino blindado de manto azul e capa pesada que carrega frascos alquímicos de '
                   'enfraquecimento e correntes rúnicas de contenção. Treinado desde menino por uma linhagem de '
                   'sentinelas para conter catástrofes arcanas.\n'
                   '\n'
                   'Enquanto outros heróis imploram favores aos Patronos ou deuses antigos, Warden marcha contra eles '
                   'em silêncio — convencido de que qualquer entidade que exige sangue mortal precisa ser acorrentada.',
  'connections': [{'target_slug': 'grey-talon',
                   'relation_type': 'Respeito Honrado',
                   'description': 'Respeita profundamente a retidão de Grey Talon e ficou surpreso ao vê-lo envolvido '
                                  'nos jogos dos Patronos.'},
                  {'target_slug': 'venator',
                   'relation_type': 'Rigidez Paralela',
                   'description': 'Partilha a disciplina militar de Venator, mas desconfia até da cúpula religiosa que '
                                  'comanda o padre.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Aliança Prática',
                   'description': 'Enxerga em Abrams alguém que também quer selar artefatos perigosos em vez de '
                                  'usá-los para poder.'}],
  'daggerheart': {'tier': 4,
                  'type': 'Solo',
                  'description': 'Um sentinela blindado imponente que marcha em frente avançando com frascos '
                                 'alquímicos e selos de prisão.',
                  'motives_tactics': 'Liderar pela linha de frente, enfraquecer o ataque dos guerreiros com alquimia, '
                                     'aprisionar fujões em runas e sustentar cercos inteiros.',
                  'difficulty': 19,
                  'threshold_major': 24,
                  'threshold_severe': 44,
                  'hp': 11,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Bacamarte de Guarda & Punho Selado',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '4d8+11 fís.',
                  'experiences': [{'label': 'Doutrina Anti-Apocalipse', 'bonus': 4},
                                  {'label': 'Vontade Inquebrável', 'bonus': 4}],
                  'features': [{'name': 'Implacável (3)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Warden pode receber foco até 3 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Frasco Alquímico',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Alchemical Flask',
                                'text': 'Arremessa frasco de ácido pesado em alcance Distante causando 4d6+10 de dano '
                                        'mágico em área e reduzindo dano e velocidade dos afetados por 1 turno.'},
                               {'name': 'Força de Vontade',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Willpower',
                                'text': 'Ao sofrer ataque ou efeito de controle, ergue uma barreira espiritual (+4 na '
                                        'Dificuldade até sofrer golpe) e avança rapidamente em alcance Próximo.'},
                               {'name': 'Palavra Amarrada',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Binding Word',
                                'text': 'Profere um édito rúnico em alcance Próximo com Contagem Regressiva (1): se o '
                                        'alvo não sair do círculo antes de zerar, sofre 4d10+10 de dano mágico e fica '
                                        'Imobilizado.'},
                               {'name': 'Agora ou Nunca',
                                'kind': 'Ação',
                                'cost': '2 Medo',
                                'source_ability': 'Last Stand',
                                'text': 'Finca os pés por um instante e irradia ondas sagradas em alcance Próximo '
                                        'durante 2 turnos, causando 4d12+12 de dano mágico em área e curando 2 PV por '
                                        'pulso.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, pode ser o comandante severo da guarda local ou um cavaleiro '
                                        "solitário que confisca um artefato perigoso do grupo dizendo: 'Vocês não "
                                        "fazem ideia do que despertaram.'",
                      'world_hooks': ['A linhagem de Warden existia antes mesmo do reino atual — ele guarda chaves de '
                                      'prisões abissais esquecidas.',
                                      'Se os PJs descobrirem que os deuses/patronos do cenário têm agendas ocultas, '
                                      'Warden vira seu maior aliado de campanha.'],
                      'encounter_tip': 'Use Palavra Amarrada para forçar movimentação no mapa: os jogadores precisam '
                                       'sair do círculo antes que o selo feche.'}},
 {'slug': 'wraith',
  'name': 'Wraith',
  'medieval_title': 'A Dama do Baralho Marcado',
  'quote': 'Todo mundo tem um preço. Alguns pagam em ouro, outros pagam com um dedo... e os melhores pagam com a alma.',
  'image': 'assets/images/heroes/wraith.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Máfia', 'Telecinese', 'Cartas'],
  'lore_original': 'Chefe implacável do submundo que construiu um império de cassinos, dívidas, chantagens e subornos '
                   'em Nova York.\n'
                   '\n'
                   'Já trabalhou com Infernus, cobra dívidas de pôquer de Abrams e Mo & Krill, emprega Sophia (irmã de '
                   'Ivy) como contadora, mantém guerra territorial contra Yamato, exige a morte de Vyper por roubar '
                   'sua mesa, dá gorjetas generosas a The Doorman e segura uma promissória sobre o amigo de Celeste.',
  'lore_medieval': 'Uma mulher elegante de luvas roxas, chapéu de aba inclinada e braços etéreos ocultos sob o manto '
                   'que comanda todas as casas de apostas clandestinas e agiotagem da cidade. Jamais levanta a voz '
                   'quando uma carta assinada com sangue resolve o problema.\n'
                   '\n'
                   'Em combate, arremessa cartas de baralho afiadas por telecinese, desaparece através de projeções '
                   'mentais e ergue inimigos no ar para esmagá-los como peças num jogo viciado.',
  'connections': [{'target_slug': 'yamato',
                   'relation_type': 'Guerra de Sindicatos',
                   'description': 'Trava uma guerra silenciosa e sangrenta pelo controle dos portos contra a facção '
                                  'Lua Sétima de Yamato.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Dívida de Jogo',
                   'description': 'Sempre recebe Abrams nas mesas semanais — e cobra favores de investigação quando a '
                                  'sorte dele falha.'},
                  {'target_slug': 'vyper',
                   'relation_type': 'Contrato de Morte',
                   'description': 'Colocou recompensa pela cabeça de Vyper após a górgona assaltar sua sala secreta de '
                                  'cartas.'},
                  {'target_slug': 'celeste',
                   'relation_type': 'Promissória em Jogo',
                   'description': 'Segura a dívida de sangue de um amigo da trupe de Celeste, resistindo em rasgar o '
                                  'contrato.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Líder (Leader)',
                  'description': 'Uma baronesa do crime envolta em seda violeta com cartas rúnicas flutuando e braços '
                                 'telecinéticos ocultos.',
                  'motives_tactics': 'Isolar um alvo importante com Telecinese, cobrir sua fuga com Projeção Mental e '
                                     'controlar o ritmo com rajadas e cartas.',
                  'difficulty': 17,
                  'threshold_major': 17,
                  'threshold_severe': 31,
                  'hp': 8,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Metralhadora Rúnica & Cartas',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '3d8+4 fís.',
                  'experiences': [{'label': 'Submundo e Chantagem', 'bonus': 5},
                                  {'label': 'Leitura de Blefes', 'bonus': 4}],
                  'features': [{'name': 'Truque de Cartas',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Card Trick',
                                'text': 'Invoca e arremessa até 2 cartas telecinéticas em alcance Distante: cada carta '
                                        'causa 2d8+3 de dano mágico e aplica efeito aleatório (lentidão ou redução de '
                                        'defesa).'},
                               {'name': 'Projeção Mental',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Project Mind',
                                'text': 'Quando ameaçada em Corpo a Corpo, teleporta instantaneamente para qualquer '
                                        'sombra ou ponto visível em alcance Distante.'},
                               {'name': 'Disparos Frenéticos',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Full Auto',
                                'text': 'Acelera o ritmo de disparo dela e de um aliado próximo: seus próximos ataques '
                                        'causam +1d8 de dano mágico adicional.'},
                               {'name': 'Telecinese',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Telekinesis',
                                'text': 'Ergue um PJ ou inimigo no ar em alcance Próximo (Teste Presença/Agilidade '
                                        '17), suspende-o indefeso e o arremessa violentamente no ponto escolhido por '
                                        '3d12+4 de dano mágico e Atordoamento.'}]},
  'gm_observations': {'non_combat_use': 'Agente de missões cinzentas perfeita para Nível 1! Os PJs podem dever '
                                        'dinheiro a ela logo na sessão 1, ou serem contratados para cobrar uma dívida '
                                        'antes de descobrirem quem realmente manda na cidade.',
                      'world_hooks': ['Sophia Arroyo (irmã de Ivy) sabe onde estão os livros-caixa secretos que podem '
                                      'derrubar todo o império de Wraith.',
                                      'A guerra entre Wraith e Yamato pode incendiar o distrito das docas inteiro se '
                                      'os PJs não escolherem um lado.'],
                      'encounter_tip': 'Wraith nunca luta sozinha em um beco sem capangas; use Telecinese para jogar o '
                                       'guerreiro do grupo longe do curandeiro enquanto seus guardas fecham o cerco.'}},
 {'slug': 'yamato',
  'name': 'Yamato',
  'medieval_title': 'A Herdeira da Lua Sétima',
  'quote': 'Meu irmão caiu traído pelo próprio sangue. Tomei o nome dele, a lâmina dele — e agora tomarei cada porto '
           'desta cidade.',
  'image': 'assets/images/heroes/yamato.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Samurai', 'Vingança', 'Transformação'],
  'lore_original': 'Kaori liderava o sindicato Seventh Moon no Japão ao lado de seu irmão Yamato até um golpe interno '
                   'matá-lo. Ela fugiu para Nova York, assumiu o nome do irmão falecido e reconstruiu a organização '
                   'para conquistar a cidade.\n'
                   '\n'
                   'É a principal rival de Wraith pelo domínio do submundo.',
  'lore_medieval': 'Uma guerreira implacável vinda das ilhas do leste após um golpe traidor assassinar seu irmão e '
                   'destruir seu clã. Usando a máscara, o nome de Yamato e uma espada longa de lâmina dupla, ergueu a '
                   'facção Lua Sétima nos cais estrangeiros.\n'
                   '\n'
                   'Silenciosa e mortal, concentra golpes que rasgam aço e, quando cercada, invoca uma forma de sombra '
                   'invulnerável onde seus ferimentos não importam até que todos os inimigos caiam.',
  'connections': [{'target_slug': 'wraith',
                   'relation_type': 'Guerra pelo Trono Oculto',
                   'description': 'Disputa palmo a palmo o controle das docas, contrabandos e casas de aposta contra '
                                  'Wraith.'},
                  {'target_slug': 'shiv',
                   'relation_type': 'Lâminas Opostas',
                   'description': 'Respeita apenas guerreiros que não fogem do aço, desprezando truques covardes.'},
                  {'target_slug': 'vyper',
                   'relation_type': 'Desprezo Frio',
                   'description': 'Considera ladras espalhafatosas como Vyper uma afronta à disciplina do sindicato.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Solo',
                  'description': 'Uma espadachim oriental de porte altivo, espada de duas lâminas e sombra que se '
                                 'ergue como armadura viva.',
                  'motives_tactics': 'Avançar com arpéu direto nos alvos frágeis, curar-se com cortes em arco e ativar '
                                     'Transformação Sombria para virar um duelo perdido.',
                  'difficulty': 18,
                  'threshold_major': 18,
                  'threshold_severe': 33,
                  'hp': 9,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Lâminas Gêmeas da Lua Sétima',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '3d10+4 fís.',
                  'experiences': [{'label': 'Esgrima do Clã Oriental', 'bonus': 5},
                                  {'label': 'Comando da Lua Sétima', 'bonus': 3}],
                  'features': [{'name': 'Implacável (2)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Yamato pode receber foco até 2 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Corte Poderoso',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Power Slash',
                                'text': 'Concentra lâmina e espírito por um instante e dispara onda cortante em linha '
                                        'até alcance Próximo causando 3d12+4 de dano mágico.'},
                               {'name': 'Voo Cortante',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Flying Slash',
                                'text': 'Lança gancho espiritual até um alvo em alcance Distante, puxando-se pelos '
                                        'ares até Corpo a Corpo por 3d8+3 de dano físico e lentidão.'},
                               {'name': 'Corte Carmesim',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Crimson Slash',
                                'text': 'Desfere um arco frontal amplo em Corpo a Corpo causando 3d8+4 de dano físico, '
                                        'reduzindo a cadência dos atingidos e curando 1 PV em si mesma por herói '
                                        'atingido.'},
                               {'name': 'Transformação Sombria',
                                'kind': 'Ação',
                                'cost': '2 Medo',
                                'source_ability': 'Shadow Transformation',
                                'text': 'Assume forma espiritual negra por 1 rodada inteira: torna-se imune a '
                                        'Atordoamento/controle, ganha resistência total a dano e pode usar Corte '
                                        'Poderoso duas vezes em sequência!'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, os PJs podem ser contratados no distrito do porto por um tenente '
                                        'da Lua Sétima — e só depois perceberem que a líder silenciosa sentada atrás '
                                        'do biombo está testando a lealdade deles contra Wraith.',
                      'world_hooks': ['Os traidores que mataram seu irmão verdadeiro ainda vivem e talvez tenham '
                                      'acabado de desembarcar em um navio mercante.',
                                      'Se os PJs conquistarem o respeito dela por honra em vez de dinheiro, ganham '
                                      'acesso a armas orientais raras e proteção no porto.'],
                      'encounter_tip': 'Transformação Sombria é o clímax da luta: guarde-a para quando estiver com 3–4 '
                                       'PV restantes, transformando a sala em silêncio absoluto e golpes fatais.'}}]
