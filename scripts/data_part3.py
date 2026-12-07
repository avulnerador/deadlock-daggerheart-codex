# Part 3 of 4: Heroes 23-33

HEROES_PART_3 = [{'slug': 'mirage',
  'name': 'Mirage',
  'medieval_title': 'O Emissário dos Gênios do Deserto',
  'quote': 'Cada gota de areia nesta ampulheta é uma promessa feita à Senhora Nashala. E eu nunca quebro um juramento.',
  'image': 'assets/images/heroes/mirage.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Emissário', 'Tempestade', 'Teleporte'],
  'lore_original': 'Enviado devoto lutando em nome de Nashala Dion para comprar terras no Wyoming e garantir um lar '
                   'permanente para o povo Djinn após séculos de deslocamento.\n'
                   '\n'
                   'É hóspede frequente de The Doorman no Hotel Baroness, inimigo jurado da organização Paradox e alvo '
                   'de uma paixão secreta da jovem bibliomante Paige.',
  'lore_medieval': 'Um diplomata-guardião das dunas orientais que veste mantos bordados a ouro e carrega o selo de '
                   'Nashala Dion, regente dos Gênios exilados. Viajou por mares e desertos para negociar junto ao rei '
                   'terras protegidas onde seu povo possa erguer uma cidade livre sem escravidão mágica.\n'
                   '\n'
                   'Educado, implacável e disciplinado, combate ladrões de relíquias com tornados de areia e '
                   'escaravelhos ígneos.',
  'connections': [{'target_slug': 'paradox',
                   'relation_type': 'Inimigo Jurado',
                   'description': 'A guilda Paradox roubou artefatos sagrados dos Djinn; Mirage jurou recuperar cada '
                                  'peça.'},
                  {'target_slug': 'the-doorman',
                   'relation_type': 'Hóspede Antigo',
                   'description': 'Mantém aposentos na Estalagem da Baronesa para reuniões diplomáticas secretas.'},
                  {'target_slug': 'paige',
                   'relation_type': 'Admiradora Discreta',
                   'description': 'Paige fica sem jeito perto dele nas bibliotecas enquanto tenta ajudá-lo a traduzir '
                                  'mapas antigos.'},
                  {'target_slug': 'sinclair',
                   'relation_type': 'Elogio Sincero',
                   'description': 'Apreciou sinceramente o espetáculo mágico dos Sinclair e lamenta a maldição do '
                                  'casal.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Furtivo (Skulk)',
                  'description': 'Um emissário elegante de barba bem aparada, casaco púrpura bordado e escaravelhos '
                                 'flamejantes orbitando a mão.',
                  'motives_tactics': 'Marcar inimigos para detonações tardias, atravessar defesas em redemoinho de '
                                     'areia e surgir onde aliados precisam de reforço.',
                  'difficulty': 15,
                  'threshold_major': 10,
                  'threshold_severe': 21,
                  'hp': 7,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Besta-Lança do Simoom',
                  'weapon_range': 'Distante',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Diplomacia dos Gênios', 'bonus': 4},
                                  {'label': 'Navegação do Deserto', 'bonus': 3}],
                  'features': [{'name': 'Escaravelhos de Fogo',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Fire Scarabs',
                                'text': 'Libera três escaravelhos flamejantes que infestam alvos em alcance Próximo, '
                                        'drenando 1 PV para curar Mirage e reduzindo o dano dos ataques infestados até '
                                        'o fim do turno.'},
                               {'name': 'Diabo de Poeira',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Dust Devil',
                                'text': 'Transforma-se em tornado cortante e avança até alcance Próximo, erguendo '
                                        'inimigos na rota por 2d8+3 de dano mágico e deixando-os desorientados.'},
                               {'name': 'Marca do Djinn',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': "Djinn's Mark",
                                'text': 'Seus golpes deixam selos crescentes no alvo; Mirage pode estalar os dedos '
                                        'como ação livre para detonar as marcas causando 2d6+3 de dano mágico extra.'},
                               {'name': 'Viajante',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Traveler',
                                'text': 'Após breve invocação, Mirage desfaz-se em areia dourada e surge '
                                        'instantaneamente ao lado de qualquer aliado ou inimigo visível no mapa, '
                                        'atacando com vantagem.'}]},
  'gm_observations': {'non_combat_use': 'Excelente patrono diplomático desde o Nível 1: contrata aventureiros para '
                                        'mapear terras antigas, escoltar caravanas ou recuperar lâmpadas e selos Djinn '
                                        'roubados por Paradox.',
                      'world_hooks': ['Um duque local prometeu terras estéreis aos Djinn esperando que eles morram ou '
                                      'sirvam de exército gratuito.',
                                      'Nashala Dion está presa em uma relíquia que Mirage ainda tenta libertar em '
                                      'segredo.'],
                      'encounter_tip': 'Use Viajante para transformar o campo inteiro em território dele — aparecendo '
                                       'na retaguarda para salvar um aliado ou surpreender o grupo.'}},
 {'slug': 'mo-krill',
  'name': 'Mo & Krill',
  'medieval_title': 'Os Senhores dos Túneis Subterrâneos',
  'quote': 'Krill cuida dos tiros; Mo cuida das escavações. E nós dois cuidamos de quem mexer com o garoto Pocket!',
  'image': 'assets/images/heroes/mo-krill.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Dupla', 'Subterrâneo', 'Imobilizador'],
  'lore_original': "Dupla do submundo dos 'Tunnel Rats': Mo, a toupeira gigante e pacífica, e Krill, o pequeno "
                   'gângster armado montado em seus ombros. Protegeram Pocket como família após o atentado aos 18 '
                   'anos.\n'
                   '\n'
                   'Jogam pôquer com Wraith e Abrams, ajudam Miss Shelly, apostam em Bebop, adoram a gata de Calico, '
                   'são rivais de território do Rat King e se recusam a dar bola para a paixão esquisita de Vyper.',
  'lore_medieval': 'Uma parceria lendária dos esgotos e minas sob a cidade: Mo, uma fera-toupeira imensa de '
                   'temperamento calmo, e Krill, um astuto contrabandista de boina armada sentado sobre suas costas. '
                   'Controlam as rotas secretas sob as muralhas.\n'
                   '\n'
                   'Quando o jovem herdeiro Pocket fugiu ensanguentado de assassinos nobres, a dupla o escondeu nos '
                   'túneis e o adotou. São informantes generosos — desde que você não chame Mo de rato.',
  'connections': [{'target_slug': 'pocket',
                   'relation_type': 'Família Adotiva',
                   'description': 'Abriga e protege Pocket nos túneis subterrâneos contra os assassinos do Duque '
                                  'Fairfax.'},
                  {'target_slug': 'rat-king',
                   'relation_type': 'Rivalidade Subterrânea',
                   'description': 'Disputam rotas, túneis e respeito com o Rei dos Ratos nos esgotos profundos.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Velhos Colegas',
                   'description': 'Sentam na mesma mesa de cartas de Wraith e compartilham pistas com o detetive.'},
                  {'target_slug': 'bebop',
                   'relation_type': 'Patrocínio de Arena',
                   'description': 'Apostam em Bebop nos fossos e levam suprimentos escondidos para Mestra Shelly.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Uma toupeira colosal com um contrabandista esperto montado em uma sela de ferro '
                                 'sobre as costas.',
                  'motives_tactics': 'Escavar sob a linha inimiga, cegar atiradores com jatos de areia e prender um '
                                     'alvo perigoso no Combo até neutralizá-lo.',
                  'difficulty': 14,
                  'threshold_major': 13,
                  'threshold_severe': 24,
                  'hp': 9,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Bacamarte de Krill & Garras de Mo',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Túneis e Contrabando', 'bonus': 4},
                                  {'label': 'Cooperação Perfeita', 'bonus': 3}],
                  'features': [{'name': 'Desprezo',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Scorn',
                                'text': 'Mo ruge e esmaga o chão ao redor em alcance Muito Próximo, causando 2d6+3 de '
                                        'dano físico nos inimigos e recuperando 1 PV para a dupla.'},
                               {'name': 'Entocar',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Burrow',
                                'text': 'Mergulham na terra ganhando resistência contra todos os ataques enquanto '
                                        'avançam até alcance Distante; ao emergir, lançam inimigos adjacentes para o '
                                        'ar por 2d8+2 de dano.'},
                               {'name': 'Punhado de Areia',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Sand Blast',
                                'text': 'Krill dispara um jato de areia alquímica em cone Próximo: alvos falham em '
                                        'atacar com armas no próximo turno e sofrem 2d6+2 de dano.'},
                               {'name': 'Sequência',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Combo',
                                'text': 'Mo agarra um inimigo Corpo a Corpo enquanto Krill descarrega golpes seguidos. '
                                        'O alvo fica Contido e Atordoado até a próxima ação da dupla, sofrendo 2d12+4 '
                                        'de dano físico.'}]},
  'gm_observations': {'non_combat_use': 'Guias perfeitos para Nível 1! Se o grupo precisar entrar ou sair escondido da '
                                        'cidade cercada, Mo & Krill cobram apenas um livro raro (para o clube de '
                                        'leitura deles!) ou um favor para Pocket.',
                      'world_hooks': ['O clube do livro de Mo & Krill virou fofoca na cidade: até Paige quer '
                                      'participar.',
                                      'Eles descobriram ruínas pré-imperiais cavando sob os distritos ricos e não '
                                      'sabem o que despertou lá embaixo.'],
                      'encounter_tip': 'Se enfrentarem o grupo ou lutarem ao lado deles, use Escavar para surpreender '
                                       'arqueiros e Combo para neutralizar o conjurador inimigo.'}},
 {'slug': 'nurse-harrow',
  'name': 'Nurse Harrow',
  'medieval_title': 'A Enfermeira da Ala das Possessões',
  'quote': 'Fique quieto no leito. As sanguessugas tiram a febre — e também qualquer maldição que você não devia '
           'carregar.',
  'image': 'assets/images/heroes/nurse-harrow.png',
  'faction': 'Guilda dos Artífices',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Curandeira', 'Sombria', 'Boticária'],
  'lore_original': 'Enfermeira pragmática da ala de possessões de Marble Hill, que entrou no ritual para ajudar a '
                   'cidade e aliviar o peso de carregar a dor dos pacientes.\n'
                   '\n'
                   'Seven dá a entender que matou seu amigo e colega de estudos Edmund Volker; ela também tratou o '
                   'amigo de infância de Violet, Nicholas Tsai.',
  'lore_medieval': 'Uma boticária austera de óculos redondos e avental manchado de ervas escuras que dirige a '
                   'Enfermaria das Possessões, o único hospício do reino preparado para tratar vítimas de maldições, '
                   'pragas arcanas e sussurros demoníacos.\n'
                   '\n'
                   'Sua maleta médica guarda vidros com sanguessugas encantadas, vapores estimulantes e agulhas de '
                   'prata — tanto para salvar inocentes quanto para arrancar o terror da mente de invasores.',
  'connections': [{'target_slug': 'seven',
                   'relation_type': 'Luto Oculto',
                   'description': 'Seven sugere ter assassinado seu colega Edmund Volker, deixando uma ferida aberta '
                                  'que ela esconde sob frieza clínica.'},
                  {'target_slug': 'violet',
                   'relation_type': 'Paciente Ligado',
                   'description': 'Cuidou de Nicholas Tsai, amigo de infância de Violet marcado por uma enfermidade '
                                  'estranha.'},
                  {'target_slug': 'victor',
                   'relation_type': 'Curiosidade Médica',
                   'description': 'Estudaria cada costura anatômica de Victor se ele aceitasse deitar em uma maca sem '
                                  'fugir.'}],
  'daggerheart': {'tier': 1,
                  'type': 'Suporte (Support)',
                  'description': 'Uma enfermeira cirúrgica de olhar fatigado e bolsa de couro cheia de frascos, '
                                 'seringas de vidro e sanguessugas.',
                  'motives_tactics': 'Curar aliados rapidamente, sugar bênçãos dos inimigos com sanguessugas e punir '
                                     'quem olha diretamente para sua bolsa aberta.',
                  'difficulty': 12,
                  'threshold_major': 6,
                  'threshold_severe': 13,
                  'hp': 5,
                  'stress': 5,
                  'atk_bonus': 1,
                  'weapon_name': 'Bisturi & Agulhas Alquímicas',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '1d8+2 fís.',
                  'experiences': [{'label': 'Medicina de Maldições', 'bonus': 4},
                                  {'label': 'Resiliência de Enfermaria', 'bonus': 3}],
                  'features': [{'name': 'Hirudoterapia',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Leech Therapy',
                                'text': 'Arremessa um frasco em alcance Próximo liberando sanguessugas arcanas: causam '
                                        '1d8+2 de dano mágico e devoram um efeito positivo ou escudo do alvo.'},
                               {'name': 'Vapores Malditos',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Wretched Vapors',
                                'text': 'Sopro de vapor estimulante em si ou em um aliado Próximo: concede +2 no '
                                        'próximo ataque e movimento dobrado neste turno, mas causa 1 Estresse quando o '
                                        'efeito passa.'},
                               {'name': 'Agulhas Curativas',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Healing Needles',
                                'text': 'Dispara uma seringa de prata em alcance Próximo curando 1 PV e 1 Estresse de '
                                        'um aliado; recarrega automaticamente sempre que Hirudoterapia fere alguém.'},
                               {'name': 'Terrores à Espreita',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Lurking Terrors',
                                'text': 'Abre sua bolsa médica revelando horrores engarrafados. Inimigos em alcance '
                                        'Próximo que olharem em sua direção sofrem 1d10+3 de dano psíquico e ficam '
                                        'apavorados.'}]},
  'gm_observations': {'non_combat_use': 'Médica essencial para grupos de Nível 1! Pode curar maldições graves em troca '
                                        'de ervas de cemitério ou pedir escolta para levar um paciente possuído até a '
                                        'igreja.',
                      'world_hooks': ['A enfermaria dela fica exatamente sobre antigas catacumbas ligadas à execução '
                                      'antiga de Seven.',
                                      "Os 'Terrores' dentro da bolsa são fragmentos de possessões que ela tirou dos "
                                      'pacientes para que ninguém mais sofresse.'],
                      'encounter_tip': 'Nunca a apresente como vilã gratuita; se entrar em combate contra o grupo, é '
                                       'porque os PJs estão tentando matar ou sequestrar um paciente sob os cuidados '
                                       'dela.'}},
 {'slug': 'paige',
  'name': 'Paige',
  'medieval_title': 'A Bibliomante das Crônicas Vivas',
  'quote': 'Todo livro bom guarda um herói pronto para sair das páginas... e eu vou reescrever o fim até achar meu '
           'irmão!',
  'image': 'assets/images/heroes/paige.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Bibliomante', 'Escudos', 'Contadora de Histórias'],
  'lore_original': 'Filha de vendedores de livros raros que se tornou uma talentosa bibliomante. Entrou secretamente '
                   'no ritual buscando encontrar e salvar seu irmão caçula Bryce, expulso de casa anos atrás por mexer '
                   'com magias proibidas.\n'
                   '\n'
                   'Idolatra o explorador Kelvin, lê histórias perto da família de Ivy, tem uma queda por Mirage e '
                   "Victor, é apelidada de 'Red' por Vyper e gostaria de entrar no clube do livro de Mo & Krill.",
  'lore_medieval': 'Uma jovem escriba ruiva de óculos redondos, filha de livreiros respeitados da capital, capaz de '
                   'invocar dragões de pergaminho, armaduras literárias e cavaleiros espectrais diretamente dos '
                   'volumes que carrega na bolsa.\n'
                   '\n'
                   'Viaja pelas bibliotecas de feudos contando fábulas para crianças, enquanto investiga escondida '
                   'qualquer rumor de um jovem necromante chamado Bryce — o irmão que ela nunca desistiu de trazer '
                   'para casa.',
  'connections': [{'target_slug': 'graves',
                   'relation_type': 'Pista Dolorosa',
                   'description': 'Os estudos necromânticos de Darcy lembram o caminho sombrio que seu irmão Bryce '
                                  'pode ter seguido.'},
                  {'target_slug': 'kelvin',
                   'relation_type': 'Herói de Infância',
                   'description': 'Leu todos os relatos de viagem de Kelvin e fica encantada quando cruza com o '
                                  'explorador.'},
                  {'target_slug': 'ivy',
                   'relation_type': 'Contadora do Bairro',
                   'description': 'Lê contos de cavalaria para as crianças adotivas da vizinhança protegida por Ivy.'},
                  {'target_slug': 'mirage',
                   'relation_type': 'Admiração Romântica',
                   'description': 'Fica corada ao traduzir tomos antigos ao lado de Mirage — e também suspira '
                                  'escondida por Victor.'}],
  'daggerheart': {'tier': 1,
                  'type': 'Suporte (Support)',
                  'description': 'Uma jovem bibliotecária ruiva de óculos e capa de couro que conjura cavaleiros de '
                                 'tinta e papel.',
                  'motives_tactics': 'Proteger a vanguarda com escudos de histórias, prender perseguidores entre '
                                     'páginas encantadas e virar a maré com cavaleiros espectrais.',
                  'difficulty': 11,
                  'threshold_major': 6,
                  'threshold_severe': 12,
                  'hp': 5,
                  'stress': 5,
                  'atk_bonus': 1,
                  'weapon_name': 'Seta de Tinta Arcana',
                  'weapon_range': 'Distante',
                  'weapon_damage': '1d6+3 mág.',
                  'experiences': [{'label': 'Erudição de Arquivos Raros', 'bonus': 4},
                                  {'label': 'Bibliomancia Criativa', 'bonus': 3}],
                  'features': [{'name': 'Leitura Voraz',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Bookwyrm',
                                'text': 'Conjura um pequeno dragão de pergaminho em chamas que voa em linha reta até '
                                        'alcance Distante, causando 1d8+2 de dano mágico e deixando rastro ardente.'},
                               {'name': 'Proteção Narrativa',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Plot Armor',
                                'text': 'Quando um aliado em alcance Próximo sofrer dano, envolve-o com páginas '
                                        'douradas: reduz o dano em 1d8 e concede +1d4 no próximo ataque dele.'},
                               {'name': 'Leitura Cativante',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Captivating Read',
                                'text': 'Abre um livro no ar sobre um ponto em alcance Próximo: o chão vira história '
                                        'viva que retarda inimigos e depois fecha prendendo quem não sair (1d8+2 de '
                                        'dano e Imobilizado).'},
                               {'name': 'Marcha dos Cavaleiros',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Rallying Charge',
                                'text': 'Uma legião de cavaleiros de tinta galopa por toda a cena! Inimigos no caminho '
                                        'sofrem 1d10+3 de dano mágico e todos os aliados recuperam 1 PV.'}]},
  'gm_observations': {'non_combat_use': 'Aliada maravilhosa para iniciar campanhas no Nível 1! Pode ser a pesquisadora '
                                        'na biblioteca local que traduz o mapa encontrado pelos PJs e depois acompanha '
                                        'o grupo procurando pistas de Bryce.',
                      'world_hooks': ['Bryce pode ser um futuro vilão trágico da campanha (talvez aliado a Graves ou '
                                      'Seven) — criando um arco pessoal fantástico.',
                                      'Os livros de Paige reagem fisicamente perto de lugares antigos do seu cenário.'],
                      'encounter_tip': 'Use Proteção Narrativa nos momentos exatos em que um PJ de Nível 1 cairia '
                                       'inconsciente, fazendo páginas brilhantes envolverem o escudo dele.'}},
 {'slug': 'paradox',
  'name': 'Paradox',
  'medieval_title': 'A Ladra das Ampulhetas Quebradas',
  'quote': 'O futuro já foi roubado, o passado está no meu bolso, e você? Só está no lugar errado no segundo errado.',
  'image': 'assets/images/heroes/paradox.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Temporal', 'Assaltante', 'Manipulação'],
  'lore_original': 'Operativa da secreta guilda de ladrões conhecida como Organização Paradox. Faz assaltos '
                   'impossíveis manipulando o tempo apenas para provar sua genialidade e acumular troféus.\n'
                   '\n'
                   'Roubou o quadro do marido de Lady Geist, é inimiga jurada dos Djinn de Mirage, espiona McGinnis e '
                   'Kelvin, conhece o esconderijo de Seven e ameaçou Abrams por investigar a guilda.',
  'lore_medieval': 'Uma figura mascarada por um elmo sem rosto com uma fenda em forma de fechadura brilhante e um '
                   'manto pontilhado de engrenagens cronomânticas. Pertence à misteriosa Fraternidade do Paradoxo — '
                   'ladrões que furtam coroas, pinturas e relíquias antes mesmo de serem trancadas no cofre.\n'
                   '\n'
                   'Para Paradox, roubar não é questão de ouro: é arte pura. Trocar de lugar no espaço com um '
                   'cavaleiro para vê-lo cair na própria armadilha é seu passatempo favorito.',
  'connections': [{'target_slug': 'lady-geist',
                   'relation_type': 'Troféu Roubado',
                   'description': 'Furtou a pintura de família mais estimada de Lady Geist diretamente da mansão '
                                  'trancada.'},
                  {'target_slug': 'mirage',
                   'relation_type': 'Alvo dos Gênios',
                   'description': 'Sua guilda saqueou relíquias sagradas dos Djinn, despertando a ira mortal de '
                                  'Mirage.'},
                  {'target_slug': 'mcginnis',
                   'relation_type': 'Saque de Oficina',
                   'description': 'Rouba projetos secretos das forjas de McGinnis para alimentar seus dispositivos '
                                  'temporais.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Ameaça Aberta',
                   'description': 'Deixou avisos em relógios parados para que Abrams pare de farejar os passos da '
                                  'guilda.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Solo',
                  'description': 'Uma assaltante cronomântica de máscara-fechadura cercada por granadas de pulso '
                                 'temporal e paredes de vidro do tempo.',
                  'motives_tactics': 'Congelar projéteis no ar, punir grupos juntos com pulsos temporais e trocar de '
                                     'posição para jogar o inimigo na própria emboscada.',
                  'difficulty': 18,
                  'threshold_major': 18,
                  'threshold_severe': 33,
                  'hp': 9,
                  'stress': 6,
                  'atk_bonus': 3,
                  'weapon_name': 'Carabina Cronomântica',
                  'weapon_range': 'Muito Distante',
                  'weapon_damage': '3d8+5 fís.',
                  'experiences': [{'label': 'Assaltos Impossíveis', 'bonus': 4},
                                  {'label': 'Distorção do Tempo', 'bonus': 4}],
                  'features': [{'name': 'Implacável (2)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Paradox pode receber foco até 2 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Granada Pulsante',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Pulse Grenade',
                                'text': 'Lança uma ampulheta em alcance Distante que emite 3 pulsos expansivos: cada '
                                        'pulso causa 2d8 de dano mágico, retarda os alvos e aumenta em +1d4 o dano '
                                        'recebido por eles.'},
                               {'name': 'Parede Temporal',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Time Wall',
                                'text': 'Quando atacada à distância, ergue uma cortina temporal translúcida que '
                                        'suspende todos os projéteis inimigos no ar (anulando o ataque) até o fim da '
                                        'rodada.'},
                               {'name': 'Carabina Cinética',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Kinetic Carbine',
                                'text': 'Carrega o disparo cronomântico enquanto avança velozmente e dispara até '
                                        'alcance Muito Distante causando 3d10+5 de dano mágico e congelando o alvo no '
                                        'tempo brevemente.'},
                               {'name': 'Troca Paradoxal',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Paradoxical Swap',
                                'text': 'Dispara um feixe rápido em alcance Distante: ao acertar um PJ, ambos trocam '
                                        'instantaneamente de posição no espaço, deixando o PJ dentro da Granada '
                                        'Pulsante ou atrás da Parede Temporal e causando 3d10+4 de dano mágico.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, os PJs podem ser contratados como distração sem saber que '
                                        'trabalharam para Paradox — descobrindo só depois que o item do cofre sumiu '
                                        'com um cartão de ampulheta no lugar.',
                      'world_hooks': ['A Fraternidade do Paradoxo pode existir em várias versões da mesma pessoa '
                                      'vindas de linhas temporais diferentes.',
                                      'Se os PJs capturarem um artefato dela, o relógio da praça principal começa a '
                                      'andar para trás.'],
                      'encounter_tip': 'O combo clássico: jogue Granada Pulsante aos pés dela mesma, erga Parede '
                                       'Temporal e use Troca Paradoxal para puxar o arqueiro/mago do grupo direto para '
                                       'o olho do furacão.'}},
 {'slug': 'pocket',
  'name': 'Pocket',
  'medieval_title': 'O Herdeiro da Maleta Oculta',
  'quote': 'Meu pai tentou apagar meu nome no sangue do meu décimo oitavo aniversário. Agora o fantasma voltou pra '
           'cobrar a herança.',
  'image': 'assets/images/heroes/pocket.png',
  'faction': 'Guilda dos Artífices',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Fugitivo', 'Manto Vivo', 'Burst'],
  'lore_original': 'Arin Fairfax, herdeiro legítimo das Indústrias Fairfax, vive escondido desde que sobreviveu a uma '
                   'tentativa de assassinato no dia em que completou 18 anos — provavelmente ordenada por seu pai, '
                   'Maximilian.\n'
                   '\n'
                   'É protegido como família por Mo & Krill, afilhado do professor Dynamo, poupado pela assassina '
                   'Calico, odiado pela ex-noiva Mina e detesta McGinnis.',
  'lore_medieval': 'Lorde Arin Fairfax, filho renegado do homem mais rico do reino, forjou a própria morte após ser '
                   "emboscado por assassinos dentro do castelo da família. Hoje vaga encapuzado usando o nome 'Pocket' "
                   'e carregando um manto voador senciente e uma maleta encantada capaz de engolir seu corpo inteiro.\n'
                   '\n'
                   'Sob aparência frágil e olhar cansado, esconde o sapo místico que guarda parte de sua magia e '
                   'planeja desmascarar as armas proibidas de seu pai.',
  'connections': [{'target_slug': 'mo-krill',
                   'relation_type': 'Guardiões dos Túneis',
                   'description': 'Deve a vida à dupla Mo & Krill, que o resgatou ferido e lhe deu abrigo '
                                  'subterrâneo.'},
                  {'target_slug': 'dynamo',
                   'relation_type': 'Padrinho Leal',
                   'description': 'Dynamo é seu padrinho e uma das poucas pessoas em quem Arin confia sem reservas.'},
                  {'target_slug': 'calico',
                   'relation_type': 'Dívida Silenciosa',
                   'description': 'Sabe que Calico foi paga para matá-lo e escolheu deixar uma saída aberta.'},
                  {'target_slug': 'mina',
                   'relation_type': 'Noivado Quebrado',
                   'description': 'O rompimento político deixou a vampira Mina furiosa contra o nome Fairfax.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Furtivo (Skulk)',
                  'description': 'Um jovem esguio de capuz escuro, manto que flutua sozinho e uma maleta rúnica cheia '
                                 'de névoa púrpura.',
                  'motives_tactics': 'Desorientar inimigos com o manto voador, desaparecer dentro da maleta na hora '
                                     'exata do golpe letal e espalhar aflição em área.',
                  'difficulty': 15,
                  'threshold_major': 9,
                  'threshold_severe': 18,
                  'hp': 5,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Bacamarte de Salva & Sapo Arcano',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '2d10+3 fís.',
                  'experiences': [{'label': 'Segredos da Casa Fairfax', 'bonus': 4},
                                  {'label': 'Fuga e Dissimulação', 'bonus': 3}],
                  'features': [{'name': 'Bombardeio',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Barrage',
                                'text': 'Dispara 3 projéteis de tinta espectral em alcance Próximo causando 2d6+3 de '
                                        'dano mágico total, retardando alvos e aumentando o próximo dano de Pocket em '
                                        '+1d4.'},
                               {'name': 'Capa Voadora',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Flying Cloak',
                                'text': 'Envia seu manto vivo planando até alcance Distante ferindo o caminho (2d6 '
                                        'mágico); a qualquer momento antes do fim da rodada, Pocket pode se teleportar '
                                        'até a posição do manto.'},
                               {'name': 'Maleta Encantada',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': "Enchanter's Satchel",
                                'text': 'Quando for atingido por qualquer golpe ou feitiço, desaparece dentro da '
                                        'maleta anulando todo o dano; no turno seguinte sai explodindo por 2d8+4 de '
                                        'dano mágico ao redor.'},
                               {'name': 'Aflição',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Affliction',
                                'text': 'Libera um pulso sombrio em alcance Próximo que não pode matar diretamente, '
                                        'mas drena 1 PV por turno durante 3 turnos de todos os inimigos atingidos.'}]},
  'gm_observations': {'non_combat_use': 'Companheiro de conspiração excelente para Nível 1! Pode contratar o grupo '
                                        'para interceptar carregamentos de sua própria família sem revelar seu '
                                        'sobrenome verdadeiro até a segunda ou terceira sessão.',
                      'world_hooks': ['A maleta pode guardar uma dimensão inteira onde o verdadeiro testamento da '
                                      'família Fairfax está escondido.',
                                      'Se Maximilian descobrir onde Pocket está, enviará Deadman Danny ou mercenários '
                                      'atrás do grupo.'],
                      'encounter_tip': 'Pocket tem poucos PV (5), então sua sobrevivência depende de usar Maleta '
                                       'Encantada no ataque mais forte inimigo e sair com Capa Voadora.'}},
 {'slug': 'rat-king',
  'name': 'Rat King',
  'medieval_title': 'O Rei dos Três Milhões de Ratos',
  'quote': 'Vocês chamam meus súditos de praga. Pois quando a superfície cair, são os nossos dentes que vão herdar o '
           'trono!',
  'image': 'assets/images/heroes/rat-king.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Críptido', 'Enxame', 'Submundo'],
  'lore_original': 'Louis, um críptido gigante e monarca de três milhões de súditos nas galerias subterrâneas de Nova '
                   'York. Emergiu no ritual buscando assegurar um futuro glorioso para o povo rato.\n'
                   '\n'
                   'Rival direto de Mo & Krill nos esgotos, fechou um acordo misterioso com Seven, odeia Deadman Danny '
                   'por seus venenos mata-ratos e baniu Abrams das galerias subterrâneas.',
  'lore_medieval': 'Uma criatura colossal com manto de retalhos reais, coroa de latão amassado e barba de bigodes '
                   'longos que governa um império oculto de milhões de ratos sob as pedras da capital. Fala com pompa '
                   'régia e desconfiança de qualquer bípede.\n'
                   '\n'
                   'Controla o acesso aos aquedutos, esgotos e cofres subterrâneos da cidade. Quem desrespeita suas '
                   'fronteiras é devorado vivo por marés de dentes cinzentos.',
  'connections': [{'target_slug': 'mo-krill',
                   'relation_type': 'Guerra de Túneis',
                   'description': 'Briga pelo domínio das passagens subterrâneas contra a dupla Tunnel Rats.'},
                  {'target_slug': 'deadman-danny',
                   'relation_type': 'Ódio Mortal',
                   'description': 'Jurou roer os ossos de Danny após o veneno da Casa Fairfax exterminar trinta e um '
                                  'súditos reais.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Banido do Reino',
                   'description': 'Proibiu expressamente o detetive Abrams de pisar em qualquer bueiro sob pena de '
                                  'ataque imediato.'},
                  {'target_slug': 'seven',
                   'relation_type': 'Pacto Sombrio',
                   'description': 'Selou um acordo secreto com Seven cujos termos apavorariam a superfície se viessem '
                                  'à tona.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Líder (Leader)',
                  'description': 'Um rato bípede gigantesco usando coroa torta de estanho, capa de trapos e um '
                                 'estandarte da Ratânia.',
                  'motives_tactics': 'Comandar enxames incessantes, corroer armaduras inimigas, arremessar granadas de '
                                     'sucata e fortalecer sua guarda pessoal.',
                  'difficulty': 14,
                  'threshold_major': 11,
                  'threshold_severe': 22,
                  'hp': 8,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Clava de Esgoto & Dentes',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Monarquia dos Esgotos', 'bonus': 4},
                                  {'label': 'Estratégia de Enxame', 'bonus': 3}],
                  'features': [{'name': 'Granada de Sucata',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Scrap Grenade',
                                'text': 'Joga um tonelzinho de estilhaços em alcance Próximo que detona duas vezes '
                                        '(2d6+3 de dano físico e lentidão); um PJ ágil pode rebatê-lo em Corpo a Corpo '
                                        'antes da segunda explosão.'},
                               {'name': 'Rataria',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Rat Swarm',
                                'text': 'Assobia invocando uma horda roedora em alcance Próximo por 2 turnos: inimigos '
                                        'na área sofrem 2d6+2 de dano por rodada e têm sua defesa contra golpes '
                                        'físicos reduzida em -2.'},
                               {'name': 'Pestimentas Reais',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Royal Pestments',
                                'text': 'Enquanto estiver acima da metade dos PV, sua armadura improvisada de latas '
                                        'reduz em -2 o dano de qualquer ataque à distância.'},
                               {'name': 'Por Ratânia!',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Rule, Ratannia!',
                                'text': 'Finca um estandarte esfarrapado no chão: Rat King e todos os ratos/aliados em '
                                        'alcance Próximo ganham imunidade a lentidão, movimento ampliado e resistência '
                                        'a dano até o estandarte cair (Dif. 13, 2 PV).'}]},
  'gm_observations': {'non_combat_use': 'Boss ou rei diplomático hilário e memorável para Nível 1–3! Se o grupo descer '
                                        "aos esgotos para uma missão clássica de 'matar ratos', descobre uma corte "
                                        'organizada que cobra impostos em queijo e moedas antigas.',
                      'world_hooks': ["O 'Ronnie Raivoso', súdito favorito dele, adora brincar com a criatura onírica "
                                      'Rem.',
                                      'O acordo com Seven pode envolver entregar mapas dos alicerces do palácio real '
                                      'em troca de autonomia nos túneis.'],
                      'encounter_tip': 'Dê aos jogadores a chance de negociar com ele oferecendo respeito régio ou a '
                                       'cabeça de algum exterminador da Casa Fairfax.'}},
 {'slug': 'rem',
  'name': 'Rem',
  'medieval_title': 'O Pequeno Viajante dos Sonhos',
  'quote': 'Soneca! Só um cochilinho... depois a gente acha a porta de volta pras nuvens, tá?',
  'image': 'assets/images/heroes/rem.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Onírico', 'Mascote', 'Sono'],
  'lore_original': 'Uma criatura curiosa vinda do mundo dos sonhos que ficou presa em Nova York e participa do ritual '
                   'tentando descobrir como voltar para casa.\n'
                   '\n'
                   'É amigo próximo de Haze — que prometeu ajudá-lo a retornar — e morre de vontade de brincar com '
                   'Rabies Ronnie, um dos ratos súditos do Rat King.',
  'lore_medieval': 'Um ser pequenino e fofinho nascido no Plano dos Sonhos que caiu através de uma fenda de neblina '
                   'durante uma noite de lua cheia. Anda de pijama e gorro carregando um travesseiro mágico cheio de '
                   'penas estelares.\n'
                   '\n'
                   'Embora pareça inofensivo e sonolento, um único olhar dele faz cavaleiros inteiros bocejarem e '
                   'largarem espadas, enquanto pequenos ajudantes fantasmagóricos carregam suas bagagens.',
  'connections': [{'target_slug': 'haze',
                   'relation_type': 'Protetora Prometida',
                   'description': 'Haze jurou ajudar o pequeno viajante a encontrar o caminho de volta ao Plano dos '
                                  'Sonhos.'},
                  {'target_slug': 'rat-king',
                   'relation_type': 'Brincadeira Improvável',
                   'description': 'Rem acha os ratos do Rei muito engraçados e vive tentando fazer amizade com a corte '
                                  'subterrânea.'},
                  {'target_slug': 'celeste',
                   'relation_type': 'Afinidade Feérica',
                   'description': 'Reconhece em Celeste uma criatura mágica igualmente deslocada no mundo mortal.'}],
  'daggerheart': {'tier': 1,
                  'type': 'Suporte (Support)',
                  'description': 'Uma criatura fofa de pijama e gorro caído que flutua abraçada a um travesseiro '
                                 'estrelado.',
                  'motives_tactics': 'Ajudar aliados dormindo nos ombros deles para curá-los, empurrar ameaças com o '
                                     'travesseiro e dar sono em perseguições.',
                  'difficulty': 11,
                  'threshold_major': 5,
                  'threshold_severe': 11,
                  'hp': 4,
                  'stress': 5,
                  'atk_bonus': 0,
                  'weapon_name': 'Bolha de Sonho',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '1d6+2 mág.',
                  'experiences': [{'label': 'Caminhos do Sono', 'bonus': 4},
                                  {'label': 'Fofura Desarmante', 'bonus': 3}],
                  'features': [{'name': 'Guerra de Travesseiro',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Pillow Toss',
                                'text': 'Joga seu travesseiro fofo em alcance Próximo causando 1d8+2 de dano mágico e '
                                        'empurrando o alvo violentamente para longe.'},
                               {'name': 'Ombro Amigo',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Tag Along',
                                'text': 'Salta nos ombros de um aliado para tirar um cochilo rápido: o aliado recupera '
                                        'instantaneamente 2 PV e 1 Estresse.'},
                               {'name': 'Ajudantezinhos',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Lil Helpers',
                                'text': 'Rem invoca dois duendes do sono diminutos que recolhem chaves, trazem poções '
                                        'ou distraem guardas fora de combate.'},
                               {'name': 'Hora da Soneca',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Naptime',
                                'text': 'Olhar penetrante sonolento em cone Próximo: alvos ficam extremamente lentos, '
                                        'não podem usar saltos ou habilidades de fuga e precisam passar em Instinto '
                                        '(12) para não adormecerem.'}]},
  'gm_observations': {'non_combat_use': 'Mascote perfeito para o grupo no Nível 1! Pode seguir um dos PJs, entregar '
                                        'sonhos proféticos durante os descansos longos e servir de ponte amigável até '
                                        'a perigosa agente Haze.',
                      'world_hooks': ['O portal de volta ao Plano dos Sonhos exige três sonhos sinceros de pessoas '
                                      'diferentes do reino.',
                                      'Se Rem ficar com medo demais, seus pesadelos podem vazar para o mundo real '
                                      'criando monstros de neblina.'],
                      'encounter_tip': 'Use Rem como aliado narrativo que nunca mata ninguém, apenas derruba '
                                       'perseguidores no sono para o grupo escapar.'}},
 {'slug': 'seven',
  'name': 'Seven',
  'medieval_title': 'O Herege da Tempestade Eterna',
  'quote': 'Eles acenderam a cadeira achando que o raio me reduziria a cinzas. Apenas me deram uma coroa de trovão.',
  'image': 'assets/images/heroes/seven.png',
  'faction': 'Círculo Arcano & Feérico',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Apoteose', 'Relâmpago', 'Vilão Maior'],
  'lore_original': 'Um místico fugitivo que sobreviveu à própria execução elétrica e busca um único objetivo no '
                   'ritual: a apoteose, tornar-se um deus vivo.\n'
                   '\n'
                   'Nutre ódio unilateral por Kelvin, é caçado para execução por Haze, investiga os segredos de The '
                   'Doorman, sugere ter matado o amigo de Nurse Harrow (Edmund Volker), fechou um pacto com Rat King e '
                   'é visto com desprezo por Drifter.',
  'lore_medieval': 'Condenado à morte pela Inquisição por blasfêmia arcana, Seven foi amarrado a um obelisco de cobre '
                   'no alto de uma torre durante a pior tempestade do século — mas em vez de morrer, absorveu o '
                   'relâmpago celestial e transformou sua cabeça em uma gaiola de fogo branco e trovão.\n'
                   '\n'
                   'Agora caminha envolto em manto esfarrapado e correntes partidas, reunindo energia mágica e acordos '
                   'sombrios para derrubar os próprios deuses do panteão.',
  'connections': [{'target_slug': 'haze',
                   'relation_type': 'Caçado pela Coroa',
                   'description': 'Haze possui ordem absoluta para executá-lo antes que conclua seu ritual de '
                                  'ascensão.'},
                  {'target_slug': 'kelvin',
                   'relation_type': 'Ódio Profundo',
                   'description': 'Despreza Kelvin por motivos ligados aos mistérios antigos além dos portais.'},
                  {'target_slug': 'rat-king',
                   'relation_type': 'Aliança Subterrânea',
                   'description': 'Negociou passagem e segredos com o Rei dos Ratos para esconder seus altares sob a '
                                  'cidade.'},
                  {'target_slug': 'the-doorman',
                   'relation_type': 'Curiosidade Ambiciosa',
                   'description': 'Quer arrancar do Porteiro o segredo da imortalidade anterior aos reinos mortais.'}],
  'daggerheart': {'tier': 4,
                  'type': 'Solo',
                  'description': 'Um cadáver místico de crânio incandescente aprisionado em um halo de ferro e faíscas '
                                 'celestes.',
                  'motives_tactics': 'Dominar áreas inteiras com nuvens de tempestade, encadear relâmpagos entre '
                                     'aliados próximos e punir quem ficar em linha de visão.',
                  'difficulty': 21,
                  'threshold_major': 26,
                  'threshold_severe': 48,
                  'hp': 12,
                  'stress': 7,
                  'atk_bonus': 5,
                  'weapon_name': 'Descargas de Éter Tempestuoso',
                  'weapon_range': 'Distante',
                  'weapon_damage': '4d10+12 mág.',
                  'experiences': [{'label': 'Misticismo Proibido', 'bonus': 4},
                                  {'label': 'Sobrevivente da Execução', 'bonus': 4}],
                  'features': [{'name': 'Implacável (3)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Seven pode receber foco até 3 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Raio Globular',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Lightning Ball',
                                'text': 'Lança uma esfera elétrica que percorre o campo em linha reta causando 4d8+10 '
                                        'de dano mágico por turno e retardando quem ficar na trajetória.'},
                               {'name': 'Carga Elétrica',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Static Charge',
                                'text': 'Marca um PJ em alcance Distante com Contagem Regressiva (2): ao zerar, um '
                                        'trovão explode causando 4d10+12 de dano mágico e Atordoando todos em alcance '
                                        'Muito Próximo.'},
                               {'name': 'Surto de Energia',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Power Surge',
                                'text': 'Carrega os disparos de Seven por 2 rodadas: cada ataque básico acertado faz '
                                        'raios saltarem para até dois aliados próximos causando 3d8+6 de dano mágico '
                                        'em cadeia.'},
                               {'name': 'Nuvem Tempestuosa',
                                'kind': 'Ação',
                                'cost': '2 Medo',
                                'source_ability': 'Storm Cloud',
                                'text': 'Levita no centro da sala gerando uma tempestade massiva em alcance Distante '
                                        'por 2 rodadas: toda criatura em linha de visão sofre 4d12+12 de dano mágico '
                                        'no início de sua ação — exigindo cobertura sólida!'}]},
  'gm_observations': {'non_combat_use': 'Vilão de arco longo da campanha! No Nível 1, os PJs apenas ouvem rumores da '
                                        'execução fracassada ou encontram cultistas menores vendendo relíquias '
                                        'roubadas para ele — jamais o enfrentam diretamente cedo demais.',
                      'world_hooks': ['O local onde Seven foi executado é hoje uma zona proibida onde chove para cima.',
                                      'Allie Kincaid (cronista) recebeu cartas anônimas dele explicando sua filosofia '
                                      'apocalíptica.'],
                      'encounter_tip': 'Na luta final, Nuvem Tempestuosa exige colunas, trincheiras e cobertura no '
                                       'mapa para os jogadores se esconderem e quebrarem a concentração dele.'}},
 {'slug': 'shiv',
  'name': 'Shiv',
  'medieval_title': 'O Redimido da Lâmina Serrilhada',
  'quote': 'Eu já fui o tipo de monstro que a Ordem manda matar. Agora tento provar que uma faca suja ainda serve pra '
           'algo limpo.',
  'image': 'assets/images/heroes/shiv.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Duelista', 'Sangramento', 'Fúria'],
  'lore_original': 'Antigo criminoso violento recrutado por Grey Talon como seu sucessor na Sociedade Baxter. Carrega '
                   'a culpa de seu passado e luta para provar seu valor à Ordem.\n'
                   '\n'
                   'Já cometeu assassinatos ao lado do vampiro Drifter, chama Calico de traidora, é desprezado por '
                   'Silver e visto com desconfiança pelo rigoroso Padre Venator.',
  'lore_medieval': 'Um espadachim de topete impecável, casaco aberto e adagas serrilhadas que passou a juventude '
                   'cometendo crimes sangrentos até ser encurralado — e poupado — pelo velho Grey Talon. Recebeu o '
                   'selo da Ordem em regime de liberdade vigiada.\n'
                   '\n'
                   'Ignora a dor através de pura teimosia, deixa inimigos sangrando devagar e entra em frenesi '
                   'implacável para finalizar presas feridas antes que fujam.',
  'connections': [{'target_slug': 'grey-talon',
                   'relation_type': 'Mentor Exigente',
                   'description': 'Grey Talon apostou sua reputação ao trazê-lo para a Ordem; Shiv morreria antes de '
                                  'decepcioná-lo.'},
                  {'target_slug': 'drifter',
                   'relation_type': 'Passado Sombrio',
                   'description': 'Caçou homens ao lado do vampiro Drifter antes de romper com o sangue inocente.'},
                  {'target_slug': 'silver',
                   'relation_type': 'Desprezo Aberto',
                   'description': 'A caçadora Silver não engole sua história de redenção e o odeia pelo passado com '
                                  'Drifter.'},
                  {'target_slug': 'venator',
                   'relation_type': 'Suspeita Eclesiástica',
                   'description': 'Padre Venator vigia cada passo seu esperando o primeiro deslize.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Um caçador de postura desafiadora e adagas dentadas cujo corpo ignora ferimentos '
                                 'recentes.',
                  'motives_tactics': 'Acumular sangramentos à distância, avançar quando a Fúria subir e executar alvos '
                                     'debilitados sem piedade.',
                  'difficulty': 14,
                  'threshold_major': 11,
                  'threshold_severe': 22,
                  'hp': 8,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Lâminas Serrilhadas & Escopeta Curta',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Sobrevivência no Submundo', 'bonus': 3},
                                  {'label': 'Caça de Monstros', 'bonus': 3}],
                  'features': [{'name': 'Facas Serradas',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Serrated Knives',
                                'text': 'Arremessa uma adaga em alcance Próximo causando 2d6+2 de dano e aplicando '
                                        'Sangramento contínuo (1d4 no início da próxima ação do alvo).'},
                               {'name': 'Fatiar e Picar',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Slice and Dice',
                                'text': 'Avança rapidamente cortando tudo até alcance Próximo por 2d8+3 de dano físico '
                                        'e enfraquecendo a resistência mágica dos alvos atingidos.'},
                               {'name': 'Sangria',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Bloodletting',
                                'text': 'Quando Shiv sofrer um golpe Maior ou Severo, adia parte do choque e reduz '
                                        'imediatamente o dano em 1 PV.'},
                               {'name': 'Golpe Letal',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Killing Blow',
                                'text': 'Salta até um alvo com metade ou menos dos PV em alcance Próximo para '
                                        'executá-lo por 2d12+5 de dano físico; se o alvo cair, Shiv recupera 1 '
                                        'Estresse e pode agir outra vez.'}]},
  'gm_observations': {'non_combat_use': 'Rival ou aliado intenso para o Nível 1! Pode aparecer na mesma caçada que o '
                                        'grupo tentando resolver tudo sozinho para provar seu valor à Ordem — ou sendo '
                                        'perseguido por antigos comparsas de Drifter.',
                      'world_hooks': ['Uma testemunha de seus crimes antigos aparece na cidade pedindo a cabeça dele '
                                      'para a justiça local.',
                                      'Mira Al-Din, que o acolheu na Ordem, pode ser uma figura importante para a '
                                      'igreja ou guilda do seu cenário.'],
                      'encounter_tip': 'Use Sangria para mantê-lo de pé por mais tempo do que os jogadores esperam, '
                                       'criando aquela sensação de lutador incansável.'}},
 {'slug': 'silver',
  'name': 'Silver',
  'medieval_title': 'A Caçadora da Lua de Prata',
  'quote': 'A maldição não me controla — eu bebo, fumo, cobro minha recompensa e só viro fera quando a presa merece.',
  'image': 'assets/images/heroes/silver.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Lobisomem', 'Caçadora', 'Boleadeira'],
  'lore_original': 'Lilah Silver, caçadora de recompensas lobisomem que bebe forte, fuma e jura controlar totalmente '
                   'sua licantropia. Luta pelo dinheiro necessário para colocar sua vida em ordem.\n'
                   '\n'
                   'Odeia Drifter e Shiv por ter falhado em impedi-los no passado, já prendeu Vyper várias vezes, é '
                   "velha amiga de Abrams ('Abe'), trabalha bem com Mo & Krill e bebe no bar Jezebel's com Infernus.",
  'lore_medieval': 'Uma mercenária calejada de casaco gasto e cicatrizes antigas que carrega a maldição da lua cheia '
                   'nas veias — mas domina a fera com disciplina férrea e ervas amargas. Vive de contratos de captura '
                   'na Taverna Brasa Viva.\n'
                   '\n'
                   'Usa uma besta pesada carregada às pressas, chutes brutais, boleadeiras de prata e, quando a '
                   'paciência ou o sangue acabam, rasga a armadura para assumir a forma lupina.',
  'connections': [{'target_slug': 'abrams',
                   'relation_type': 'Velha Amizade',
                   'description': "Chama Abrams de 'Abe' e sempre divide informações de fugitivos em troca de uma "
                                  'bebida.'},
                  {'target_slug': 'vyper',
                   'relation_type': 'Captura Recorrente',
                   'description': 'Já prendeu Vyper tantas vezes que a própria górgona copiou seu estilo de '
                                  'boleadeiras.'},
                  {'target_slug': 'drifter',
                   'relation_type': 'Rancor Profundo',
                   'description': 'Não se perdoa por ter deixado Drifter escapar vivo anos atrás.'},
                  {'target_slug': 'shiv',
                   'relation_type': 'Inimizade',
                   'description': 'Detesta trabalhar perto de Shiv por causa do passado sangrento dele.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Uma caçadora de recompensas cínica cujos olhos amarelos brilham quando a sede de '
                                 'sangue desperta.',
                  'motives_tactics': 'Prender presas fujonas com boleadeiras, marcar alvos com chutes de recuo e '
                                     'liberar a forma lupina quando ferida.',
                  'difficulty': 14,
                  'threshold_major': 12,
                  'threshold_severe': 23,
                  'hp': 8,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Escopeta de Prata & Garras Lupinas',
                  'weapon_range': 'Muito Próximo',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Caça de Recompensas', 'bonus': 4},
                                  {'label': 'Controle da Licantropia', 'bonus': 3}],
                  'features': [{'name': 'Tiro Rápido',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Slam Fire',
                                'text': 'Recarrega num piscar de olhos e dispara rajada brutal em alcance Muito '
                                        'Próximo causando 2d10+3 de dano físico (ignora cobertura parcial).'},
                               {'name': 'Sola da Bota',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Boot Kick',
                                'text': 'Avança chutando um inimigo Corpo a Corpo (2d6+3 de dano físico), salta para '
                                        'trás e deixa o alvo marcado: o próximo ataque contra ele ganha +1d6 de dano.'},
                               {'name': 'Boleadeira',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Entangling Bola',
                                'text': 'Lança boleadeira pesada até alcance Distante: causa 2d6+2 de dano mágico e '
                                        'prende as pernas do alvo (Imobilizado e sem deslocamentos mágicos até passar '
                                        'em Força 14).'},
                               {'name': 'Maldição Lupina',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Lycan Curse',
                                'text': 'Transforma-se em lobisomem colossal até o fim da cena (ou ativa '
                                        'automaticamente ao chegar a 3 PV): ganha +2 na Dificuldade, +1d6 no dano '
                                        'corpo a corpo e recupera 2 PV.'}]},
  'gm_observations': {'non_combat_use': 'Mentora mercenária ótima para Nível 1: pode ensinar rastreamento, contratar o '
                                        'grupo para cercar um fugitivo vivo ou beber na mesa ao lado na Brasa Viva '
                                        'reclamando da falta de dinheiro.',
                      'world_hooks': ['A lua de sangue está se aproximando no seu calendário medieval, ameaçando '
                                      'quebrar o controle de Silver pela primeira vez.',
                                      'Um de seus PJs mordido ou amaldiçoado pode procurá-la para aprender a controlar '
                                      'a licantropia.'],
                      'encounter_tip': 'Use Boleadeira em inimigos ágeis (ou PJs que fogem demais) e reserve a '
                                       'transformação para a segunda metade do combate.'}}]
