# Part 1 of 4: Heroes 1-11

HEROES_PART_1 = [{'slug': 'abrams',
  'name': 'Abrams',
  'medieval_title': 'O Inquisidor do Tomo Rubro',
  'quote': 'Esse grimório não escolheu um dono. Ele escolheu um coveiro — e eu vou enterrá-lo.',
  'image': 'assets/images/heroes/abrams.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Vanguarda', 'Investigador', 'Resiliente'],
  'lore_original': 'Detetive ixiano de Nova York que assumiu um caso ligado a um tomo arcano antigo e implacável. '
                   'Quanto mais investigava o artefato, mais percebia que destruí-lo exigiria sobreviver ao próprio '
                   'ritual dos Patronos.\n'
                   '\n'
                   'Abrams mistura pragmatismo de investigador cansado com brutalidade demoníaca: joga pôquer '
                   "semanalmente nas mesas de Wraith, frequenta a taverna Jezebel's de Infernus e carrega um senso de "
                   'justiça teimoso apesar das dívidas.',
  'lore_medieval': 'Um meio-demônio de pele azulada e casaco de couro gasto, ex-inquisidor da Guarda Cívica que hoje '
                   'atua como investigador independente nas vielas alagadas da Cidade Baixa. Ao aceitar um contrato de '
                   'uma viúva desesperada, acabou acorrentado espiritualmente ao Tomo Rubro — um grimório vivo que '
                   'sussurra segredos proibidos.\n'
                   '\n'
                   'Em vez de ceder à corrupção do livro, Abrams o usa como escudo e aríete enquanto procura um altar '
                   'capaz de desfazer seu selo. Conhece metade dos taberneiros, contrabandistas e clérigos do reino '
                   'pelo primeiro nome.',
  'connections': [{'target_slug': 'infernus',
                   'relation_type': 'Taberneiro Confidente',
                   'description': 'Frequenta a taverna Brasa Viva de Infernus para curar feridas e trocar rumores do '
                                  'submundo.'},
                  {'target_slug': 'wraith',
                   'relation_type': 'Credora de Jogo',
                   'description': 'Deve favores e moedas nas partidas semanais de dados e cartas na casa clandestina '
                                  'de Wraith.'},
                  {'target_slug': 'mo-krill',
                   'relation_type': 'Antigos Parceiros',
                   'description': 'Já dividiu contratos escusos nos túneis com a dupla antes de o Tomo cruzar seu '
                                  'caminho.'},
                  {'target_slug': 'venator',
                   'relation_type': 'Aliado Relutante',
                   'description': 'Enfrentou uma casa assombrada ao lado do Padre Venator; discordam nos métodos, mas '
                                  'respeitam a fé um do outro.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Um detetive de sangue infernal com ombros de ariete e um grimório acorrentado à '
                                 'cintura.',
                  'motives_tactics': 'Avançar na linha de frente, esmagar inimigos contra paredes, drenar vitalidade '
                                     'para aguentar cercos e proteger testemunhas.',
                  'difficulty': 14,
                  'threshold_major': 12,
                  'threshold_severe': 22,
                  'hp': 8,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Bacamarte Rúnico / Punhos',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '2d10+3 fís.',
                  'experiences': [{'label': 'Investigação de Becos', 'bonus': 3},
                                  {'label': 'Resistência Infernal', 'bonus': 2}],
                  'features': [{'name': 'Dreno de Vida',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Siphon Life',
                                'text': 'O Tomo Rubro abre suas páginas e drena energia vital em alcance Próximo. '
                                        'Alvos devem passar em Teste de Instinto (14) ou sofrem 2d6+2 de dano mágico; '
                                        'Abrams recupera 1 PV se ao menos dois alvos falharem.'},
                               {'name': 'Investida Escapular',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Shoulder Charge',
                                'text': 'Abrams avança até alcance Próximo em linha reta, arrastando um alvo. Se '
                                        'colidir com uma parede ou obstáculo sólido, o alvo sofre 2d8+4 de dano físico '
                                        'e fica Vulnerável até sua próxima ação.'},
                               {'name': 'Resiliência Infernal',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Infernal Resilience',
                                'text': 'Uma vez por cena, quando Abrams marcar PV de um golpe Severo, ele pode limpar '
                                        '1 Estresse ou reduzir o dano marcado em 1 PV após uma rodada de recuperação.'},
                               {'name': 'Impacto Sísmico',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Seismic Impact',
                                'text': 'Abrams salta alto e cai com o Tomo aberto em alcance Próximo. Criaturas em '
                                        'alcance Muito Próximo do ponto de queda sofrem 2d12+3 de dano mágico e ficam '
                                        'Atordoadas até agirem com Sucesso.'}]},
  'gm_observations': {'non_combat_use': 'Ideal como contato inicial para um grupo de Nível 1 na cidade: ele contrata '
                                        'os PJs para investigar um sumiço enquanto lida com o Tomo Rubro, funcionando '
                                        'como mentor rabugento que evita lutar para não chamar atenção da Inquisição.',
                      'world_hooks': ['O Tomo Rubro pertenceu a um arcebispo desaparecido na Primeira Ruptura do '
                                      'reino.',
                                      'Rat King proibiu Abrams de pisar nos esgotos após ele incendiar um ninho para '
                                      'resgatar um informante.',
                                      'Paradox tenta roubar o livro dele antes que o grupo descubra a última página.'],
                      'encounter_tip': 'Se atuar como aliado em cena difícil, use Investida Escapular para abrir '
                                       'caminho ou salvar um PJ cercado. Como inimigo (se o Tomo dominá-lo), lute em '
                                       'becos estreitos onde paredes garantem o atordoamento.'}},
 {'slug': 'apollo',
  'name': 'Apollo',
  'medieval_title': 'O Príncipe Duelista de Íxia do Norte',
  'quote': 'Não vim a estas terras para me esconder em bibliotecas. Vim lembrar ao mundo o fio da nossa lâmina.',
  'image': 'assets/images/heroes/apollo.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Duelista', 'Nobreza', 'Precisão'],
  'lore_original': 'Filho único de Mikhail, governante de Íxia do Norte. Foi enviado para estudar em Nova York '
                   'enquanto a violência política fervia em sua terra natal, mas decidiu entrar no ritual para honrar '
                   'sua família e testar sua esgrima.\n'
                   '\n'
                   'Estudou na Academia Blackmore ao lado de Darcy Graves e costuma se hospedar no Hotel Baroness, '
                   'onde trata The Doorman com cortesia aristocrática e gorjetas generosas.',
  'lore_medieval': 'Herdeiro exilado do Principado Flamejante de Íxia do Norte, enviado disfarçado para a Real '
                   'Academia de Altos Estudos após tentativas de assassinato na corte de seu pai, o Grão-Duque '
                   'Mikhail. Carrega uma rapieira rúnica e um manto com brasão oculto.\n'
                   '\n'
                   'Apesar da linhagem infernal-nobre, Apollo busca aliados verdadeiros longe da intriga palaciana, '
                   'frequentando tavernas de espadachins e mantendo amizade estranha com acadêmicos necromantes e '
                   'estalajadeiros imortais.',
  'connections': [{'target_slug': 'graves',
                   'relation_type': 'Colega de Academia',
                   'description': 'Foi parceiro de laboratório de Darcy Graves na Academia; conhece os segredos de sua '
                                  'família antes da mão do Lich.'},
                  {'target_slug': 'the-doorman',
                   'relation_type': 'Hóspede Cortês',
                   'description': 'Hospeda-se na Estalagem da Baronesa e é um dos poucos nobres que tratam o Porteiro '
                                  'com respeito genuíno.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Parentesco Ixiano',
                   'description': 'Reconhece em Abrams a linhagem guerreira de Íxia, mesmo que o detetive despreze '
                                  'títulos de nobreza.'}],
  'daggerheart': {'tier': 1,
                  'type': 'Padrão (Standard)',
                  'description': 'Um jovem espadachim nobre de postura impecável e rapieira gravada com sigilos de '
                                 'duelo.',
                  'motives_tactics': 'Desafiar o melhor guerreiro do grupo para um duelo limpo, evitar cercos e punir '
                                     'ataques precipitados com contra-golpes.',
                  'difficulty': 12,
                  'threshold_major': 6,
                  'threshold_severe': 12,
                  'hp': 6,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Rapieira Real de Íxia',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '1d10+3 fís.',
                  'experiences': [{'label': 'Etiqueta de Corte', 'bonus': 3},
                                  {'label': 'Esgrima Cerimonial', 'bonus': 3}],
                  'features': [{'name': 'Emblema do Desengajamento',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Disengaging Sigil',
                                'text': 'Apollo risca um sigilo no ar e salta para alcance Próximo. O sigilo explode '
                                        'momentos depois: inimigos em alcance Muito Próximo sofrem 1d8+2 de dano '
                                        'mágico e têm sua movimentação reduzida até a próxima cena.'},
                               {'name': 'Riposte',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Riposte',
                                'text': 'Quando um atacante errar um golpe Corpo a Corpo ou tentar atingir Apollo com '
                                        'magia previsível, ele anula o impacto, desliza para o flanco do atacante e '
                                        'realiza um ataque imediato com a Rapieira.'},
                               {'name': 'Investida Impecável',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Flawless Advance',
                                'text': 'Apollo executa uma estocada veloz atravessando até alcance Muito Próximo. Se '
                                        'gastou um turno anterior observando a guarda do alvo, soma +1d6 ao dano.'},
                               {'name': 'Itani Lo Sahn',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Itani Lo Sahn',
                                'text': 'Um golpe longo e silencioso que parece suspender o tempo. Um alvo em alcance '
                                        'Próximo não pode se curar nem agir até o próximo turno de Apollo, sofrendo '
                                        'então 1d12+4 de dano mágico cortante.'}]},
  'gm_observations': {'non_combat_use': 'Perfeito para Nível 1: pode contratar o grupo como escolta anônima, ser um '
                                        'rival amistoso em um torneio local ou fornecer cartas de recomendação para '
                                        'entrar na Academia e na Estalagem da Baronesa.',
                      'world_hooks': ['Assassinos enviados por um tio traidor de Íxia do Norte chegaram à cidade atrás '
                                      'de Apollo.',
                                      'Ele ainda guarda uma relíquia de família que Graves precisa estudar para '
                                      'libertar sua própria mente.',
                                      'Se morrer ou cair em desgraça, uma guerra civil explode na fronteira norte do '
                                      'seu mundo.'],
                      'encounter_tip': 'Apollo quase nunca luta até a morte contra aventureiros honrados; se cair para '
                                       '2 PV, rende-se com elegância e oferece uma dívida de honra.'}},
 {'slug': 'baba',
  'name': 'Baba',
  'medieval_title': 'A Velha dos Pombos e do Caldeirão',
  'quote': 'Senta aqui, querida. Toma um chá de folha de cemitério e deixa os pássaros cuidarem dos maus modos deles.',
  'image': 'assets/images/heroes/baba.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Bruxa Urbana', 'Suporte', 'Controle'],
  'lore_original': "Conhecida como a 'Velha dos Pombos do Central Park', Baba espera pacientemente desde o Primeiro "
                   'Maelstrom para proteger a cidade quando a hora chegar. Sempre acompanhada de seu pombo gordo e '
                   'protetor, Preston.\n'
                   '\n'
                   'É amiga próxima de Solomon e de Miss Shelly (mãe-criadora de Bebop), respeitada por Billy e '
                   'desconfiada de Kelvin, jurando que aquele corpo não pertence mais ao verdadeiro explorador.',
  'lore_medieval': 'Uma bruxa centenária de lenço vermelho que vive em um banco de madeira entalhado sob o grande '
                   'carvalho da praça central. Os cidadãos a acham apenas uma idosa excêntrica que alimenta corvos e '
                   'pombos gordos, mas ela lembra da fundação da cidade e guarda os velhos pactos das ruas.\n'
                   '\n'
                   'Seu banco caminha sobre raízes quando ninguém olha, seu bule ferve poções imprevisíveis e seu '
                   'bando de aves serve como rede de espionagem gratuita para quem traz pão fresco e respeito.',
  'connections': [{'target_slug': 'solomon',
                   'relation_type': 'Velhos Companheiros',
                   'description': 'Divide o banco da praça e segredos antigos com o enxadrista Solomon há décadas.'},
                  {'target_slug': 'bebop',
                   'relation_type': 'Madrinha de Oficina',
                   'description': "Chama Bebop de 'o golem da Shelly' e ajuda a manter as juntas enferrujadas do "
                                  'gigante funcionando.'},
                  {'target_slug': 'kelvin',
                   'relation_type': 'Suspeita Mística',
                   'description': 'Sente que o espírito dentro da armadura gélida de Kelvin não é exatamente o homem '
                                  'que partiu para o norte.'},
                  {'target_slug': 'billy',
                   'relation_type': 'Avó Adotiva',
                   'description': 'Até o rebelde cabeça-de-bode baixa o tom de voz quando Baba estala a língua.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Suporte (Support)',
                  'description': 'Uma bruxa sorridente sentada em um banco ambulante cercado por dezenas de pombos '
                                 'atentos.',
                  'motives_tactics': 'Atrapalhar avanços com fios arcanos, curar aliados com chás suspeitos e usar '
                                     'enxames de aves para desorientar opressores.',
                  'difficulty': 13,
                  'threshold_major': 9,
                  'threshold_severe': 19,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Agulha de Fio Escarlate',
                  'weapon_range': 'Distante',
                  'weapon_damage': '2d6+3 mág.',
                  'experiences': [{'label': 'Sabedoria de Praça e Beco', 'bonus': 4},
                                  {'label': 'Herbalismo de Bule', 'bonus': 3}],
                  'features': [{'name': 'Fios Sugadores',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Threadsap',
                                'text': 'Baba tece um fio brilhante serpenteando até um ponto em alcance Distante, '
                                        'explodindo em nós de linha. Alvos em alcance Muito Próximo sofrem 2d8+2 de '
                                        'dano mágico e ficam presos até gastarem uma ação para se soltar.'},
                               {'name': 'Pernocas da Vovó',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Granny Long Legs',
                                'text': 'Quando ameaçada em Corpo a Corpo, seu banco cria pernas de madeira, saltando '
                                        'para alcance Próximo e concedendo resistência contra golpes físicos até o '
                                        'próximo turno.'},
                               {'name': 'Bebidinha da Baba',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': "Baba's Brew",
                                'text': 'Arremessa uma xícara fumegante em alcance Próximo. Role 1d4: 1–2 cura 2 PV de '
                                        'aliados próximos; 3 cria névoa de lentidão; 4 causa 2d8 de dano ácido mágico '
                                        'nos inimigos.'},
                               {'name': 'Alimentar os Pássaros',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Feed The Birds',
                                'text': 'Baba joga migalhas encantadas em até três alvos em alcance Próximo. Contagem '
                                        'Regressiva (2): a cada ação dos alvos o bando aperta o cerco (desvantagem '
                                        'para fugir) e ao zerar explode em bicadas causando 2d10+4 de dano.'}]},
  'gm_observations': {'non_combat_use': 'Excelente fonte de rumores e missões no Nível 1. Em vez de cobrar ouro, pede '
                                        'favores simples: levar um bolo para Miss Shelly, expulsar ratos de um '
                                        'santuário ou espionar um nobre.',
                      'world_hooks': ['O pombo Preston é na verdade um familiar que guarda a metade da alma jovem de '
                                      'Baba.',
                                      'Sua rival Mildred pode ser uma bruxa da Corte Carmesim tentando tomar o bosque '
                                      'central.',
                                      'Ela sabe qual ruína enterrada sob o parque desperta quando os sinos tocam à '
                                      'meia-noite.'],
                      'encounter_tip': 'Use-a como aliada de fundo que joga chás e segura inimigos com fios, raramente '
                                       'matando diretamente para manter o tom acolhedor e inquietante.'}},
 {'slug': 'bebop',
  'name': 'Bebop',
  'medieval_title': 'O Golem da Sucata Fiel',
  'quote': 'Eu não luto por glória na arena. Luto por cada moeda que compra remédio pra Senhora Shelly.',
  'image': 'assets/images/heroes/bebop.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Golem', 'Arena', 'Puxão'],
  'lore_original': "Um golem construído a partir de sucata pela viúva Shelly Fisher ('Miss Shelly') em seu "
                   'ferro-velho. Quando Shelly adoeceu gravemente, Bebop passou a lutar nas arenas brutais do Bear Pit '
                   'e entrou no ritual buscando a cura definitiva.\n'
                   '\n'
                   'Nutre rivalidade feroz com o lutador arrogante Lash, é protegido pelo carinho de Baba, Solomon e '
                   'da dupla Mo & Krill.',
  'lore_medieval': 'Um autômato colossal feito de placas de caldeira, correntes de guindaste e um núcleo de brasa '
                   'arcana, forjado por Mestra Shelly, uma velha ferreira viúva nos arredores da cidade. Sua voz sai '
                   'por um fole metálico, mas seu coração é mais gentil que o de muitos paladinos.\n'
                   '\n'
                   'Para pagar os alquimistas que tratam a tosse incurável de sua criadora, Bebop luta nos fossos '
                   'clandestinos de gladiadores sob as docas — lugar onde coleciona cicatrizes de aço e o ódio mortal '
                   'de Lash.',
  'connections': [{'target_slug': 'lash',
                   'relation_type': 'Rival Mortal de Arena',
                   'description': 'Os dois quebram ossos e armaduras no Fosso do Urso há anos; Lash o despreza por ser '
                                  "'sucata sem alma'."},
                  {'target_slug': 'baba',
                   'relation_type': 'Protetora da Família',
                   'description': 'Baba leva chás medicinais para Mestra Shelly sempre que Bebop parte em missão.'},
                  {'target_slug': 'mo-krill',
                   'relation_type': 'Apoiadores nos Fossos',
                   'description': 'Apostam pesado nas vitórias de Bebop e desviam remédios de guilda para a oficina de '
                                  'Shelly.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Um colosso de ferro batido com um olho verde brilhante e um gancho de corrente '
                                 'acoplado ao braço.',
                  'motives_tactics': 'Pescar alvos isolados com o gancho, colar bombas alquímicas nos inimigos e '
                                     'defender aliados mais frágeis com seu corpo metálico.',
                  'difficulty': 14,
                  'threshold_major': 13,
                  'threshold_severe': 24,
                  'hp': 9,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Punho-Caldeira & Feixe Rúnico',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '2d10+4 fís.',
                  'experiences': [{'label': 'Luta de Fosso Clandestino', 'bonus': 3},
                                  {'label': 'Forja e Sucata', 'bonus': 2}],
                  'features': [{'name': 'Garra',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Grapple Arm',
                                'text': 'Dispara sua corrente pesada contra um alvo em alcance Distante (Teste de '
                                        'Agilidade Dif. 14). Em falha, o alvo é puxado imediatamente para Corpo a '
                                        'Corpo ao lado de Bebop.'},
                               {'name': 'Bomba Pegajosa',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Sticky Bomb',
                                'text': 'Gruda uma carga alquímica rúnica em um alvo Corpo a Corpo. No fim da próxima '
                                        'ação do alvo, a bomba detona causando 2d10+3 de dano mágico a todos em '
                                        'alcance Muito Próximo.'},
                               {'name': 'Soco Explosivo',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Exploding Uppercut',
                                'text': 'Soca um inimigo Corpo a Corpo para o alto, arremessando-o até alcance '
                                        'Próximo. Onde ele cair, todos em alcance Muito Próximo sofrem 2d6+3 de dano '
                                        'físico.'},
                               {'name': 'Hiper-Raio',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Hyper Beam',
                                'text': 'Abre a escotilha do peito e dispara um raio contínuo de calor arcano em linha '
                                        'até alcance Distante. Alvos atingidos sofrem 2d12+4 de dano mágico e têm sua '
                                        'velocidade reduzida pela metade.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, os PJs podem conhecer Bebop na oficina de Mestra Shelly '
                                        'consertando carroças, ou sendo contratados para protegê-la enquanto ele é '
                                        'forçado a lutar no Fosso do Urso.',
                      'world_hooks': ['O núcleo no peito de Bebop veio de uma relíquia antiga da Guilda dos Artífices '
                                      '— McGinnis quer desmontá-lo.',
                                      'Se Shelly piorar, Bebop pode ser chantageado por Wraith a atacar uma caravana '
                                      'inocente.',
                                      'Crianças da Cidade Baixa o adoram como um guardião gentil de lata.'],
                      'encounter_tip': 'O combo clássico Garra -> Bomba Pegajosa -> Soco Explosivo transforma um '
                                       'inimigo em bomba viva jogada contra os próprios aliados dele.'}},
 {'slug': 'billy',
  'name': 'Billy',
  'medieval_title': 'O Rebelde Cabeça-de-Bode',
  'quote': 'Os lordes enchem a pança enquanto o povo apodrece na lama. Hora de quebrar os portões na cabeçada.',
  'image': 'assets/images/heroes/billy.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Revoltado', 'Corpo a Corpo', 'Acorrentador'],
  'lore_original': 'Originalmente humano, Billy transformou sua própria cabeça na de um bode furioso e se lançou nas '
                   'ruas contra o sistema que considera podre. Os Patronos sugerem que ele deseja reconstruir um mundo '
                   'novo sobre as cinzas dos poderosos.\n'
                   '\n'
                   'É aliado de protestos de Violet, flerta descaradamente com a górgona Vyper, respeita a velha Baba '
                   'e ainda resmunga por ter perdido uma aposta de xadrez para Solomon.',
  'lore_medieval': 'Um agitador das guildas pobres que aceitou uma maldição de metamorfose em uma taverna pagã para '
                   'ganhar chifres inquebráveis e voz de trovão. Hoje lidera motins contra coletores de impostos, '
                   'milícias nobres e banqueiros.\n'
                   '\n'
                   'Armado com um porrete ferrado e correntes de prisão partidas, Billy nem sempre sabe distinguir um '
                   'tirano de um aventureiro bem vestido — o que o coloca facilmente no caminho do grupo, seja como '
                   'rival barulhento ou aliado de revolta.',
  'connections': [{'target_slug': 'violet',
                   'relation_type': 'Camarada de Revolta',
                   'description': 'Picha panfletos e organiza manifestações ao lado da jovem artista Violet nos '
                                  'bairros operários.'},
                  {'target_slug': 'vyper',
                   'relation_type': 'Flerte Caótico',
                   'description': 'Vive trocando provocações e sorrisos tortos com a criminosa Vyper, para desespero '
                                  'dos guardas.'},
                  {'target_slug': 'solomon',
                   'relation_type': 'Dívida de Tabuleiro',
                   'description': 'Jura que o velho enxadrista Solomon trapaceou para ganhar suas últimas moedas na '
                                  'praça.'},
                  {'target_slug': 'baba',
                   'relation_type': 'Respeito Velho',
                   'description': "Chama Baba de 'madrinha' e nunca inicia motim perto dos pombos dela."}],
  'daggerheart': {'tier': 1,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Um agitador musculoso com cabeça de bode negro, jaqueta rasgada e correntes '
                                 'enroladas nos braços.',
                  'motives_tactics': 'Quebrar formações, derrubar oponentes voadores ou rápidos, prender o grupo em '
                                     'correntes e intimidar nobres.',
                  'difficulty': 11,
                  'threshold_major': 7,
                  'threshold_severe': 13,
                  'hp': 7,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Porrete Ferrado & Chifres',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '1d10+3 fís.',
                  'experiences': [{'label': 'Briga de Rua e Motim', 'bonus': 3},
                                  {'label': 'Agitar Multidões', 'bonus': 2}],
                  'features': [{'name': 'Tacada',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Bashdown',
                                'text': 'Billy desce o porrete com violência em alcance Muito Próximo, puxando alvos '
                                        'elevados ou saltando para o chão. Causa 1d10+2 de dano físico e derruba o '
                                        'alvo.'},
                               {'name': 'Chifrada',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Rising Ram',
                                'text': 'Avança de cabeça até alcance Próximo, lançando a si e a um inimigo no ar. Se '
                                        'acertar, o alvo fica Vulnerável e Billy ganha impulso para outra manobra '
                                        'imediata.'},
                               {'name': 'Alterado',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Blasted',
                                'text': 'Sempre que Billy acerta um golpe Corpo a Corpo, ele recupera o fôlego e o '
                                        'alvo sofre -1 em sua próxima jogada de defesa ou ataque até agir.'},
                               {'name': 'Acorrentados',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Chain Gang',
                                'text': 'Arremessa correntes espirituais em todos os inimigos em alcance Próximo. '
                                        'Alvos presos não podem usar habilidades de teleporte ou deslocamento e sofrem '
                                        '1d8+3 de dano se tentarem sair do alcance.'}]},
  'gm_observations': {'non_combat_use': 'Excelente antagonista ou contato de Nível 1! Pode barrar uma ponte cobrando '
                                        "'pedágio popular' dos nobres, ou precisar ser convencido em um debate de "
                                        'taverna antes que a briga comece.',
                      'world_hooks': ['O ritual que lhe deu cabeça de bode foi conduzido por um culto oculto nos '
                                      'bairros baixos que agora quer cobrá-lo.',
                                      'Se o grupo ajudar os trabalhadores da guilda, Billy vira o aliado mais '
                                      'barulhento e leal do distrito.'],
                      'encounter_tip': 'Como Boss de Nível 1, dê a Billy 3–4 Lacaios (Minions) amotinados para que '
                                       'suas correntes forcem o grupo a lutar cercado.'}},
 {'slug': 'calico',
  'name': 'Calico',
  'medieval_title': 'A Lâmina da Gata Sombria',
  'quote': 'A Ordem caça monstros por honra. Eu caço quem paga melhor — inclusive monstros de coroa.',
  'image': 'assets/images/heroes/calico.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Assassina', 'Furtividade', 'Felina'],
  'lore_original': 'Antiga caçadora condecorada da Sociedade Baxter que abandonou o código para se tornar assassina de '
                   'aluguel. Cinco anos atrás foi contratada por Maximilian Fairfax para matar o próprio filho '
                   '(Pocket), mas acabou poupando-o.\n'
                   '\n'
                   'É odiada pelo ex-colega Venator, desprezada como traidora por Shiv, caçada por Haze e querida pelo '
                   'gentil Porteiro e por Mo & Krill — que adoram sua gata espectral Ava.',
  'lore_medieval': 'Ex-patrulheira de elite da Ordem do Selo de Cinza que rasgou o juramento ao perceber que os '
                   'senhores feudais usavam caçadores como cães descartáveis. Hoje vende sua lâmina curva e seu '
                   'familiar felino negro, Ava, no mercado de contratos.\n'
                   '\n'
                   'Rumores dizem que foi paga pelo Duque Fairfax para silenciar o herdeiro Arin, mas deixou a presa '
                   'escapar viva — um erro ou uma jogada calculada que mantém toda a guilda de olhos nela.',
  'connections': [{'target_slug': 'pocket',
                   'relation_type': 'Alvo Poupado',
                   'description': 'Aceitou o ouro para matar Pocket anos atrás, mas permitiu sua fuga; observa o '
                                  'herdeiro das sombras.'},
                  {'target_slug': 'venator',
                   'relation_type': 'Desprezo Mútuo',
                   'description': 'Padre Venator a vê como uma mercenária apóstata que vendeu a cruz por prata.'},
                  {'target_slug': 'haze',
                   'relation_type': 'Caçada Ativa',
                   'description': 'A agente Haze possui mandato selado para capturar ou executar Calico.'},
                  {'target_slug': 'grey-talon',
                   'relation_type': 'Antigo Mentor',
                   'description': 'Grey Talon lamenta profundamente vê-la trocar a caça justa por assassinatos '
                                  'políticos.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Furtivo (Skulk)',
                  'description': 'Uma assassina elegante de chapéu escuro e capa curta, acompanhada por uma gata negra '
                                 'de olhos espectrais.',
                  'motives_tactics': 'Espionar usando o corpo da gata, emboscar alvos isolados com bombas e lâminas, e '
                                     'desaparecer nas sombras ao menor sinal de cerco.',
                  'difficulty': 17,
                  'threshold_major': 17,
                  'threshold_severe': 30,
                  'hp': 7,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Sabre Curto & Dardos Ocultos',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '3d8+4 fís.',
                  'experiences': [{'label': 'Assassinato por Contrato', 'bonus': 4},
                                  {'label': 'Rastreamento da Ordem', 'bonus': 3}],
                  'features': [{'name': 'Bombas Apáticas',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Gloom Bombs',
                                'text': 'Lança um cacho de esferas sombrias em alcance Próximo que detonam em '
                                        'sequência. Inimigos na área sofrem 3d8+3 de dano mágico.'},
                               {'name': 'Salto Cortante',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Leaping Slash',
                                'text': 'Salta até alcance Próximo e gira o sabre em arco, atingindo até dois alvos '
                                        'Corpo a Corpo por 3d8+4 de dano físico.'},
                               {'name': 'Ava',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Ava',
                                'text': 'Calico pode transferir sua consciência para a gata Ava, movendo-se em alta '
                                        'velocidade sem despertar suspeitas de guardas comuns e recebendo vantagem em '
                                        'testes de Furtividade.'},
                               {'name': 'Retornar às Sombras',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Return to Shadows',
                                'text': 'Dissolve-se em uma nuvem de tinta sombria, tornando-se Intangível e Oculta '
                                        'até seu próximo turno enquanto desliza até alcance Distante e fere quem '
                                        'atravessa por 3d6+5 de dano mágico.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, os PJs podem ser vigiados pela gata Ava em uma estalagem sem '
                                        'saber que pertencem a um contrato de Calico — ou podem negociar com ela em '
                                        'silêncio, já que ela raramente mata de graça.',
                      'world_hooks': ['Ela sabe quem realmente encomendou a queda da casa de Pocket e guarda a carta '
                                      'selada como seguro de vida.',
                                      'Se os PJs oferecerem uma recompensa maior ou um segredo valioso, ela troca de '
                                      'lado sem remorso.'],
                      'encounter_tip': 'Nunca deixe Calico parada frente a frente: use Salto Cortante para atravessar '
                                       'a linha da vanguarda e Retorno às Sombras sempre que dois PJs a cercarem.'}},
 {'slug': 'celeste',
  'name': 'Celeste',
  'medieval_title': 'A Filha da Luz Oculta',
  'quote': 'Sorrisos de circo compram segurança barata. Mas se mexerem com a minha família, vão ver o que o chifre '
           'esconde.',
  'image': 'assets/images/heroes/celeste.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Feérica', 'Luz', 'Truqueira'],
  'lore_original': 'Um unicórnio disfarçado à vista de todos em um show de curiosidades de Coney Island. Luta no '
                   'ritual para salvar seu amigo atirador de facas, Blockhead Lenny, que vendeu parte da própria '
                   'alma.\n'
                   '\n'
                   'Forma uma família escolhida amada por Mo & Krill, Abrams, Infernus e Solomon, e confronta Wraith '
                   'para perdoar a dívida de um amigo chamado Dutch.',
  'lore_medieval': 'Uma criatura feérica luminosa — último vestígio dos antigos unicórnios — que assumiu forma humana '
                   'e trabalha como ilusionista em uma trupe itinerante de saltimbancos. Sob a maquiagem teatral, '
                   'protege os párias da companhia.\n'
                   '\n'
                   'Quando o atirador de facas da trupe perdeu metade de sua alma em um pacto de taverna, Celeste '
                   'decidiu usar seu brilho arcano para enfrentar senhores do crime e quebrar contratos infernais.',
  'connections': [{'target_slug': 'wraith',
                   'relation_type': 'Cobrança de Alma',
                   'description': 'Exige que a chefe do submundo rasgue a promissória de sangue que mantém seu amigo '
                                  'da trupe cativo.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Amigo Protetor',
                   'description': 'Abrams sempre pergunta pelos artistas da trupe e passa informações sobre '
                                  'compradores de relíquias feéricas.'},
                  {'target_slug': 'solomon',
                   'relation_type': 'Conselheiro',
                   'description': "Chama Solomon de 'Sol' e confia nele para guardar segredos sobre sua verdadeira "
                                  'natureza feérica.'},
                  {'target_slug': 'mo-krill',
                   'relation_type': 'Família das Ruas',
                   'description': 'Os dois subterrâneos adoram o circo dela e mantêm caçadores de recompensas longe de '
                                  'sua carroça.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Suporte (Support)',
                  'description': 'Uma artista teatral de cabelos perolados e olhar luminoso que conjura prismas e '
                                 'adagas de luz.',
                  'motives_tactics': 'Proteger aliados com barreiras de cristal, punir quem ataca os vulneráveis e '
                                     'cegar agressores para facilitar fugas.',
                  'difficulty': 14,
                  'threshold_major': 10,
                  'threshold_severe': 20,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Lâminas de Prisma',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '2d6+4 mág.',
                  'experiences': [{'label': 'Ilusionismo de Trupe', 'bonus': 3},
                                  {'label': 'Graça Feérica', 'bonus': 3}],
                  'features': [{'name': 'Fome de Luz',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Light Eater',
                                'text': 'Dispara um cone de clarão feérico em alcance Próximo. Alvos marcados recebem '
                                        '+1d6 de dano mágico extra na próxima vez que forem feridos por qualquer '
                                        'aliado.'},
                               {'name': 'Truque Deslumbrante',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Dazzling Trick',
                                'text': 'Quando um aliado em alcance Próximo for atacado, cria um escudo prismático '
                                        'reduzindo o dano em 1d8. Se o escudo quebrar, explode em clarão silenciando '
                                        'inimigos adjacentes até a próxima rodada.'},
                               {'name': 'Adagas Radiantes',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Radiant Daggers',
                                'text': 'Invoca um feixe celeste sobre um ponto em alcance Distante, cravando lâminas '
                                        'de luz que causam 2d10+3 de dano mágico na área.'},
                               {'name': 'Maravilha Brilhante',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Shining Wonder',
                                'text': 'Lança uma esfera solar lenta que atravessa o campo em alcance Distante, '
                                        'causando 2d8+4 de dano mágico e reduzindo a força dos golpes inimigos até o '
                                        'fim da cena.'}]},
  'gm_observations': {'non_combat_use': 'A trupe de Celeste pode chegar à vila dos PJs logo no Nível 1. Ela pode ler '
                                        'cartas, curar feridos nos bastidores ou pedir ajuda para recuperar um objeto '
                                        'roubado sem revelar que é um unicórnio.',
                      'world_hooks': ['Colecionadores nobres pagariam um castelo por um fio de crina ou chifre de '
                                      'unicórnio verdadeiro.',
                                      'Sua trupe funciona como rede ambulante de mensagens entre várias cidades do '
                                      'reino.'],
                      'encounter_tip': 'Use Truque Deslumbrante para criar momentos heróicos protegendo um PJ à beira '
                                       'da morte, mostrando sua natureza feérica num clarão cegante.'}},
 {'slug': 'deadman-danny',
  'name': 'Deadman Danny',
  'medieval_title': 'O Arauto Alado da Casa Fairfax',
  'quote': 'Atenção, plebeus! Contemplem o novo elmo-foguete da Forja Fairfax — garantia vitalícia ou sua morte de '
           'volta!',
  'image': 'assets/images/heroes/deadman-danny.png',
  'faction': 'Guilda dos Artífices',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Aéreo', 'Alquimista', 'Exibido'],
  'lore_original': 'Testador e garoto-propaganda estridente das Indústrias Fairfax. Usa o ritual como vitrine de '
                   'marketing para provar os protótipos da empresa e conquistar o reconhecimento de Maximilian '
                   'Fairfax, a quem vê como figura paterna.\n'
                   '\n'
                   "Admira a engenheira McGinnis ('Maggie'), evita matar Pocket para não enfurecer Maximilian e é "
                   'odiado pelo Rat King por ter estrelado um comercial de veneno que matou 31 ratos.',
  'lore_medieval': 'Um ex-acrobata esquelético mantido de pé por correias alquímicas e um par de propulsores a óleo de '
                   'fogo-grego forjados pela poderosa Casa Fairfax. Atua como bardo-mercenário e testador de '
                   'engenhocas bélicas da família.\n'
                   '\n'
                   'Mais preocupado em fazer espetáculo diante de lordes e multidões do que com moralidade, sobrevoa '
                   'campos de batalha espalhando óleo inflamável e gritando slogans patrocinados pelo Duque Fairfax.',
  'connections': [{'target_slug': 'mcginnis',
                   'relation_type': 'Fã Declarado',
                   'description': "Chama McGinnis de 'Maggie' e implora que ela assine e melhore suas asas "
                                  'alquímicas.'},
                  {'target_slug': 'pocket',
                   'relation_type': 'Receio Corporativo',
                   'description': 'Tem pavor de ferir Pocket em combate e descobrir tarde demais que o velho duque o '
                                  'queria vivo.'},
                  {'target_slug': 'rat-king',
                   'relation_type': 'Inimigo Jurado dos Túneis',
                   'description': 'O Rei dos Ratos colocou prêmio pela cabeça de Danny depois que seu novo veneno '
                                  'exterminou dezenas de súditos.'}],
  'daggerheart': {'tier': 2,
                  'type': 'À Distância (Ranged)',
                  'description': 'Um cavaleiro-esqueleto de óculos de aviador e mochilas de cobre fumegantes jorrando '
                                 'faíscas.',
                  'motives_tactics': 'Manter altitude constante, saturar o chão com óleo inflamável e arremessar alvos '
                                     'de grandes alturas para impressionar espectadores.',
                  'difficulty': 15,
                  'threshold_major': 9,
                  'threshold_severe': 18,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Virotes de Pólvora & Óleo',
                  'weapon_range': 'Distante',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Acrobacia com Propulsor', 'bonus': 3},
                                  {'label': 'Teatralidade Mercantil', 'bonus': 3}],
                  'features': [{'name': 'Rajada Agourenta',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Strix Salvo',
                                'text': 'Dispara cinco dardos explosivos ao longo de uma linha em alcance Distante. Os '
                                        'dardos cravam e detonam após um instante, causando 2d8+3 de dano mágico em '
                                        'quem estiver na linha.'},
                               {'name': 'Quimera V1',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Chimera Mk1',
                                'text': 'Danny voa livremente pelo campo, mas se usar manobras aéreas em dois turnos '
                                        'seguidos suas caldeiras superaquecem (marca 1 Estresse ou pousa forçado).'},
                               {'name': 'Alijar Combustível',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Jettison Fuel',
                                'text': 'Despeja óleo ardente sobre um alvo em alcance Próximo. O alvo entra Em Chamas '
                                        'e sofre +1d4 de dano de armas físicas até apagar o óleo.'},
                               {'name': 'Fechar Negócio',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Close The Deal',
                                'text': 'Danny mergulha do céu, agarra um alvo em alcance Próximo, sobe alto e o '
                                        'esmaga contra o chão, causando 2d12+4 de dano físico e deixando ambos '
                                        'expostos.'}]},
  'gm_observations': {'non_combat_use': 'Pode surgir em uma feira medieval vendendo poções suspeitas ou exibindo uma '
                                        'engenhoca voadora defeituosa da Casa Fairfax. Excelente alívio cômico com '
                                        'fundo sombrio corporativo.',
                      'world_hooks': ['Seus contratos com a Casa Fairfax escondem cláusulas que transformam '
                                      'trabalhadores mortos em testadores reanimados.',
                                      'Rat King pode contratar os PJs especificamente para sabotar os tanques de '
                                      'veneno de Danny.'],
                      'encounter_tip': 'Explore o superaquecimento das Quimera V1: dê aos jogadores pistas visuais de '
                                       'fumaça vermelha quando estiver vulnerável a ser derrubado do ar.'}},
 {'slug': 'the-doorman',
  'name': 'The Doorman',
  'medieval_title': 'O Porteiro da Estalagem Baronesa',
  'quote': 'Sua chave está pronta, viajante. Só não entre pelo corredor errado — a saída fica um século atrás.',
  'image': 'assets/images/heroes/the-doorman.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Entidade', 'Portais', 'Anfitrião'],
  'lore_original': 'Uma entidade antiga e impecavelmente educada que trabalha como porteiro do Hotel Baroness. Entrou '
                   "no ritual apenas para visitar os Patronos — que chama de 'velhos amigos' — antes de voltar ao seu "
                   'posto.\n'
                   '\n'
                   'Hospeda Mirage, Apollo, Calico e Wraith (a quem aprecia pelas gorjetas generosas), mas detesta a '
                   'grosseria de Lady Geist. Solomon conhece sua verdadeira natureza, Venator sente seu poder '
                   'ancestral e Seven tenta decifrar seus segredos.',
  'lore_medieval': 'Aparenta ser um jovem mordomo ruivo de uniforme impecável e sorriso tranquilo parado diante da '
                   'Estalagem da Baronesa, um prédio impossível cujas portas dão para cidades distantes e quartos sem '
                   'janelas.\n'
                   '\n'
                   'Ninguém sabe há quantos séculos ele recebe viajantes. Ele jamais recusa hospedagem a quem paga com '
                   'educação e respeito, mas hóspedes arrogantes descobrem que a suíte reservada pode ser um labirinto '
                   'infinito fora do tempo.',
  'connections': [{'target_slug': 'solomon',
                   'relation_type': 'Conhecimento Antigo',
                   'description': 'Solomon é um dos poucos mortais que sabem o que The Doorman realmente é sob a libré '
                                  'de porteiro.'},
                  {'target_slug': 'lady-geist',
                   'relation_type': 'Antipatia Cortês',
                   'description': 'Acha Lady Geist insuportavelmente arrogante e recusa favores extras quando ela '
                                  'visita a Estalagem.'},
                  {'target_slug': 'mirage',
                   'relation_type': 'Hóspede de Honra',
                   'description': 'Mantém aposentos reservados para o emissário dos Djinn e sua senhora Nashala.'},
                  {'target_slug': 'seven',
                   'relation_type': 'Alvo de Estudo',
                   'description': 'Seven tenta desvendar a arquitetura extraplanar das portas do mordomo para '
                                  'aplicá-la à própria ascensão.'}],
  'daggerheart': {'tier': 4,
                  'type': 'Social',
                  'description': 'Um porteiro cortês de luvas brancas, sino de latão na mão e chaves que destrancam '
                                 'espaços impossíveis.',
                  'motives_tactics': 'Manter a etiqueta absoluta, redirecionar agressões através de portais e banir '
                                     'perturbadores para corredores sem fim até aprenderem modos.',
                  'difficulty': 19,
                  'threshold_major': 24,
                  'threshold_severe': 44,
                  'hp': 8,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Chave Mestra & Sino de Latão',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '4d8+10 mág.',
                  'experiences': [{'label': 'Hospitalidade Planar', 'bonus': 4},
                                  {'label': 'Leitura de Hóspedes', 'bonus': 4}],
                  'features': [{'name': 'Sineta',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Call Bell',
                                'text': 'Arremessa uma nota sonora de sino que atinge em alcance Próximo (4d8+10 de '
                                        'dano mágico) e ressoa explodindo em onda de choque logo em seguida.'},
                               {'name': 'Portal',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Doorway',
                                'text': 'Abre duas portas conectadas em qualquer superfície até alcance Distante. '
                                        'Aliados e projéteis atravessam instantaneamente de uma à outra.'},
                               {'name': 'Carrinho de Bagagem',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Luggage Cart',
                                'text': 'Um carrinho espectral de latão desliza em linha reta pelo campo, varrendo e '
                                        'puxando todos os inimigos na rota e causando 4d6+10 de dano mágico.'},
                               {'name': 'Hóspede do Hotel',
                                'kind': 'Ação',
                                'cost': '2 Medo',
                                'source_ability': 'Hotel Guest',
                                'text': 'Bane a mente e o corpo de um alvo em alcance Próximo para o corredor '
                                        'dimensional do hotel. O alvo precisa vencer um desafio de Presença/Agilidade '
                                        '(Dif. 19) em 2 turnos para alcançar o elevador de saída ou sofre 4d12+14 de '
                                        'dano psíquico.'}]},
  'gm_observations': {'non_combat_use': 'Brilha MUITO com grupo Nível 1! Ele é uma entidade de Tier 4 que simplesmente '
                                        'não luta contra aventureiros educados: pode servir como base segura, vendedor '
                                        'de chaves de atalho entre cidades ou juiz neutro em negociações.',
                      'world_hooks': ['A Estalagem da Baronesa aparece em diferentes reinos quando o grupo mais '
                                      'precisa de abrigo — mas cada estadia custa uma lembrança ou uma promessa '
                                      'futura.',
                                      'Um antigo quarto trancado guarda uma relíquia que nunca deveria sair de lá.'],
                      'encounter_tip': 'Mesmo se provocado, prefira banir o PJ mal-educado para um corredor '
                                       'labiríntico (Hóspede do Hotel) onde ele precisa pedir desculpas para sair, em '
                                       'vez de apenas causar dano bruto.'}},
 {'slug': 'drifter',
  'name': 'Drifter',
  'medieval_title': 'O Errante da Noite Eterna',
  'quote': 'Leis de barão, juramentos de caçador... tudo tem o mesmo gosto ferroso quando abre a garganta.',
  'image': 'assets/images/heroes/drifter.png',
  'faction': 'Corte Carmesim',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Vampiro', 'Caçador', 'Terror'],
  'lore_original': "Um vampiro feral com séculos de idade que ainda chama a cidade pelo velho nome colonial de 'Nova "
                   "Amsterdã'. Ao contrário dos vampiros aristocráticos, despreza títulos, luxos e leis das baronias — "
                   'lutando apenas pela matança.\n'
                   '\n'
                   'Escapou de Grey Talon por gerações, conheceu Shiv antes da Sociedade Baxter, é amigo antigo do '
                   'demônio Oathkeeper e compartilha ódio visceral com Silver e Padre Venator.',
  'lore_medieval': 'Um nosferatu ancestral de sobretudo sujo de barro e garras negras que assombra estradas ermas e '
                   'tavernas de fronteira há mais de trezentos anos. Os senhores vampiros da Corte Carmesim o '
                   'declararam proscrito porque ele caça quem bem entende.\n'
                   '\n'
                   'Para Drifter, guerras entre reinos são apenas banquetes ambulantes. O cheiro de sangue fresco o '
                   'guia por léguas na escuridão.',
  'connections': [{'target_slug': 'grey-talon',
                   'relation_type': 'Presa de Gerações',
                   'description': 'Foge e provoca o veterano caçador Grey Talon há décadas em caçadas sangrentas.'},
                  {'target_slug': 'shiv',
                   'relation_type': 'Cúmplice do Passado',
                   'description': 'Conheceu Shiv quando ambos deixavam trilhas de cadáveres antes do jovem tentar se '
                                  'redimir na Ordem.'},
                  {'target_slug': 'silver',
                   'relation_type': 'Fracasso e Ódio',
                   'description': 'A caçadora lobisomem Silver jura vingança por ter falhado em detê-lo no passado.'},
                  {'target_slug': 'venator',
                   'relation_type': 'Inimizade Sagrada',
                   'description': 'Padre Venator e Drifter prometem arrancar o coração um do outro ao primeiro '
                                  'encontro.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Solo',
                  'description': 'Um predador vampírico sorridente e esfarrapado cuja simples presença apaga tochas e '
                                 'desperta pânico.',
                  'motives_tactics': 'Perseguir o alvo mais ferido, isolar vítimas na escuridão absoluta e dilacerar '
                                     'em alcance mínimo.',
                  'difficulty': 18,
                  'threshold_major': 19,
                  'threshold_severe': 34,
                  'hp': 10,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Garras Feral de Sangue',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '3d10+5 fís.',
                  'experiences': [{'label': 'Caçada Noturna Ancestral', 'bonus': 4},
                                  {'label': 'Desprezo pela Nobreza', 'bonus': 3}],
                  'features': [{'name': 'Implacável (2)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Drifter pode receber foco até 2 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Lacerar',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Rend',
                                'text': 'Golpeia em cone Corpo a Corpo causando 3d8+4 de dano mágico cortante. Alvos '
                                        'em contato direto sofrem +1d8 de dano extra.'},
                               {'name': 'Marca do Perseguidor',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': "Stalker's Mark",
                                'text': 'Lança uma marca sangrenta em alcance Distante causando 2d6+3 de dano e '
                                        'permitindo que Drifter reative a habilidade para surgir imediatamente atrás '
                                        'do alvo marcado.'},
                               {'name': 'Cheiro de Sangue',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Bloodscent',
                                'text': 'Inimigos abaixo da metade dos PV deixam rastros rubros visíveis até atrás de '
                                        'paredes; Drifter causa +1d8 de dano extra contra alvos feridos e isolados.'},
                               {'name': 'Noite Eterna',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Eternal Night',
                                'text': 'Apaga todas as fontes de luz em alcance Distante por 3 turnos. Os PJs só '
                                        'enxergam em alcance Muito Próximo, enquanto Drifter vê cada batimento '
                                        'cardíaco e ataca com vantagem.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, Drifter não precisa atacar o grupo: ele pode passar pela mesma '
                                        'estalagem chuvosa deixando uma mensagem sangrenta para Shiv, ou até pagar os '
                                        'PJs para caçar um vampiro nobre rival.',
                      'world_hooks': ['Ele sabe o nome antigo da cidade antes de ela ser reconstruída sobre ruínas '
                                      'vampíricas.',
                                      'A Corte Carmesim pode oferecer anistia aos PJs se trouxerem a cabeça de Drifter '
                                      '— uma armadilha suicida em níveis baixos.'],
                      'encounter_tip': 'Use Noite Eterna junto com Ambiente de neblina ou floresta fechada. Se um PJ '
                                       'estiver ferido, Drifter muda de alvo imediatamente pelo Faro de Sangue.'}},
 {'slug': 'dynamo',
  'name': 'Dynamo',
  'medieval_title': 'O Erudito do Vazio Estelar',
  'quote': 'A fenda desfez minha carne, mas não minha paciência — nem o amor que jurei à Marla há trinta e um '
           'invernos.',
  'image': 'assets/images/heroes/dynamo.png',
  'faction': 'Guilda dos Artífices',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Erudito', 'Gravitacional', 'Protetor'],
  'lore_original': 'Um gentil professor universitário transformado em um ser de energia estelar aprisionado em um '
                   'traje de contenção após um experimento de fenda espacial no Central Park. Participa do ritual '
                   'esperando recuperar um corpo humano para sua esposa Marla.\n'
                   '\n'
                   'É padrinho de Pocket, professor de Sophia (irmã adotiva de Ivy) e velho amigo do explorador '
                   'Kelvin.',
  'lore_medieval': 'Antes um respeitado astrônomo e mestre da Real Academia, o Doutor acabou sugado por um astrolábio '
                   'amaldiçoado que rompeu o véu entre as estrelas. Seu corpo agora é pura nebulosa contida dentro de '
                   'uma armadura de bronze com visor de vidro.\n'
                   '\n'
                   'Apesar da aparência assustadora de golens estelares, Dynamo continua sendo um tutor paciente que '
                   'corrige pergaminhos, ensina jovens aprendizes e sonha apenas em sentir o toque da mão de sua '
                   'esposa sem queimá-la com magia pura.',
  'connections': [{'target_slug': 'pocket',
                   'relation_type': 'Padrinho Devoto',
                   'description': 'É padrinho de Arin (Pocket) e um dos poucos que o protegem das armadilhas de seu '
                                  'pai tirano.'},
                  {'target_slug': 'ivy',
                   'relation_type': 'Tutor da Família',
                   'description': 'Ensina astronomia e história antiga para Sophia, a irmã humana adotiva da gárgula '
                                  'Ivy.'},
                  {'target_slug': 'kelvin',
                   'relation_type': 'Colega de Pesquisa',
                   'description': 'Debatia portais astrais com Kelvin antes da fatídica expedição ártica.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Suporte (Support)',
                  'description': 'Uma armadura de latão abobadada preenchida por poeira de estrelas dourada, gentil '
                                 'até na batalha.',
                  'motives_tactics': 'Manter aliados vivos com auras restauradoras, resgatar companheiros cercados '
                                     'para dentro do éter e abrir caminho com gravidade.',
                  'difficulty': 14,
                  'threshold_major': 11,
                  'threshold_severe': 21,
                  'hp': 7,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Descarga Estelar',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '2d8+3 mág.',
                  'experiences': [{'label': 'Astrolábios e Fendas', 'bonus': 4},
                                  {'label': 'Paciência de Tutor', 'bonus': 3}],
                  'features': [{'name': 'Pulso Cinético',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Kinetic Pulse',
                                'text': 'Libera uma onda gravitacional pelo chão até alcance Próximo. Inimigos na '
                                        'faixa sofrem 2d8+3 de dano mágico e são erguidos e derrubados.'},
                               {'name': 'Emaranhamento Quântico',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Quantum Entanglement',
                                'text': 'Quando um ataque atingir Dynamo ou um aliado em alcance Muito Próximo, ambos '
                                        'desaparecem em um flash estelar e reaparecem em alcance Próximo sem sofrer '
                                        'dano.'},
                               {'name': 'Aurora Revigorante',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Rejuvenating Aurora',
                                'text': 'Emite um brilho cósmico por 2 rodadas: todos os aliados em alcance Próximo '
                                        'recuperam 1 PV ou 1 Estresse por turno.'},
                               {'name': 'Singularidade',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Singularity',
                                'text': 'Abre um vórtice gravitacional por 1 turno inteiro: puxa todos os inimigos em '
                                        'alcance Próximo para o centro, deixando-os Atordoados e causando 2d12+4 de '
                                        'dano mágico.'}]},
  'gm_observations': {'non_combat_use': 'Tutor perfeito de Nível 1! Pode analisar artefatos estranhos que o grupo '
                                        'encontrar em masmorras e pedir componentes raros para tentar reconstruir seu '
                                        'corpo humano.',
                      'world_hooks': ['O mesmo acidente estelar que transformou Dynamo pode ter originado a magia '
                                      'selvagem em uma região do seu mapa.',
                                      'Sinclair procura Dynamo buscando ajuda para separar as duas almas presas no '
                                      "manequim — e Dynamo insiste em 'terapia de casal'."],
                      'encounter_tip': 'Como aliado de combate, evite roubar o brilho do grupo com Singularidade; '
                                       'use-a para segurar reforços enquanto os jogadores brilham no ataque.'}}]
