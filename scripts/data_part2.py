# Part 2 of 4: Heroes 12-22

HEROES_PART_2 = [{'slug': 'graves',
  'name': 'Graves',
  'medieval_title': 'A Aprendiz do Lich',
  'quote': 'Meus pais defendem criminosos de seda no tribunal. Eu prefiro conversar com quem já não precisa de '
           'advogados.',
  'image': 'assets/images/heroes/graves.png',
  'faction': 'Corte Carmesim',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Necromante', 'Invocadora', 'Erudita'],
  'lore_original': 'Darcy Graves, filha de advogados ricos de defesa em Midtown, entrou no ritual como representante '
                   'do Lich, cujo poder canaliza através de sua mão decepada e de sua adoração estudantil pelo mestre '
                   'morto-vivo.\n'
                   '\n'
                   'Foi colega e parceira de laboratório de Apollo na Academia Blackmore, odeia a ex-colega Mina e '
                   'lembra a Paige seu irmão desaparecido Bryce.',
  'lore_medieval': 'Herdeira de uma linhagem de magistrados e conselheiros da Coroa que sempre a sufocaram com '
                   'expectativas políticas. Nos porões proibidos da Real Academia, Darcy encontrou a mão mumificada de '
                   'um antigo Arquilich — e em vez de entregá-la ao clero, tornou-se sua discípula devota.\n'
                   '\n'
                   'Pálida, cínica e brilhante, anda com um frasco de cinzas funerárias pendurado ao cinto e um bando '
                   'de carniçais enterrados sob cada rua onde passa.',
  'connections': [{'target_slug': 'apollo',
                   'relation_type': 'Parceiro de Academia',
                   'description': 'Dividiu bancadas de alquimia com o príncipe exilado Apollo e ainda o considera um '
                                  'dos poucos nobres suportáveis.'},
                  {'target_slug': 'mina',
                   'relation_type': 'Rivalidade Estudantil',
                   'description': 'Detesta a futilidade aristocrática de Mina desde os tempos da Academia.'},
                  {'target_slug': 'paige',
                   'relation_type': 'Reflexo Sombrio',
                   'description': 'O caminho necromântico de Darcy lembra dolorosamente a Paige o sumiço de seu irmão '
                                  'Bryce.'},
                  {'target_slug': 'lady-geist',
                   'relation_type': 'Conhecida da Família',
                   'description': 'Os pais magistrados de Darcy já assinaram contratos jurídicos para a Casa Geist.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Líder (Leader)',
                  'description': 'Uma jovem estudiosa de olheiras profundas segurando um relicário de mão esquelética '
                                 'que comanda mortos.',
                  'motives_tactics': 'Inundar o campo com carniçais explosivos, drenar vigor dos guerreiros inimigos e '
                                     'manter distância segura atrás de lápides.',
                  'difficulty': 14,
                  'threshold_major': 10,
                  'threshold_severe': 20,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 2,
                  'weapon_name': 'Toque da Mão do Lich',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '2d8+3 mág.',
                  'experiences': [{'label': 'Necromancia Acadêmica', 'bonus': 4},
                                  {'label': 'Leis da Nobreza', 'bonus': 2}],
                  'features': [{'name': 'Frasco dos Mortos',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Jar of Dead',
                                'text': 'Sempre que uma criatura morre perto, a jarra enche. Graves arremessa a jarra '
                                        'em alcance Próximo invocando 2 Crânios-Servos (Lacaios, Dif. 11, 1 PV) que '
                                        'mordem alvos por 1d6+2 de dano.'},
                               {'name': 'Mãos Pegajosas',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Grasping Hands',
                                'text': 'Abre uma fenda no solo em linha até alcance Próximo. Mãos cadavéricas seguram '
                                        'inimigos (2d8+2 de dano mágico e movimento reduzido) enquanto erguem 1 '
                                        'Carniçal.'},
                               {'name': 'Roubo de Essência',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Essence Theft',
                                'text': 'Quando Graves acerta um ataque básico, drena vigor arcano: o alvo sofre -1 em '
                                        'dano até sua próxima ação e Graves ganha +1 na Dificuldade até ser atingida.'},
                               {'name': 'Decreto Emprestado',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Borrowed Decree',
                                'text': 'Crava uma lápide rúnica em alcance Próximo. No início de cada turno do '
                                        'Mestre, a lápide invoca um Carniçal Instável que corre para explodir em Corpo '
                                        'a Corpo por 2d10+3 de dano mágico.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, Darcy pode ser uma estudante excêntrica que compra ossos raros de '
                                        'monstros dos PJs ou ajuda a interrogar um cadáver assassinado sem precisar '
                                        'lutar contra o grupo.',
                      'world_hooks': ['O Lich mestre dela pode ser um antigo rei enterrado sob a própria capital, '
                                      'usando Darcy para recuperar seus sete selos.',
                                      'Talvez o irmão desaparecido de Paige (Bryce) seja outro aprendiz do mesmo '
                                      'Lich.'],
                      'encounter_tip': 'Se enfrentar os PJs, coloque a luta em um cemitério ou cripta: deixe claro que '
                                       'destruir a lápide do Decreto Emprestado corta o fluxo infinito de carniçais.'}},
 {'slug': 'grey-talon',
  'name': 'Grey Talon',
  'medieval_title': 'O Velho Falcão da Vingança',
  'quote': 'Eles acharam que matar um velho encerraria a linhagem. Esqueceram que caçadores envelhecem; flechas não.',
  'image': 'assets/images/heroes/grey-talon.png',
  'faction': 'Ordem do Selo de Cinza',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Arqueiro', 'Vingança', 'Armadilheiro'],
  'lore_original': 'Wesley Grey Talon, cofundador da Sociedade Baxter. Após o grupo extremista Friends of Humanity '
                   'assassinar seu filho Nathan, sua nora e seus netos, Wesley saiu da aposentadoria para caçar os '
                   'responsáveis um por um.\n'
                   '\n'
                   'É aliado próximo da fantasma Vindicta, mentor que recrutou Shiv, inimigo antigo do vampiro Drifter '
                   'e respeitado até por figuras rígidas como Warden e Venator.',
  'lore_medieval': 'Um patrulheiro veterano de cabelos prateados que ajudou a fundar a Ordem do Selo de Cinza décadas '
                   'atrás. Depois que uma seita fanática incendiou sua fazenda na fronteira e massacrou toda sua '
                   'família, abandonou a paz da velhice.\n'
                   '\n'
                   'Empunhando um arco longo talhado em osso de grifo e guiado por uma coruja espiritual '
                   'verde-esmeralda, caça cultistas e monstros com frieza cirúrgica.',
  'connections': [{'target_slug': 'vindicta',
                   'relation_type': 'Parceira de Caçada',
                   'description': 'Divide a mesma sede de justiça contra cultos humanos fanáticos e cobre a retaguarda '
                                  'da atiradora espectral.'},
                  {'target_slug': 'shiv',
                   'relation_type': 'Sucessor Escolhido',
                   'description': 'Recrutou o jovem criminoso Shiv para ocupar seu lugar na Ordem e testa sua honra '
                                  'diariamente.'},
                  {'target_slug': 'drifter',
                   'relation_type': 'Presa Imortal',
                   'description': 'Caça o vampiro ancestral Drifter há décadas sem conseguir cravar a flecha final.'},
                  {'target_slug': 'calico',
                   'relation_type': 'Decepção Profunda',
                   'description': 'Viu sua antiga pupila Calico vender a própria lâmina a assassinos nobres.'}],
  'daggerheart': {'tier': 3,
                  'type': 'À Distância (Ranged)',
                  'description': 'Um arqueiro idoso de olhar implacável, penas ritualísticas no cabelo e uma coruja '
                                 'espectral ao ombro.',
                  'motives_tactics': 'Preparar emboscadas com armadilhas antes do combate, abater alvos de telhados e '
                                     'punir qualquer abertura com tiros carregados.',
                  'difficulty': 17,
                  'threshold_major': 16,
                  'threshold_severe': 29,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 4,
                  'weapon_name': 'Arco Longo de Osso Espiritual',
                  'weapon_range': 'Muito Distante',
                  'weapon_damage': '3d8+4 fís.',
                  'experiences': [{'label': 'Rastreamento Implácavel', 'bonus': 4},
                                  {'label': 'Caça de Cultos Fanáticos', 'bonus': 4}],
                  'features': [{'name': 'Flecha Carregada',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Charged Shot',
                                'text': 'Tesa a corda com energia espiritual e dispara em linha reta até alcance Muito '
                                        'Distante, atravessando múltiplos alvos por 3d10+5 de dano mágico.'},
                               {'name': 'Chuva de Flechas',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Rain of Arrows',
                                'text': 'Salta para o alto planando em correntes de vento e dispara três flechas '
                                        'simultâneas contra alvos em alcance Distante, causando 3d6+4 de dano físico '
                                        'cada.'},
                               {'name': 'Armadilha Espiritual',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Spirit Snare',
                                'text': 'Prepara uma runa oculta no chão em alcance Próximo. O primeiro inimigo que '
                                        'pisar sofre lentidão severa e fica Amaldiçoado (sem poder usar habilidades '
                                        'especiais até passar em Presença 16).'},
                               {'name': 'Coruja Guiada',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Guided Owl',
                                'text': 'Liberta sua coruja espiritual que percorre até alcance Muito Distante, '
                                        'mergulhando sobre um alvo e explodindo em fogo verde para 3d12+5 de dano '
                                        'mágico e Atordoamento.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, é o veterano silencioso que salva o grupo de uma emboscada na '
                                        'floresta ou os contrata para investigar uma vila queimada pelo culto — sem '
                                        'contar que a família morta era dele.',
                      'world_hooks': ["Os 'Filhos da Humanidade' da sua campanha podem ser uma milícia religiosa "
                                      'anti-magia financiada por um duque aliado do rei.',
                                      'Grey Talon sente que seus dias estão contados e quer garantir que Shiv ou os '
                                      'PJs assumam seu posto.'],
                      'encounter_tip': 'Use-o como mentor à distância ou boss trágico caso um PJ possua sangue '
                                       'monstruoso que ele julgue perigoso demais.'}},
 {'slug': 'haze',
  'name': 'Haze',
  'medieval_title': 'A Sombra da Câmara dos Sussurros',
  'quote': 'Durma agora. Quando você acordar, o reino já vai ter esquecido que você existiu.',
  'image': 'assets/images/heroes/haze.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Espiã', 'Sono', 'Assassina'],
  'lore_original': "Agente 'Sandman' da secreta agência OSIC, entrando nos sonhos e sombras para neutralizar ameaças "
                   'ocultistas antes que o público perceba. Responde diretamente ao Agente Marlowe.\n'
                   '\n'
                   'Recebeu ordem de executar Seven, caça a desertora Calico, leva a sério os avisos de Viscous sobre '
                   'o Adversário e prometeu ajudar a pequena criatura onírica Rem a voltar para casa.',
  'lore_medieval': 'Uma operativa sem rosto cuja silhueta feita de fumaça dourada e areia negra se dissolve ao luar. '
                   'Serve à Câmara dos Sussurros — o serviço secreto oculto da Coroa — eliminando hereges, fugitivos '
                   'planares e assassinos rebeldes.\n'
                   '\n'
                   'Suas adagas carregam pó de sonho que derruba sentinelas sem um gemido, mas sua promessa gentil ao '
                   'pequeno Rem revela que ainda resta humanidade sob o véu de fumaça.',
  'connections': [{'target_slug': 'rem',
                   'relation_type': 'Promessa Onírica',
                   'description': 'Fez amizade improvável com Rem nos confins do sono e jurou ajudá-lo a encontrar o '
                                  'caminho de casa.'},
                  {'target_slug': 'seven',
                   'relation_type': 'Contrato de Execução',
                   'description': 'Carrega mandado de morte irrevogável contra o fugitivo Seven.'},
                  {'target_slug': 'calico',
                   'relation_type': 'Alvo Procurado',
                   'description': 'Rastreia a antiga caçadora Calico pelas guildas clandestinas.'},
                  {'target_slug': 'viscous',
                   'relation_type': 'Informante Prioritário',
                   'description': 'É uma das poucas autoridades que acreditam nos alertas de Viscous sobre a ameaça do '
                                  'Abismo.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Furtivo (Skulk)',
                  'description': 'Uma figura de fumaça dourada e olhos luminosos que desliza em névoa e atira adagas '
                                 'de areia sonífera.',
                  'motives_tactics': 'Adormecer o curandeiro ou mago do grupo, desaparecer em fumaça quando cercada e '
                                     'focar rajadas rápidas em um único alvo.',
                  'difficulty': 18,
                  'threshold_major': 16,
                  'threshold_severe': 30,
                  'hp': 6,
                  'stress': 5,
                  'atk_bonus': 4,
                  'weapon_name': 'Agulhas de Fumaça',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '3d8+4 fís.',
                  'experiences': [{'label': 'Infiltração Onírica', 'bonus': 4},
                                  {'label': 'Serviço Secreto da Coroa', 'bonus': 3}],
                  'features': [{'name': 'Adaga Tranquilizante',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Sleep Dagger',
                                'text': 'Lança uma adaga silenciosa em alcance Distante: causa 3d6+3 de dano mágico e '
                                        'o alvo adormece profundamente até sofrer dano ou ser sacudido por um aliado '
                                        '(Teste Instinto 17 evita).'},
                               {'name': 'Bomba de Fumaça',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Smoke Bomb',
                                'text': 'Quando sofrer dano ou for cercada, explode em fumaça ficando Oculta e '
                                        'deslizando até alcance Próximo.'},
                               {'name': 'Obsessão',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Fixation',
                                'text': 'Cada ataque consecutivo de Haze no mesmo alvo acumula +1d4 de dano bônus (até '
                                        '+3d4) até que ela troque de alvo.'},
                               {'name': 'Dança das Balas',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Bullet Dance',
                                'text': 'Gira envolta em redemoinho sombrio, disparando rajadas precisas contra todos '
                                        'os inimigos em alcance Próximo por 3d10+4 de dano físico.'}]},
  'gm_observations': {'non_combat_use': 'No Nível 1, Haze aparece apenas como voz na névoa contratando os PJs para '
                                        'coletar pistas discretas sobre cultistas ou para escoltar um prisioneiro sem '
                                        'fazer perguntas.',
                      'world_hooks': ['A Câmara dos Sussurros pode estar sendo infiltrada pelo próprio Paradoxo ou por '
                                      'agentes de Wraith.',
                                      'Se os PJs capturarem ou ajudarem Rem, ganham contato direto com Haze.'],
                      'encounter_tip': 'Se virar inimiga do grupo por investigarem segredos da Coroa, use Adaga '
                                       'Tranquilizante no personagem mais barulhento e fuja com Bomba de Fumaça se os '
                                       'PJs reagirem rápido.'}},
 {'slug': 'holliday',
  'name': 'Holliday',
  'medieval_title': 'A Xerife da Fronteira Maldita',
  'quote': 'Esse trovador deixou uma vila inteira sangrando na neve. Vou segui-lo até o inferno se precisar.',
  'image': 'assets/images/heroes/holliday.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Xerife', 'Atiradora', 'Perseguidor'],
  'lore_original': 'Xerife de cidade pequena e neta do lendário Doc Holliday. Após o massacre de Macomb cometido pelo '
                   'misterioso Trovador, partiu para Nova York em busca de justiça e vingança.\n'
                   '\n'
                   'Recebe ajuda da repórter Allie Kincaid, ora ao lado do Padre Venator pelo trauma de Macomb e '
                   'simpatiza com Sinclair por causa de divórcios conturbados.',
  'lore_medieval': 'Xerife de uma província mineradora de fronteira cujo povoado inteiro foi exterminado em uma noite '
                   'sangrenta por um bardo assassino conhecido apenas como O Trovador. Deixou sua estrela de cobre na '
                   'capa empoeirada e cavalgou até a capital.\n'
                   '\n'
                   'Empunha uma carabina arcana de cano curto, barris de pólvora al química e um laço espiritual '
                   'abençoado — mistura de justiça fronteiriça com teimosia inquebrável.',
  'connections': [{'target_slug': 'venator',
                   'relation_type': 'Oração Compartilhada',
                   'description': 'Reza em silêncio com Padre Venator pelas vítimas do massacre de sua terra natal.'},
                  {'target_slug': 'sinclair',
                   'relation_type': 'Empatia Inesperada',
                   'description': 'Entende perfeitamente as brigas conjugais presas dentro do manequim dos Sinclair.'},
                  {'target_slug': 'abrams',
                   'relation_type': 'Colegas de Ofício',
                   'description': 'Troca anotações de casos e pistas de fugitivos com o detetive da Cidade Baixa.'}],
  'daggerheart': {'tier': 2,
                  'type': 'À Distância (Ranged)',
                  'description': 'Uma xerife de chapéu de aba larga, olhar cansado de estrada e um laço brilhante '
                                 'enrolado na sela.',
                  'motives_tactics': 'Controlar rotas de fuga com barris explosivos, saltar para terrenos altos e '
                                     'laçar fugitivos para interrogatório.',
                  'difficulty': 14,
                  'threshold_major': 10,
                  'threshold_severe': 20,
                  'hp': 6,
                  'stress': 4,
                  'atk_bonus': 3,
                  'weapon_name': 'Besta-Carabina de Fronteira',
                  'weapon_range': 'Distante',
                  'weapon_damage': '2d8+4 fís.',
                  'experiences': [{'label': 'Lei da Fronteira', 'bonus': 3}, {'label': 'Tiro de Precisão', 'bonus': 4}],
                  'features': [{'name': 'Barril de Pólvora',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Powder Keg',
                                'text': 'Rola um barril incendiário em alcance Próximo que explode ao ser acertado ou '
                                        'após 1 rodada, causando 2d10+3 de dano mágico e deixando alvos Em Chamas.'},
                               {'name': 'Saltador',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Bounce Pad',
                                'text': 'Posiciona um disco rúnico que impulsiona Holliday ou aliados pelo ar até '
                                        'alcance Distante; ao pousar, Holliday provoca onda de impacto de 2d6 de dano '
                                        'físico.'},
                               {'name': 'Tirando o Chapéu',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Crackshot',
                                'text': 'Uma vez por rodada, se Holliday acertar com resultado superior à Dificuldade '
                                        'por 4+, causa +1d6 de dano extra e reduz o movimento do alvo até sua próxima '
                                        'ação.'},
                               {'name': 'Laço Espiritual',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Spirit Lasso',
                                'text': 'Arremessa um laço dourado em alcance Próximo que envolve e puxa o alvo até '
                                        'ela, deixando-o Contido por 1 turno inteiro (Teste Força 14 para escapar).'}]},
  'gm_observations': {'non_combat_use': 'Companheira de estrada ideal para Nível 1! Pode cruzar com o grupo '
                                        'investigando uma aldeia saqueada pelo Trovador, oferecendo armas de pólvora '
                                        'raras e autoridade temporária de delegados.',
                      'world_hooks': ['O Trovador pode ser um antigo vilão do seu mundo ou um aliado corrompido que '
                                      'usa músicas para controlar aldeões.',
                                      'Allie Kincaid (cronista) imprime panfletos na capital que ajudam os PJs quando '
                                      'Holliday confia neles.'],
                      'encounter_tip': 'Se os PJs tentarem fugir de uma prisão ou enfrentar mercenários com ela, use '
                                       'Laço Espiritual para arrastar o líder inimigo para o meio do grupo.'}},
 {'slug': 'infernus',
  'name': 'Infernus',
  'medieval_title': 'O Alquimista da Brasa Viva',
  'quote': 'Aqui na Brasa Viva todo mundo bebe em paz. Quebrou a regra? Vai sair correndo antes que o chão pegue fogo.',
  'image': 'assets/images/heroes/infernus.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Taberneiro', 'Fogo', 'Veloz'],
  'lore_original': "Criatura de fogo ixiana de segunda geração que trabalha como bartender no Jezebel's Billiards Hall "
                   'para ajudar seu chefe e amigo Hank a impedir que o bar feche as portas.\n'
                   '\n'
                   'Já foi parceiro criminoso de Wraith na juventude, é amigo fiel de Abrams, Lady Geist, Mo & Krill, '
                   'Kelvin, Silver e Celeste — e certa vez expulsou Mina aos 16 anos por usar identidade falsa.',
  'lore_medieval': 'Um genasi/efreeti de pele cinzenta e cabeça sempre envolta em chamas douradas sob um chapéu de '
                   'feltro ignífugo. Abandonou os assaltos de rua na juventude e hoje cuida do balcão da Taverna Brasa '
                   'Viva — o ponto neutro mais seguro da Cidade Baixa.\n'
                   '\n'
                   'Serve hidromel apimentado a inquisidores, vampiras e gárgulas sem deixar o salão virar '
                   'carnificina. Mas quando os cobradores ameaçam tomar o prédio de seu velho patrão Hank, o fogo '
                   'volta a correr nas veias.',
  'connections': [{'target_slug': 'abrams',
                   'relation_type': 'Freguês Diário',
                   'description': 'Abrams sempre termina as noites difíceis sentado no balcão da Brasa Viva.'},
                  {'target_slug': 'wraith',
                   'relation_type': 'Passado no Crime',
                   'description': 'Trabalhou com Wraith no passado antes de escolher uma vida honesta atrás do '
                                  'balcão.'},
                  {'target_slug': 'lady-geist',
                   'relation_type': 'Respeito Velho',
                   'description': 'Lady Geist trata o velho amigo Hank com cortesia e protege a taverna de cobradores '
                                  'menores.'},
                  {'target_slug': 'mina',
                   'relation_type': 'Veto de Taverna',
                   'description': 'Expulsou Mina quando adolescente por falsificar selo de idade — ela nunca perdoou a '
                                  'humilhação.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Padrão (Standard)',
                  'description': 'Um taberneiro estiloso de cabeça flamejante e colete impecável que mistura bebidas '
                                 'exóticas e fogo líquido.',
                  'motives_tactics': 'Manter brigas longe da taverna, incendiar múltiplos oponentes com óleo e fugir '
                                     'em rastro de chamas se cercado.',
                  'difficulty': 14,
                  'threshold_major': 10,
                  'threshold_severe': 21,
                  'hp': 7,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Estalos de Brasa',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '2d8+3 mág.',
                  'experiences': [{'label': 'Segredos de Balcão', 'bonus': 4},
                                  {'label': 'Controle de Chamas', 'bonus': 3}],
                  'features': [{'name': 'Napalm',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Napalm',
                                'text': 'Arremessa licor inflamável em cone Próximo. Alvos atingidos sofrem lentidão e '
                                        'tomam +1d4 de dano mágico adicional de qualquer ataque de fogo de Infernus.'},
                               {'name': 'Avanço Flamejante',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Flame Dash',
                                'text': 'Corre em velocidade sobrenatural até alcance Distante deixando um rastro de '
                                        'fogo no chão por 2 rodadas; quem cruzar a trilha sofre 2d6+2 de dano mágico.'},
                               {'name': 'Incendiar',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Afterburn',
                                'text': 'Alvos atingidos duas vezes por Infernus na mesma cena entram Em Chamas, '
                                        'sofrendo 1d6 de dano mágico no início de cada ação até gastarem uma ação para '
                                        'apagar o fogo.'},
                               {'name': 'Combustão Contusiva',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Concussive Combustion',
                                'text': 'Seu corpo superaquece e explode em uma onda circular em alcance Próximo após '
                                        'breve aviso, causando 2d12+3 de dano mágico e Atordoando alvos próximos.'}]},
  'gm_observations': {'non_combat_use': 'O MELHOR NPC hub de Nível 1 para começar a campanha! A Taverna Brasa Viva '
                                        'pode ser a base central onde os PJs conhecem Abrams, Silver, Celeste e Lady '
                                        'Geist em paz.',
                      'world_hooks': ['A Guilda dos Mercadores ou o Sindicato está tentando comprar a hipoteca da '
                                      'Brasa Viva — missão clássica de Nível 1 para salvar o bar.',
                                      'Hank guarda no porão da taverna uma entrada secreta para túneis usados por Mo & '
                                      'Krill.'],
                      'encounter_tip': 'Ele evita queimar o próprio estabelecimento; se brigar dentro da taverna, '
                                       'prefere empurrar baderneiros para a rua antes de usar Combustão Contusiva.'}},
 {'slug': 'ivy',
  'name': 'Ivy',
  'medieval_title': 'A Gárgula Guardiã do Bairro',
  'quote': 'Não sou mais só pedra em telhado nenhum! Essa família me deu um nome, e ninguém toca neles!',
  'image': 'assets/images/heroes/ivy.png',
  'faction': 'Errantes & Ruas da Cidade',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Gárgula', 'Voo', 'Protetora'],
  'lore_original': 'Uma gárgula animada que protegia o bairro de Spanish Harlem até ser adotada pela família Arroyo. '
                   'Depois de desmantelar o cartel Mendoza e capturar Vyper, entrou no ritual para garantir a '
                   'segurança definitiva de sua família.\n'
                   '\n'
                   'Sua irmã adotiva Sophia estuda com Dynamo na universidade e trabalha secretamente como contadora '
                   'de Wraith; Ivy também adora as histórias contadas por Paige na vizinhança.',
  'lore_medieval': 'Esculpida há séculos para vigiar o campanário de uma capela humilde, Ivy despertou durante uma '
                   'tempestade arcana e desceu do telhado — apenas para ser acolhida com comida quente e um chapéu '
                   'tricotado pela família de artesãos Arroyo.\n'
                   '\n'
                   'Apesar das asas de pedra e garras afiadas, tem coração entusiasta de irmã mais nova, protege o '
                   'bairro pobre contra bandidos e transporta aliados pelos ares quando o perigo aperta.',
  'connections': [{'target_slug': 'dynamo',
                   'relation_type': 'Tutor da Irmã',
                   'description': 'Agradece ao professor Dynamo por orientar sua irmã humana Sophia na Academia.'},
                  {'target_slug': 'wraith',
                   'relation_type': 'Segredo Perigoso',
                   'description': 'Ainda não descobriu totalmente que sua irmã Sophia trabalha nas finanças do império '
                                  'de Wraith.'},
                  {'target_slug': 'vyper',
                   'relation_type': 'Prisioneira Escapada',
                   'description': 'Já capturou a criminosa Vyper pelas ruas do bairro — e Vyper morre de inveja da '
                                  'fama heroica de Ivy.'},
                  {'target_slug': 'paige',
                   'relation_type': 'Amiga de Histórias',
                   'description': 'Adora ouvir os contos lidos por Paige para as crianças da vizinhança.'}],
  'daggerheart': {'tier': 1,
                  'type': 'Suporte (Support)',
                  'description': 'Uma gárgula alada de olhar expressivo e boina torta que mistura vinhas mágicas, '
                                 'pedra e heroísmo.',
                  'motives_tactics': 'Conectar-se ao guerreiro do grupo, carregar aliados para posições seguras pelos '
                                     'ares e virar estátua para segurar ataques letais.',
                  'difficulty': 12,
                  'threshold_major': 7,
                  'threshold_severe': 14,
                  'hp': 6,
                  'stress': 4,
                  'atk_bonus': 1,
                  'weapon_name': 'Besta Leve & Garras de Granito',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '1d8+3 fís.',
                  'experiences': [{'label': 'Patrulha de Telhados', 'bonus': 3},
                                  {'label': 'Lealdade Familiar', 'bonus': 3}],
                  'features': [{'name': 'Espinhos Enredantes',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Entangling Thorns',
                                'text': 'Lança sementes em alcance Próximo criando um tapete de espinhos por 2 '
                                        'rodadas: inimigos na área ficam lentos e sofrem 1d6+2 de dano mágico por '
                                        'turno.'},
                               {'name': 'Conexão Puerária',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Kudzu Connection',
                                'text': 'Liga-se por um fio verdejante a um aliado em alcance Próximo. Sempre que Ivy '
                                        'se curar ou ganhar ataque extra, o aliado vinculado recebe o mesmo '
                                        'benefício.'},
                               {'name': 'Forma de Pedra',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Stone Form',
                                'text': 'Quando um golpe atingir Ivy, ela petrifica no ar e cai com estrondo: anula o '
                                        'dano recebido, cura 1 PV, causa 1d10+2 de dano em Corpo a Corpo e atordoa '
                                        'adjacentes.'},
                               {'name': 'Entrega Aérea',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Air Drop',
                                'text': 'Agarra um aliado, voa até alcance Distante e o solta em área segura causando '
                                        'uma explosão de pó de pedra (1d12+3 de dano mágico nos inimigos abaixo).'}]},
  'gm_observations': {'non_combat_use': 'Aliada fantástica já no Nível 1! Pode guiar o grupo pelos telhados da cidade, '
                                        'contar fofocas do bairro ou pedir ajuda quando sua irmã Sophia se envolver '
                                        'fundo demais com Wraith.',
                      'world_hooks': ['O escultor que criou Ivy séculos atrás pode ter deixado outras gárgulas '
                                      'dormentes em torres antigas do reino.',
                                      'O conflito entre proteger a família Arroyo e enfrentar o império de Wraith gera '
                                      'ótimo drama moral.'],
                      'encounter_tip': 'Com grupo Nível 1, use Entrega Aérea para salvar um PJ caindo de ponte ou '
                                       'posicionar o combatente corpo a corpo direto no arqueiro inimigo.'}},
 {'slug': 'kelvin',
  'name': 'Kelvin',
  'medieval_title': 'O Explorador da Cúpula Glacial',
  'quote': 'Eu atravessei o oitavo portal no gelo eterno. O problema é que nem tudo que voltou dentro de mim sabe seu '
           'próprio nome.',
  'image': 'assets/images/heroes/kelvin.png',
  'faction': 'Guilda dos Artífices',
  'campaign_role': 'Aliado',
  'deadlock_tags': ['Gelo', 'Explorador', 'Cura'],
  'lore_original': 'Famoso explorador-cientista que desapareceu em uma expedição ao Ártico em busca do oitavo portão '
                   'astral, financiada por Lady Geist. Voltou transformado em um corpo gélido sem memória clara do que '
                   'ocorreu além do gelo.\n'
                   '\n'
                   'É odiado sem motivo aparente por Seven, caçado pela guilda Paradox, amigo de Dynamo e Infernus, '
                   "idolatrado por Paige e compreendido por Victor como outro 'cadáver que anda'. Baba suspeita que "
                   'ele não é o verdadeiro Kelvin.',
  'lore_medieval': 'O mais célebre cartógrafo e navegador polar do reino, desaparecido há sete anos após liderar uma '
                   'expedição às Geleiras do Fim do Mundo para mapear um portal antigo financiado pela Casa Geist. '
                   'Regressou sozinho, envolto em neve eterna e com o peito pulsando geada azul.\n'
                   '\n'
                   'Cavalheiro generoso que cura feridos com névoa congelante e desliza sobre pontes de gelo no ar — '
                   'mas às vezes fala em vozes antigas que fazem bruxas como Baba estreitarem os olhos.',
  'connections': [{'target_slug': 'lady-geist',
                   'relation_type': 'Patrocinadora Secreta',
                   'description': 'Lady Geist financiou sua expedição ártica buscando pistas sobre imortalidade e '
                                  'portais antigos.'},
                  {'target_slug': 'seven',
                   'relation_type': 'Ódio Inexplicado',
                   'description': 'Seven nutre rancor obsessivo por Kelvin, talvez por conhecer o que habitava o '
                                  'oitavo portão.'},
                  {'target_slug': 'victor',
                   'relation_type': 'Irmandade de Cadáveres',
                   'description': 'Reconhece em Victor a mesma estranha condição de quem morreu e voltou diferente.'},
                  {'target_slug': 'baba',
                   'relation_type': 'Desconfiança Velha',
                   'description': 'Baba desconfia abertamente de que a alma dentro daquele corpo não seja a do '
                                  'explorador original.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Suporte (Support)',
                  'description': 'Um explorador robusto de barba ruiva congelada, manto térmico e luvas que exalam '
                                 'nevasca azul.',
                  'motives_tactics': 'Deslizar por pontes de gelo acima do combate, retardar hordas com feixes árticos '
                                     'e erguer cúpulas impenetráveis para salvar aliados.',
                  'difficulty': 16,
                  'threshold_major': 17,
                  'threshold_severe': 31,
                  'hp': 8,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Lança-Geada & Raio Polar',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '3d6+4 mág.',
                  'experiences': [{'label': 'Cartografia Extrema', 'bonus': 4},
                                  {'label': 'Sobrevivência Glacial', 'bonus': 3}],
                  'features': [{'name': 'Granada Congelante',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Frost Grenade',
                                'text': 'Lança uma ampola de gelo em alcance Distante: inimigos na explosão sofrem '
                                        '3d6+3 de dano mágico e lentidão, enquanto aliados na névoa curam 1 PV.'},
                               {'name': 'Caminho de Gelo',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Ice Path',
                                'text': 'Cria uma passarela de cristal congelado no ar permitindo que Kelvin e aliados '
                                        'caminhem sobre abismos e muralhas até alcance Distante.'},
                               {'name': 'Feixe Ártico',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Arctic Beam',
                                'text': 'Dispara um feixe contínuo de frio absoluto em alcance Próximo causando 3d8+4 '
                                        'de dano mágico e reduzindo a velocidade de ataque do alvo até a próxima '
                                        'rodada.'},
                               {'name': 'Abrigo Gélido',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Frozen Shelter',
                                'text': 'Ergue um domo de gelo intransponível em alcance Próximo por 2 turnos. Nenhuma '
                                        'flecha ou feitiço atravessa de fora ou dentro; todos os aliados dentro '
                                        'recuperam 2 PV rapidamente.'}]},
  'gm_observations': {'non_combat_use': 'Como explorador célebre, pode contratar o grupo no Nível 1 para recuperar '
                                        'diários perdidos de sua expedição ou financiar mapas de regiões inexploradas.',
                      'world_hooks': ['O mistério de Baba está certo: o que voltou do 8º portal pode ser uma entidade '
                                      'glacial que acredita ser Kelvin.',
                                      'Paradox tenta roubar os diários árticos dele para abrir novas fendas '
                                      'temporais.'],
                      'encounter_tip': 'Abrigo Gélido muda qualquer batalha: use para prender um único boss dentro do '
                                       'domo com o grupo ou proteger os PJs enquanto se curam.'}},
 {'slug': 'lady-geist',
  'name': 'Lady Geist',
  'medieval_title': 'A Condessa do Pacto Escarlate',
  'quote': 'Cinquenta anos atrás comprei a juventude em troca de um braço. Hoje, o demônio quer o resto do corpo.',
  'image': 'assets/images/heroes/lady-geist.png',
  'faction': 'Corte Carmesim',
  'campaign_role': 'Boss',
  'deadlock_tags': ['Aristocrata', 'Pacto', 'Roubo de Vida'],
  'lore_original': 'Lady Jeanne Geist selou há 50 anos o demônio Oathkeeper dentro do próprio braço através de um '
                   'pacto oculto. À medida que o selo enfraquece, precisa alimentar o braço com essência vital e luta '
                   'no ritual para impedir que Oathkeeper a mate.\n'
                   '\n'
                   'Financiou a expedição de Kelvin, fez negócios com Maximilian Fairfax, odeia Paradox por roubar o '
                   'retrato de seu falecido marido, é idolatrada por Mina e caçada implacavelmente por Padre Venator.',
  'lore_medieval': 'Uma condessa imponente de vestido verde-esmeralda, leque de marfim e uma luva prateada presa por '
                   'runas de selamento sobre o braço esquerdo monstruoso. Há meio século, para salvar sua casa nobre '
                   'da ruína, aprisionou o arquidemônio Juramentado na própria carne.\n'
                   '\n'
                   'Na corte, financia expedições, bailes e guildas. Nos salões secretos, drena a vida de tolos e '
                   'traidores quando a fome do braço ameaça devorar sua alma.',
  'connections': [{'target_slug': 'venator',
                   'relation_type': 'Caça Inquisitorial',
                   'description': 'Padre Venator conhece o segredo de seu braço demoníaco e jurou expurgar tanto a '
                                  'condessa quanto Oathkeeper.'},
                  {'target_slug': 'paradox',
                   'relation_type': 'Vingança Pessoal',
                   'description': 'Prometeu uma fortuna pela cabeça de Paradox após a ladra roubar a pintura sagrada '
                                  'de seu marido.'},
                  {'target_slug': 'mina',
                   'relation_type': 'Ídolo Aristocrático',
                   'description': 'A jovem vampira Mina sonha em alcançar o prestígio e a frieza letal de Lady Geist.'},
                  {'target_slug': 'kelvin',
                   'relation_type': 'Mecenas Oculta',
                   'description': 'Pagou pelos navios da expedição de Kelvin esperando encontrar um meio de quebrar '
                                  'seu pacto no gelo.'}],
  'daggerheart': {'tier': 4,
                  'type': 'Solo',
                  'description': 'Uma nobre gélida de beleza intocada cujo braço esquerdo brilha com veias verdes e '
                                 'correntes demoníacas.',
                  'motives_tactics': 'Sacrificar a própria vida para lançar explosões devastadoras, drenar saúde à '
                                     'distância e inverter o combate com Permuta Anímica quando ferida.',
                  'difficulty': 20,
                  'threshold_major': 25,
                  'threshold_severe': 45,
                  'hp': 11,
                  'stress': 6,
                  'atk_bonus': 4,
                  'weapon_name': 'Revolver Rúnico / Estilhaços de Sangue',
                  'weapon_range': 'Distante',
                  'weapon_damage': '4d8+12 mág.',
                  'experiences': [{'label': 'Alta Intriga da Corte', 'bonus': 4},
                                  {'label': 'Pacto do Juramentado', 'bonus': 4}],
                  'features': [{'name': 'Implacável (3)',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': '',
                                'text': 'Lady Geist pode receber foco até 3 vezes por turno do Mestre ao gastar Medo '
                                        'normalmente.'},
                               {'name': 'Bomba de Essência',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Essence Bomb',
                                'text': 'Marca 1 PV em si mesma para lançar um orbe verde-ácido em alcance Distante. '
                                        'Detona após um instante causando 4d10+10 de dano mágico na área.'},
                               {'name': 'Drenagem de Vida',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Life Drain',
                                'text': 'Liga um fio espectral a um alvo em alcance Próximo drenando sua essência por '
                                        '4d6+8 de dano mágico contínuo enquanto recupera 2 PV em si mesma.'},
                               {'name': 'Malícia',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Malice',
                                'text': 'Sacrifica 1 Estresse para disparar cacos de sangue amaldiçoado em alcance '
                                        'Distante (3d8+8 mágico); alvos atingidos ficam lentos e sofrem +1d6 de dano '
                                        'de qualquer fonte até o fim da rodada.'},
                               {'name': 'Permuta Anímica',
                                'kind': 'Ação',
                                'cost': '2 Medo',
                                'source_ability': 'Soul Exchange',
                                'text': 'Quando Lady Geist estiver com 4 PV ou menos, toca ou fita um PJ em alcance '
                                        'Próximo (Teste Presença 20): em falha, ela troca seus PV restantes com os PV '
                                        'atuais da vítima!'}]},
  'gm_observations': {'non_combat_use': 'Patrona nobre perfeita para campanhas políticas desde o Nível 1! Ela pode '
                                        'contratar o grupo para recuperar a pintura roubada por Paradox ou silenciar '
                                        'um chantagista — pagando muito bem.',
                      'world_hooks': ['Seu neto (Dr. Johann Geist) está secretamente procurando aliados capazes de '
                                      'libertá-la ou matá-la antes que Oathkeeper rompa o selo.',
                                      'Se o grupo ajudá-la nos níveis baixos, enfrentarão um dilema moral terrível '
                                      'quando descobrirem do que ela se alimenta.'],
                      'encounter_tip': 'Permuta Anímica é o momento mais memorável da mesa: descreva o braço '
                                       'monstruoso rasgando a luva antes do feitiço para dar tensão cinematográfica.'}},
 {'slug': 'lash',
  'name': 'Lash',
  'medieval_title': 'O Campeão Arrogante da Arena',
  'quote': 'Eu sou o maior lutador que esta cidade já viu. E quem disser o contrário vai voar até o teto e cair de '
           'cara.',
  'image': 'assets/images/heroes/lash.png',
  'faction': 'Sindicato da Sombra',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Arrogante', 'Aéreo', 'Gladiador'],
  'lore_original': "Jacob Lash é o campeão narcisista das lutas do Bear Pit. Sua descrição oficial resume tudo: 'Jacob "
                   "Lash é um babaca'. Entrou no ritual só para provar sua superioridade e desejar um mundo sem "
                   'Bebop.\n'
                   '\n'
                   'É odiado pelo cartel Mendoza e por Wraith após vencer uma luta que devia ter entregado, e vive '
                   'sendo perseguido pela obsessão apaixonada de Vyper.',
  'lore_medieval': 'Um gladiador bigodudo de ombros largos, luvas de ferro e chicotes rúnicos que venceu cem lutas no '
                   'Fosso do Urso sem nunca recusar aplausos ou provocar a plateia. Recusou-se a perder um combate '
                   'comprado por chefes do crime puramente por orgulho.\n'
                   '\n'
                   'Usa ganchos no teto para voar acima dos oponentes e esmagá-los no chão como troféus.',
  'connections': [{'target_slug': 'bebop',
                   'relation_type': 'Rivalidade Visceral',
                   'description': "Odeia Bebop por roubar os holofotes da arena com 'truques de sucata'."},
                  {'target_slug': 'vyper',
                   'relation_type': 'Obsessão Unilateral',
                   'description': 'Vyper é apaixonada por ele e o persegue — para incômodo cômico até do próprio '
                                  'Lash.'},
                  {'target_slug': 'wraith',
                   'relation_type': 'Dívida de Orgulho',
                   'description': 'Deu prejuízo milionário às apostas de Wraith ao nocautear um oponente quando devia '
                                  'cair no 3º assalto.'}],
  'daggerheart': {'tier': 2,
                  'type': 'Brutamontes (Bruiser)',
                  'description': 'Um gladiador musculoso de bigode impecável, peito estufado e chicotes de aço presos '
                                 'aos antebraços.',
                  'motives_tactics': 'Subir em vigas e telhados, mergulhar em golpes sísmicos, exibir-se para qualquer '
                                     'plateia e arremessar alvos uns contra os outros.',
                  'difficulty': 15,
                  'threshold_major': 11,
                  'threshold_severe': 22,
                  'hp': 8,
                  'stress': 4,
                  'atk_bonus': 3,
                  'weapon_name': 'Punhos de Arena & Chicote',
                  'weapon_range': 'Corpo a Corpo',
                  'weapon_damage': '2d10+4 fís.',
                  'experiences': [{'label': 'Espetáculo de Arena', 'bonus': 4},
                                  {'label': 'Acrobacia com Gancho', 'bonus': 3}],
                  'features': [{'name': 'Ataque Terrestre',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Ground Strike',
                                'text': 'Se Lash estiver acima do alvo, mergulha como um meteoro causando 2d12+4 de '
                                        'dano físico em cone frontal; quanto maior a altura, maior o impacto (+1d6 se '
                                        'saltou de local elevado).'},
                               {'name': 'Arpéu',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Grapple',
                                'text': 'Lança seu gancho em uma viga, poste ou inimigo em alcance Distante e se puxa '
                                        'imediatamente pelos ares para preparar um mergulho.'},
                               {'name': 'Açoite',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Flog',
                                'text': 'Estala o chicote em alcance Próximo causando 2d6+3 de dano e recuperando 1 PV '
                                        'para si graças ao próprio entusiasmo.'},
                               {'name': 'Pancada Mortal',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Death Slam',
                                'text': 'Prende até três inimigos em alcance Próximo com seus chicotes, ergue-os no ar '
                                        'e os esmaga no chão escolhido em alcance Próximo, causando 2d10+5 de dano e '
                                        'Atordoamento.'}]},
  'gm_observations': {'non_combat_use': 'Rival perfeito de taverna ou torneio no Nível 1! Pode humilhar os PJs em uma '
                                        'queda-de-braço ou contratá-los só para carregar suas bolsas enquanto ele '
                                        'mesmo estraga tudo por vaidade.',
                      'world_hooks': ['Capangas do submundo podem tentar assassiná-lo na arena e acabar atingindo os '
                                      'PJs na plateia.',
                                      'Se um PJ derrotá-lo em duelo limpo, ganha respeito eterno das tavernas da '
                                      'Cidade Baixa.'],
                      'encounter_tip': 'Lash sempre precisa de vigas, colunas ou telhados por perto para usar Arpéu -> '
                                       'Ataque Terrestre. Faça-o comentar cada golpe como se estivesse narrando a '
                                       'própria lenda.'}},
 {'slug': 'mcginnis',
  'name': 'McGinnis',
  'medieval_title': 'A Engenheira das Sentinelas',
  'quote': 'Magia de sangue é poesia barata. Me dá três caixas de latão, dois núcleos de éter e vinte minutos que eu '
           'fecho a ponte.',
  'image': 'assets/images/heroes/mcginnis.png',
  'faction': 'Guilda dos Artífices',
  'campaign_role': 'NPC Social',
  'deadlock_tags': ['Engenheira', 'Torres', 'Estrategista'],
  'lore_original': 'Engenheira prodígio recrutada a dedo por Maximilian Fairfax após criar uma máquina de refino '
                   'espiritual. Participa do ritual como campo de testes ao vivo para seu arsenal avançado.\n'
                   '\n'
                   "É admirada pelo testador Deadman Danny ('Maggie'), detestada pelo herdeiro fugitivo Pocket, "
                   'visitada para conselhos por Solomon e alvo frequente de roubos de Paradox.',
  'lore_medieval': 'Mestra-artífice chefe da Casa Fairfax, famosa por transformar éter bruto em torres de balistas '
                   'autônomas, muros de força rúnica e foguetes de cerco. Usa avental de couro chamuscado e um martelo '
                   'de calibragem que dobra como arma.\n'
                   '\n'
                   'Não tem paciência para intrigas de nobres nem para o choro de Pocket: se o duque paga pelo aço e '
                   'pelas gemas, ela constrói as máquinas que ganham guerras.',
  'connections': [{'target_slug': 'pocket',
                   'relation_type': 'Desprezo Mútuo',
                   'description': 'Pocket a despreza por ter construído as armas da tirania de seu pai; ela o acha um '
                                  'mimado ingrato.'},
                  {'target_slug': 'deadman-danny',
                   'relation_type': 'Admirador Incômodo',
                   'description': 'Danny tenta impressioná-la testando seus propulsores sem ler os manuais de '
                                  'segurança.'},
                  {'target_slug': 'paradox',
                   'relation_type': 'Vítima de Furtos',
                   'description': 'Já teve protótipos preciosos roubados de sua forja pelas operações temporais de '
                                  'Paradox.'},
                  {'target_slug': 'solomon',
                   'relation_type': 'Conselheiro Improvável',
                   'description': 'Quando exausta da política dos artífices, senta na praça para jogar xadrez com '
                                  'Solomon.'}],
  'daggerheart': {'tier': 3,
                  'type': 'Líder (Leader)',
                  'description': 'Uma artífice prática de lenço vermelho no cabelo, carregando uma pesada repetidora '
                                 'rúnica e caixas de autômatos.',
                  'motives_tactics': 'Fortificar gargalos com sentinelas automáticas, dividir o grupo com muralhas '
                                     'espectrais e bombardear áreas cercadas.',
                  'difficulty': 16,
                  'threshold_major': 18,
                  'threshold_severe': 32,
                  'hp': 8,
                  'stress': 5,
                  'atk_bonus': 3,
                  'weapon_name': 'Metralhadora de Virotes Rúnicos',
                  'weapon_range': 'Distante',
                  'weapon_damage': '3d8+4 fís.',
                  'experiences': [{'label': 'Engenharia de Cerco', 'bonus': 4},
                                  {'label': 'Logística de Guilda', 'bonus': 3}],
                  'features': [{'name': 'Minitorreta',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Mini Turret',
                                'text': 'Instala uma torre autômata (Dif. 13, 2 PV) em alcance Próximo. No início de '
                                        'cada turno do Mestre, a torre atira em um inimigo à vista por 2d8+2 de dano '
                                        'mágico.'},
                               {'name': 'Espectro Curandeiro',
                                'kind': 'Ação',
                                'cost': '1 Estresse',
                                'source_ability': 'Medicinal Specter',
                                'text': 'Libera um constructo curativo flutuante: aliados em alcance Muito Próximo '
                                        'recuperam 1 PV por turno enquanto o constructo (1 PV) permanecer inteiro.'},
                               {'name': 'Parede Espectral',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Spectral Wall',
                                'text': 'Ergue uma barreira translúcida de 12 metros dividindo o campo de batalha por '
                                        '2 turnos. Ao surgir, causa 3d6+3 de dano mágico e lentidão a quem estiver na '
                                        'linha.'},
                               {'name': 'Bombardeio Intenso',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Heavy Barrage',
                                'text': 'Dispara dos ombros uma salva contínua de seis mísseis rúnicos teleguiados '
                                        'sobre uma área em alcance Muito Distante, causando 3d10+5 de dano mágico.'}]},
  'gm_observations': {'non_combat_use': 'Ferreira/artífice mestre para melhorar equipamentos do grupo desde o Nível 1! '
                                        'Em troca de peças de golens (ou investigar roubos na oficina), ela aprimora '
                                        'armas e armaduras dos PJs.',
                      'world_hooks': ['Se descobrir que Maximilian Fairfax usou seus projetos para matar inocentes, '
                                      'ela pode virar peça-chave na queda do duque.',
                                      'Ela adoraria examinar o núcleo de Bebop — gerando conflito entre ciência e '
                                      'empatia.'],
                      'encounter_tip': 'Use Parede Espectral para separar o guerreiro do resto do grupo, forçando os '
                                       'PJs a destruir suas sentinelas rapidamente.'}},
 {'slug': 'mina',
  'name': 'Mina',
  'medieval_title': 'A Condessinha de Sangue Novo',
  'quote': 'Por favor, não suje meu guarda-chuva de renda. Sabe quanto custa lavar sangue de plebeu dessa seda?',
  'image': 'assets/images/heroes/mina.png',
  'faction': 'Corte Carmesim',
  'campaign_role': 'Inimigo',
  'deadlock_tags': ['Vampira', 'Nobre', 'Morcegos'],
  'lore_original': 'Ex-aluna mimada da Academia Blackmore que foi transformada em vampira após o assassinato de seu '
                   'noivo arranjado — embora seus pais tenham estragado o ritual de transformação. Entra na batalha '
                   'querendo virar Viscondessa.\n'
                   '\n'
                   'Odeia seu antigo noivo arranjado Pocket, idolatra Lady Geist, guarda rancor de Infernus por tê-la '
                   'barrado aos 16 anos e é detestada pela ex-colega Darcy Graves.',
  'lore_medieval': 'Filha mimada de barões banqueiros que forçaram sua transformação em vampira depois de um noivado '
                   'político ruinoso. Veste vestidos góticos impecáveis, carrega um guarda-chuva laminado contra o sol '
                   'e comanda enxames de morcegos.\n'
                   '\n'
                   'Ambiciona usurpar um assento de Viscondessa na Corte Carmesim e provar que não é apenas uma garota '
                   'fútil — mesmo que seus acessos de fúria aristocrática digam o contrário.',
  'connections': [{'target_slug': 'pocket',
                   'relation_type': 'Ex-Noivado Arranjado',
                   'description': 'Culpa Pocket pelo vexame político do noivado rompido e quer vê-lo humilhado.'},
                  {'target_slug': 'lady-geist',
                   'relation_type': 'Ídolo Sombrio',
                   'description': 'Copia a elegância gelada de Lady Geist tentando impressionar a Corte Carmesim.'},
                  {'target_slug': 'graves',
                   'relation_type': 'Desprezo de Academia',
                   'description': 'As duas se detestam desde os tempos de estudo na Real Academia.'},
                  {'target_slug': 'infernus',
                   'relation_type': 'Ressentimento Infantil',
                   'description': 'Nunca esqueceu o dia em que o taberneiro de fogo a expulsou da Brasa Viva na '
                                  'adolescência.'}],
  'daggerheart': {'tier': 1,
                  'type': 'Furtivo (Skulk)',
                  'description': 'Uma jovem vampira aristocrática de vestido rubro e sombrinha de renda com lâmina '
                                 'oculta.',
                  'motives_tactics': 'Atacar alvos já feridos, fugir em nuvem de morcegos antes de apanhar de volta e '
                                     'exibir superioridade nobre.',
                  'difficulty': 13,
                  'threshold_major': 6,
                  'threshold_severe': 12,
                  'hp': 5,
                  'stress': 4,
                  'atk_bonus': 2,
                  'weapon_name': 'Pistolão Rúnico & Sombrinha',
                  'weapon_range': 'Próximo',
                  'weapon_damage': '1d8+3 fís.',
                  'experiences': [{'label': 'Alta Sociedade Vampírica', 'bonus': 3},
                                  {'label': 'Intimidação Mimada', 'bonus': 2}],
                  'features': [{'name': 'Sombrinha',
                                'kind': 'Ação',
                                'cost': '',
                                'source_ability': 'Rake',
                                'text': 'Corta um alvo em Corpo a Corpo causando 1d8+2 de dano mágico (+1d6 se o alvo '
                                        'estiver abaixo da metade dos PV) e recuperando 1 PV para si.'},
                               {'name': 'Debandada Sanguínea',
                                'kind': 'Reação',
                                'cost': '1 Estresse',
                                'source_ability': 'Sanguine Retreat',
                                'text': 'Quando ameaçada, dispersa-se em névoa intangível voando até alcance Próximo; '
                                        'pode gastar outro Estresse para repetir o voo.'},
                               {'name': 'Beijo da Vampira',
                                'kind': 'Passiva',
                                'cost': '',
                                'source_ability': 'Love Bites',
                                'text': 'Cada ataque à distância de Mina acumula marcas de sede: ao atingir duas vezes '
                                        'o mesmo alvo na cena, ele sofre uma mordida espectral adicional de 1d8 de '
                                        'dano mágico.'},
                               {'name': 'Nox Nostra',
                                'kind': 'Ação',
                                'cost': '1 Medo',
                                'source_ability': 'Nox Nostra',
                                'text': 'Liberta um enxame estridente de morcegos perseguidores que avançam até '
                                        'alcance Distante, causando 1d10+4 de dano mágico e reduzindo a '
                                        'visão/concentração dos alvos.'}]},
  'gm_observations': {'non_combat_use': 'Rival perfeita para grupo Nível 1! Pode cruzar com os PJs em um baile da '
                                        'nobreza, desprezar os trajes deles e acabar contratando-os para fazer um '
                                        "'trabalho sujo' contra Pocket ou Graves.",
                      'world_hooks': ['Seus pais estão endividados com a Corte Carmesim e podem vendê-la a um ancião '
                                      'vampiro se ela falhar.',
                                      'Apesar de arrogante, Mina morre de medo da própria transformação incompleta sob '
                                      'luz solar.'],
                      'encounter_tip': 'Como rival de Tier 1, é ágil mas frágil (5 PV). Se tomar um golpe Severo, foge '
                                       'imediatamente com Debandada Sanguínea jurando vingança.'}}]
