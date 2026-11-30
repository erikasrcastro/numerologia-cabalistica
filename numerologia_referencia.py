import unicodedata
from datetime import date

# 1. Tabela cabalística
GRUPOS = {
    1: 'AIQJY', 2: 'BKR', 3: 'CGLS', 4: 'DMT',
    5: 'EHN', 6: 'UVWXÇ', 7: 'OZ', 8: 'FP'
}
TABELA = {letra: numero for numero, letras in GRUPOS.items()
          for letra in letras}
VOGAIS = 'AEIOU'
SINAIS = {"'": 2, '’': 2, '´': 2, '~': 3, '^': 7, '°': 7}

# Perfis adaptados do material de Numerologia Cabalística fornecido.
INTERPRETACOES = {1: {'titulo': 'Independência, iniciativa e liderança',
     'motivacao_central': 'Sua principal busca interior é ter liberdade para decidir, conduzir a própria vida '
                          'e realizar objetivos pelos próprios méritos. Você pode sentir satisfação ao iniciar '
                          'algo, vencer desafios e ser reconhecido por sua capacidade, sem depender de '
                          'aprovação ou autorização constante.',
     'necessidades_emocionais': 'Autonomia, espaço para agir, reconhecimento por conquistas e liberdade de '
                                'pensamento.',
     'caracteristicas': 'Iniciativa, ambição, criatividade, objetividade e preferência por assumir a direção. '
                        'Pode gostar mais de definir o caminho do que de cuidar de cada detalhe.',
     'em_equilibrio': 'Expressa confiança, coragem e foco. Assume responsabilidades, abre caminhos e lidera '
                      'respeitando a autonomia alheia.',
     'em_desequilibrio': 'Quando sente sua capacidade ou liberdade ameaçada, pode ficar impaciente, rejeitar '
                         'conselhos, querer impor decisões ou reagir de modo ríspido. A autossuficiência pode '
                         'virar dificuldade de pedir ajuda.',
     'situacoes': {'No trabalho': 'Ao receber um projeto, tende a querer definir a estratégia e trabalhar com '
                                  'autonomia. Pode se frustrar quando precisa pedir autorização para cada '
                                  'decisão.',
                   'Em um relacionamento amoroso': 'Valoriza um vínculo que respeite sua individualidade. Pode '
                                                   'demonstrar carinho tomando iniciativas, mas precisa evitar '
                                                   'decidir pelo parceiro.',
                   'Na convivência familiar': 'Pode assumir a frente das decisões da casa e resolver problemas '
                                              'rapidamente. Em excesso, acaba não ouvindo o que os familiares '
                                              'desejam.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode defender sua posição '
                                                                      'imediatamente, sobretudo se interpretar '
                                                                      'a crítica como tentativa de controle. '
                                                                      'Em equilíbrio, avalia o argumento sem '
                                                                      'confundi-lo com uma ameaça à sua '
                                                                      'autoridade.',
                   'Diante de uma mudança inesperada': 'Tende a procurar uma saída própria e retomar o comando '
                                                       'da situação; pode resistir quando a mudança lhe é '
                                                       'imposta.',
                   'Na relação com dinheiro': 'Pode buscar independência financeira, empreender ou investir em '
                                              'projetos próprios para não depender de terceiros. O '
                                              'reconhecimento também pode influenciar suas escolhas.',
                   'Quando alguém precisa de ajuda': 'Pode incentivar a pessoa a recuperar autonomia, '
                                                     'oferecendo uma solução ou ajudando-a a tomar a '
                                                     'iniciativa.'},
     'desenvolvimento': 'Aprender a ouvir, delegar, aceitar colaboração e distinguir liderança de controle. '
                        'Ser independente não exige fazer tudo sozinho.',
     'frase': 'Quero ter liberdade para construir meu próprio caminho.'},
 2: {'titulo': 'Paz, pertencimento e cooperação',
     'motivacao_central': 'Sua busca interior é viver em harmonia com as pessoas, sentir-se compreendido e '
                          'estabelecer relações nas quais exista apoio mútuo. A qualidade dos vínculos e a '
                          'possibilidade de colaborar podem importar mais do que ocupar uma posição de '
                          'destaque.',
     'necessidades_emocionais': 'Companheirismo, segurança afetiva, gentileza, reciprocidade e ambientes sem '
                                'hostilidade.',
     'caracteristicas': 'Sensibilidade, atenção aos outros, diplomacia, capacidade de escutar e disposição '
                        'para conciliar interesses diferentes. Pode preferir colaborar nos bastidores.',
     'em_equilibrio': 'Consegue negociar sem humilhar, acolher perspectivas diferentes e construir acordos. '
                      'Sua gentileza convive com limites pessoais claros.',
     'em_desequilibrio': 'Pode evitar decisões difíceis, ceder para não desagradar, buscar aprovação em '
                         'excesso ou guardar mágoas. A frustração acumulada pode surgir como ironia, silêncio '
                         'ou críticas indiretas.',
     'situacoes': {'No trabalho': 'Pode perceber tensões entre colegas e atuar como mediador, ajudando a '
                                  'equipe a trabalhar em conjunto sem precisar ser o centro das atenções.',
                   'Em um relacionamento amoroso': 'Valoriza demonstrações de cuidado, diálogo e presença. '
                                                   'Pode deixar de dizer o que deseja por receio de provocar '
                                                   'uma discussão.',
                   'Na convivência familiar': 'Tende a buscar acordos e reunir pessoas que estão afastadas. '
                                              'Pode assumir o papel de pacificador mesmo quando também está '
                                              'magoado.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode sentir profundamente uma crítica e '
                                                                      'tentar restaurar a boa relação antes de '
                                                                      'defender seu ponto de vista. Em '
                                                                      'equilíbrio, consegue discordar com '
                                                                      'respeito.',
                   'Diante de uma mudança inesperada': 'Pode procurar apoio ou conversar com pessoas de '
                                                       'confiança antes de decidir o que fazer, buscando '
                                                       'recuperar a sensação de estabilidade emocional.',
                   'Na relação com dinheiro': 'Tende a valorizar conforto e segurança sem necessariamente '
                                              'buscar ostentação. Pode aceitar condições desfavoráveis para '
                                              'evitar atritos em uma negociação.',
                   'Quando alguém precisa de ajuda': 'Costuma oferecer escuta, companhia e colaboração, '
                                                     'tentando compreender o que a pessoa realmente precisa.'},
     'desenvolvimento': 'Desenvolver assertividade, decidir sem depender sempre da aprovação alheia e aprender '
                        'que estabelecer limites não destrói relações saudáveis.',
     'frase': 'Quero viver em paz e sentir que existe compreensão entre nós.'},
 3: {'titulo': 'Expressão, criatividade e alegria',
     'motivacao_central': 'Sua busca interior é expressar ideias, sentimentos e talentos, viver experiências '
                          'agradáveis e perceber que sua presença produz entusiasmo nas pessoas. Pode desejar '
                          'reconhecimento genuíno pela originalidade e pela capacidade de tornar a vida mais '
                          'interessante.',
     'necessidades_emocionais': 'Liberdade de expressão, estímulos criativos, convivência agradável, '
                                'reconhecimento e espaço para experimentar.',
     'caracteristicas': 'Sociabilidade, imaginação, versatilidade, entusiasmo, gosto pela beleza e facilidade '
                        'para comunicar ideias. Pode alternar períodos expansivos com momentos de '
                        'recolhimento.',
     'em_equilibrio': 'Usa criatividade, comunicação e humor para inspirar, ensinar e criar conexões. Consegue '
                      'transformar ideias em resultados quando mantém foco e continuidade.',
     'em_desequilibrio': 'Pode dispersar talentos, assumir compromissos demais, exagerar histórias ou usar '
                         'humor e sarcasmo para fugir de conversas desconfortáveis. Pode procurar distrações '
                         'ou gastos impulsivos para aliviar frustrações.',
     'situacoes': {'No trabalho': 'Pode se entusiasmar ao criar uma apresentação, campanha ou solução '
                                  'original, mas perder interesse na parte repetitiva da execução.',
                   'Em um relacionamento amoroso': 'Valoriza conversas, humor, espontaneidade e experiências '
                                                   'compartilhadas. Pode sentir falta de atenção quando suas '
                                                   'manifestações de afeto ou ideias não encontram resposta.',
                   'Na convivência familiar': 'Tende a propor passeios, brincadeiras ou celebrações. Pode '
                                              'tentar aliviar um clima pesado com humor antes de enfrentar o '
                                              'problema.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode fazer uma piada, mudar de assunto '
                                                                      'ou se fechar se sentir que sua '
                                                                      'expressão foi rejeitada. Em equilíbrio, '
                                                                      'usa a criatividade para dialogar sem '
                                                                      'desqualificar ninguém.',
                   'Diante de uma mudança inesperada': 'Pode enxergar a novidade como oportunidade de '
                                                       'experimentar algo diferente, embora precise de foco '
                                                       'para não abandonar o que já começou.',
                   'Na relação com dinheiro': 'Pode gostar de gastar com experiências, beleza, lazer ou '
                                              'projetos criativos. Precisa observar quando comprar vira uma '
                                              'maneira de compensar insatisfação.',
                   'Quando alguém precisa de ajuda': 'Pode animar a pessoa, ajudá-la a enxergar novas '
                                                     'possibilidades ou usar um talento criativo para tornar a '
                                                     'situação mais leve.'},
     'desenvolvimento': 'Cultivar concentração, persistência e paciência; concluir compromissos e permitir-se '
                        'lidar com emoções desagradáveis sem recorrer sempre à distração.',
     'frase': 'Quero expressar quem sou e tornar a vida mais alegre e interessante.'},
 4: {'titulo': 'Ordem, estabilidade e construção segura',
     'motivacao_central': 'Sua busca interior é criar uma vida sólida, organizada e confiável. Pode sentir '
                          'satisfação ao trabalhar por resultados concretos, cumprir compromissos e construir '
                          'uma segurança que não dependa de promessas vagas. Valoriza fatos, honestidade e '
                          'preparação.',
     'necessidades_emocionais': 'Previsibilidade, lealdade, estabilidade material, clareza nos combinados e '
                                'confiança no ambiente.',
     'caracteristicas': 'Praticidade, disciplina, persistência, atenção aos detalhes, senso de justiça e '
                        'preferência por métodos testados.',
     'em_equilibrio': 'Constrói passo a passo, assume responsabilidades e aceita esforços presentes em favor '
                      'de benefícios futuros. Oferece estabilidade sem precisar controlar tudo.',
     'em_desequilibrio': 'Pode tornar-se rígido, excessivamente cauteloso, resistente a mudanças ou '
                         'controlador. A preocupação com o futuro pode resultar em acúmulo, pessimismo ou '
                         'dificuldade de descansar.',
     'situacoes': {'No trabalho': 'Pode criar uma rotina, revisar detalhes e garantir que uma entrega seja '
                                  'concluída corretamente. Prefere critérios claros a instruções que mudam o '
                                  'tempo inteiro.',
                   'Em um relacionamento amoroso': 'Valoriza lealdade, previsibilidade e atitudes '
                                                   'consistentes. Pode demonstrar amor mais pelo cumprimento '
                                                   'de responsabilidades do que por gestos emocionais.',
                   'Na convivência familiar': 'Tende a organizar horários, despesas e tarefas da casa, '
                                              'buscando um ambiente estável. Pode se incomodar quando '
                                              'combinados são ignorados.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Costuma querer fatos concretos e '
                                                                      'explicações. Pode insistir no que '
                                                                      'considera correto, mesmo quando uma '
                                                                      'solução exige flexibilidade.',
                   'Diante de uma mudança inesperada': 'Pode sentir desconforto inicial, avaliar riscos e '
                                                       'reorganizar o plano antes de agir. Em equilíbrio, '
                                                       'adapta o método sem perder o objetivo.',
                   'Na relação com dinheiro': 'Pode preferir economizar, construir reservas e planejar '
                                              'compras. A segurança financeira pode ter mais importância do '
                                              'que a aparência de riqueza.',
                   'Quando alguém precisa de ajuda': 'Pode oferecer ajuda prática: organizar documentos, fazer '
                                                     'reparos, elaborar um orçamento ou estruturar um plano '
                                                     'para resolver o problema.'},
     'desenvolvimento': 'Aceitar que organização não elimina toda incerteza, flexibilizar regras quando '
                        'necessário e reservar espaço para descanso, afeto e objetivos que também beneficiem '
                        'outras pessoas.',
     'frase': 'Quero construir algo sólido em que eu e os outros possamos confiar.'},
 5: {'titulo': 'Liberdade pessoal, descoberta e experiência',
     'motivacao_central': 'Sua busca interior é poder experimentar, explorar alternativas e ampliar '
                          'horizontes. Pode sentir satisfação ao conhecer lugares, pessoas e ideias novas, '
                          'investigar possibilidades e encontrar soluções pouco convencionais. A liberdade de '
                          'escolha costuma ser mais importante que permanecer em uma situação previsível.',
     'necessidades_emocionais': 'Variedade, autonomia de movimento, estímulo intelectual e sensorial, '
                                'flexibilidade e espaço para descobrir.',
     'caracteristicas': 'Curiosidade, versatilidade, raciocínio rápido, adaptação e interesse por experiências '
                        'novas. Pode apreciar viagens, prazer sensorial e formas diferentes de expressão.',
     'em_equilibrio': 'Adapta-se, investiga, improvisa e encontra alternativas criativas. Aproveita novidades '
                      'sem abandonar automaticamente seus compromissos.',
     'em_desequilibrio': 'Pode romper vínculos impulsivamente, assumir riscos desnecessários, buscar estímulos '
                         'em excesso ou mudar de direção sempre que se sente limitado. Também pode insistir '
                         'demais em uma experiência que já perdeu o sentido.',
     'situacoes': {'No trabalho': 'Pode gostar de projetos variados, desafios novos e métodos flexíveis. Uma '
                                  'rotina repetitiva sem possibilidade de mudança tende a reduzir seu '
                                  'interesse.',
                   'Em um relacionamento amoroso': 'Valoriza intimidade sem sensação de aprisionamento. Pode '
                                                   'desejar experiências em conjunto e espaço individual, sem '
                                                   'que isso signifique ausência de compromisso.',
                   'Na convivência familiar': 'Tende a propor novas atividades e maneiras diferentes de '
                                              'resolver tarefas. Pode resistir a regras que considera '
                                              'desnecessariamente restritivas.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode questionar a regra, investigar os '
                                                                      'motivos ou buscar uma saída rápida. '
                                                                      'Quando frustrado, pode querer romper a '
                                                                      'conversa em vez de resolvê-la.',
                   'Diante de uma mudança inesperada': 'Pode adaptar-se rapidamente, testar alternativas e '
                                                       'aproveitar a ocasião para explorar algo novo. Precisa '
                                                       'avaliar riscos antes de agir.',
                   'Na relação com dinheiro': 'Pode priorizar viagens, experiências e oportunidades. Em '
                                              'desequilíbrio, a busca por novidade pode levar a gastos ou '
                                              'decisões precipitadas.',
                   'Quando alguém precisa de ajuda': 'Pode pesquisar alternativas que ninguém considerou, '
                                                     'conectar a pessoa a novas oportunidades ou ajudá-la a '
                                                     'sair de uma situação limitante.'},
     'desenvolvimento': 'Equilibrar liberdade com responsabilidade, desenvolver continuidade e reconhecer que '
                        'assumir compromissos por escolha própria também é uma forma de autonomia.',
     'frase': 'Quero ter liberdade para descobrir tudo o que a vida pode oferecer.'},
 6: {'titulo': 'Cuidado, família e pertencimento afetivo',
     'motivacao_central': 'Sua busca interior é construir vínculos acolhedores e um ambiente onde as pessoas '
                          'queridas estejam bem. Pode sentir satisfação ao cuidar, orientar, proteger e '
                          'contribuir para uma vida familiar ou comunitária harmoniosa, confortável e bonita. '
                          'Sentir-se necessário pode ter grande importância.',
     'necessidades_emocionais': 'Afeto, reciprocidade, união, sensação de utilidade, conforto e segurança das '
                                'pessoas próximas.',
     'caracteristicas': 'Responsabilidade, solidariedade, sensibilidade, conciliação, atenção ao lar e '
                        'disposição para assumir problemas alheios.',
     'em_equilibrio': 'Oferece cuidado, apoio e orientação sem retirar a autonomia de ninguém. Constrói '
                      'relações em que receber carinho é tão legítimo quanto oferecê-lo.',
     'em_desequilibrio': 'Pode assumir responsabilidades que não lhe pertencem, proteger demais, querer '
                         'corrigir a vida dos outros ou usar a dedicação como motivo para cobrar '
                         'reconhecimento. Pode ter dificuldade de pedir ajuda.',
     'situacoes': {'No trabalho': 'Pode se preocupar com o bem-estar da equipe, orientar colegas e assumir '
                                  'tarefas para que ninguém fique desamparado. Precisa evitar sobrecarga.',
                   'Em um relacionamento amoroso': 'Pode demonstrar amor por meio de cuidado, presença, '
                                                   'conforto e atenção às necessidades do parceiro. Pode '
                                                   'esperar reciprocidade e sentir-se rejeitado quando sua '
                                                   'dedicação passa despercebida.',
                   'Na convivência familiar': 'Tende a criar raízes, organizar momentos de união e ajudar '
                                              'parentes. Pode tentar evitar que os familiares enfrentem '
                                              'dificuldades que precisam aprender a resolver.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode tentar reparar o vínculo e '
                                                                      'recuperar a harmonia, mas levar a '
                                                                      'crítica para o lado pessoal se entender '
                                                                      'que seu cuidado não foi valorizado.',
                   'Diante de uma mudança inesperada': 'Tende a pensar primeiro nas consequências para as '
                                                       'pessoas queridas e em como manter a segurança e a '
                                                       'união durante a transição.',
                   'Na relação com dinheiro': 'Pode priorizar conforto do lar, necessidades da família e '
                                              'presentes. Precisa evitar comprometer os próprios recursos para '
                                              'solucionar todos os problemas alheios.',
                   'Quando alguém precisa de ajuda': 'Pode oferecer acolhimento, alimentação, companhia ou '
                                                     'apoio concreto. Em equilíbrio, pergunta o que a pessoa '
                                                     'deseja antes de assumir a solução.'},
     'desenvolvimento': 'Aprender a cuidar sem controlar, a estabelecer limites e a permitir que os outros '
                        'enfrentem suas próprias experiências. Seu valor não depende de ser indispensável.',
     'frase': 'Quero que as pessoas que amo estejam bem e tenham um lugar seguro para voltar.'},
 7: {'titulo': 'Conhecimento, profundidade e compreensão',
     'motivacao_central': 'Sua busca interior é compreender o sentido das coisas, desenvolver conhecimento '
                          'especializado e preservar espaço para a reflexão. Pode desejar investigar a '
                          'realidade por conta própria, alcançar excelência intelectual e explorar questões '
                          'filosóficas ou espirituais. A reserva não implica ausência de sentimentos.',
     'necessidades_emocionais': 'Privacidade, silêncio, liberdade de pensamento, profundidade nas conversas, '
                                'confiança e tempo para refletir.',
     'caracteristicas': 'Observação, análise, curiosidade investigativa, exigência, discrição, busca de '
                        'conhecimento e sensibilidade que nem sempre é demonstrada.',
     'em_equilibrio': 'Investiga com rigor, aprende, desenvolve especialização e forma opiniões próprias. '
                      'Consegue compartilhar descobertas e expressar sentimentos sem abrir mão da privacidade.',
     'em_desequilibrio': 'Pode se isolar, racionalizar emoções, desconfiar sem evidências, criticar com frieza '
                         'ou adiar decisões em busca de uma certeza perfeita. A busca por excelência pode '
                         'virar intolerância.',
     'situacoes': {'No trabalho': 'Pode preferir tarefas que exijam pesquisa, concentração e domínio técnico, '
                                  'buscando entender por que um método funciona antes de aceitá-lo.',
                   'Em um relacionamento amoroso': 'Valoriza confiança, respeito à privacidade e conexão '
                                                   'profunda. Pode precisar de momentos sozinho e ter '
                                                   'dificuldade de verbalizar emoções, o que pode ser '
                                                   'confundido com distanciamento.',
                   'Na convivência familiar': 'Pode gostar de participar de conversas significativas, mas '
                                              'precisar se retirar de ambientes barulhentos ou invasivos para '
                                              'recuperar tranquilidade.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode pedir evidências, refletir em '
                                                                      'silêncio ou analisar o que foi dito '
                                                                      'antes de responder. Em excesso, pode '
                                                                      'tratar a discussão apenas como um '
                                                                      'problema lógico.',
                   'Diante de uma mudança inesperada': 'Tende a investigar causas, possíveis consequências e '
                                                       'alternativas antes de decidir. Pode ficar paralisado '
                                                       'se tentar eliminar toda dúvida.',
                   'Na relação com dinheiro': 'Pode valorizar recursos que permitam estudar, viver com '
                                              'privacidade ou adquirir produtos de qualidade. Tende a querer '
                                              'compreender bem uma decisão antes de comprometer dinheiro.',
                   'Quando alguém precisa de ajuda': 'Pode estudar o problema, compartilhar conhecimento e '
                                                     'oferecer uma análise cuidadosa, ainda que não demonstre '
                                                     'apoio de maneira expansiva.'},
     'desenvolvimento': 'Equilibrar análise com ação, aceitar a existência de incertezas e comunicar '
                        'sentimentos sem precisar primeiro explicar tudo racionalmente.',
     'frase': 'Quero entender o que existe por trás das aparências.'},
 8: {'titulo': 'Poder de realização, influência e prosperidade',
     'motivacao_central': 'Sua busca interior é conquistar capacidade de decisão, influência e resultados '
                          'materiais relevantes. Pode desejar administrar recursos, construir prosperidade e '
                          'ser respeitado por sua eficiência. Poder pessoal, aqui, significa principalmente '
                          'capacidade de produzir resultados e influenciar decisões.',
     'necessidades_emocionais': 'Autonomia decisória, reconhecimento por resultados, segurança financeira, '
                                'respeito e possibilidade de crescer.',
     'caracteristicas': 'Ambição, visão estratégica, organização, determinação, capacidade de negociação e '
                        'interesse por resultados em escala.',
     'em_equilibrio': 'Administra recursos com prudência, lidera de maneira justa, transforma obstáculos em '
                      'oportunidades e busca prosperidade sem desrespeitar pessoas.',
     'em_desequilibrio': 'Pode confundir valor pessoal com status, controlar decisões alheias, encarar toda '
                         'divergência como disputa de poder ou criticar duramente. Pode alternar cautela '
                         'exagerada com preocupação excessiva por marcas e prestígio.',
     'situacoes': {'No trabalho': 'Pode desejar liderar operações, negociar recursos, aumentar resultados e '
                                  'assumir decisões importantes. Prefere delegar detalhes para concentrar-se '
                                  'na estratégia.',
                   'Em um relacionamento amoroso': 'Valoriza respeito, parceria e objetivos concretos. Pode '
                                                   'demonstrar afeto oferecendo estabilidade ou apoio '
                                                   'material, mas precisa evitar tratar o vínculo como uma '
                                                   'relação de autoridade.',
                   'Na convivência familiar': 'Tende a pensar em patrimônio, oportunidades e organização das '
                                              'responsabilidades. Pode querer decidir pelos outros por '
                                              'acreditar que conhece a solução mais eficiente.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode avaliar se a crítica compromete '
                                                                      'resultados ou autoridade. Em '
                                                                      'equilíbrio, negocia e transforma '
                                                                      'divergências em colaboração; em '
                                                                      'excesso, reage tentando dominar a '
                                                                      'situação.',
                   'Diante de uma mudança inesperada': 'Tende a avaliar perdas, ganhos e recursos disponíveis, '
                                                       'procurando reorganizar a estratégia sem comprometer '
                                                       'conquistas importantes.',
                   'Na relação com dinheiro': 'Pode buscar crescimento patrimonial e retorno sobre esforços, '
                                              'com interesse em planejamento e negócios. Precisa lembrar que '
                                              'dinheiro e prestígio não são medidas completas de valor '
                                              'pessoal.',
                   'Quando alguém precisa de ajuda': 'Pode mobilizar recursos, negociar condições ou conectar '
                                                     'a pessoa a oportunidades que lhe permitam recuperar '
                                                     'estabilidade.'},
     'desenvolvimento': 'Usar influência com justiça e diplomacia, valorizar pessoas além de sua produtividade '
                        'e distinguir ambição saudável de necessidade de controlar ou provar superioridade.',
     'frase': 'Quero ter recursos e influência para realizar grandes objetivos.'},
 9: {'titulo': 'Amor universal, compreensão e contribuição humana',
     'motivacao_central': 'Sua busca interior é compreender a humanidade e contribuir para um bem que '
                          'ultrapasse seus interesses pessoais. Pode desejar ensinar, aconselhar, defender '
                          'causas e aproximar pessoas de diferentes culturas. O chamado amor impessoal é uma '
                          'preocupação com o outro por sua condição humana, mesmo sem vínculo pessoal ou '
                          'expectativa de recompensa; não significa frieza nem ausência de afeto.',
     'necessidades_emocionais': 'Sentido de propósito, liberdade para servir a causas, conexão humana, '
                                'conhecimento amplo e coerência com seus valores.',
     'caracteristicas': 'Generosidade, visão abrangente, sensibilidade a injustiças, interesse cultural, '
                        'idealismo e disposição para perdoar e ensinar.',
     'em_equilibrio': 'Oferece ajuda sem exigir reconhecimento, considera perspectivas diversas, respeita '
                      'diferenças e une princípios a ações concretas.',
     'em_desequilibrio': 'Pode negligenciar a própria vida, assumir causas demais, dispersar ideias ou '
                         'sentir-se incompreendido quando suas intenções não são reconhecidas. Pode impor sua '
                         'visão moral, assumir postura de vítima ou acreditar que somente sua perspectiva é '
                         'válida.',
     'situacoes': {'No trabalho': 'Pode escolher um projeto por seu impacto social, mesmo quando outra opção '
                                  'oferece mais prestígio. Pode gostar de ensinar e compartilhar conhecimento, '
                                  'mas precisa concluir o que começa.',
                   'Em um relacionamento amoroso': 'Valoriza conexão humana e valores compartilhados. Pode se '
                                                   'dedicar tanto a causas ou a pessoas de fora do '
                                                   'relacionamento que o parceiro sinta falta de atenção '
                                                   'individual.',
                   'Na convivência familiar': 'Tende a ensinar solidariedade, compreensão e respeito às '
                                              'diferenças. Pode dedicar energia a problemas do mundo e '
                                              'esquecer necessidades próximas.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Pode buscar compreender as razões do '
                                                                      'outro e o contexto mais amplo. Em '
                                                                      'desequilíbrio, pode julgar a '
                                                                      'divergência como falta de consciência '
                                                                      'ou sentir-se injustiçado.',
                   'Diante de uma mudança inesperada': 'Pode tentar encontrar um sentido maior na mudança e '
                                                       'pensar em suas consequências para todos os envolvidos, '
                                                       'recuperando ânimo ao identificar uma possibilidade de '
                                                       'contribuição.',
                   'Na relação com dinheiro': 'Pode doar recursos, apoiar causas ou escolher atividades '
                                              'coerentes com seus valores. Precisa equilibrar generosidade com '
                                              'as próprias necessidades e responsabilidades.',
                   'Quando alguém precisa de ajuda': 'Pode ajudar um desconhecido sem esperar nada em troca, '
                                                     'orientar uma pessoa em dificuldade ou envolver-se em uma '
                                                     'causa que alcance muitas pessoas.'},
     'desenvolvimento': 'Praticar a generosidade com limites, concluir projetos, aceitar perspectivas '
                        'diferentes e lembrar que cuidar de si e de seus vínculos próximos também é contribuir '
                        'para o mundo.',
     'frase': 'Quero que minha existência contribua para tornar a vida das pessoas melhor.'},
 11: {'titulo': 'Inspiração, visão e evolução interior',
      'motivacao_central': 'Sua busca interior é compreender dimensões mais profundas da existência, '
                           'desenvolver seu potencial e inspirar mudanças a partir de uma visão de mundo '
                           'melhor. Pode valorizar significado, qualidade, criatividade, intuição e '
                           'reconhecimento por suas ideias. Na tradição do material, essa busca tem uma '
                           'dimensão espiritual.',
      'necessidades_emocionais': 'Sentido superior para o que faz, espaço para criar e refletir, '
                                 'reconhecimento intelectual ou espiritual, harmonia e respeito à '
                                 'sensibilidade.',
      'caracteristicas': 'Idealismo, imaginação, percepção intuitiva, sensibilidade, coragem, persuasão e '
                         'capacidade de inspirar ou aproximar grupos diferentes.',
      'em_equilibrio': 'Compartilha ideias inspiradoras, acolhe perspectivas diversas e transforma inspiração '
                       'em atitudes coerentes. Consegue conciliar sua percepção intuitiva com reflexão e '
                       'fatos.',
      'em_desequilibrio': 'Pode sentir-se profundamente atingido por críticas, perder direção, afastar-se das '
                          'necessidades práticas ou insistir que suas ideias são superiores. Pode alternar '
                          'grande entusiasmo com inquietação e frustração quando a realidade não corresponde '
                          'ao ideal.',
      'situacoes': {'No trabalho': 'Pode se entusiasmar ao propor uma visão inovadora, criar algo '
                                   'significativo ou inspirar a equipe. Precisa traduzir a ideia em tarefas '
                                   'realizáveis.',
                    'Em um relacionamento amoroso': 'Valoriza conexão profunda, admiração e afinidade de '
                                                    'valores. Pode idealizar o parceiro ou esperar que ele '
                                                    'compreenda sentimentos que não foram comunicados.',
                    'Na convivência familiar': 'Tende a compartilhar reflexões e incentivar o desenvolvimento '
                                               'das pessoas próximas. Pode se frustrar quando familiares não '
                                               'acompanham seus ideais.',
                    'Ao receber uma crítica ou enfrentar um conflito': 'Pode perceber a crítica como rejeição '
                                                                       'de uma ideia muito importante para si. '
                                                                       'Em equilíbrio, distingue sua '
                                                                       'identidade da proposta criticada e '
                                                                       'considera outras perspectivas.',
                    'Diante de uma mudança inesperada': 'Pode imaginar possibilidades futuras e interpretar o '
                                                        'acontecimento à luz de seus valores. Precisa '
                                                        'confrontar essas impressões com informações e ações '
                                                        'concretas.',
                    'Na relação com dinheiro': 'Pode investir em aprendizado, criação e projetos com '
                                               'propósito. Pode perder interesse em administrar detalhes '
                                               'financeiros se considerar o ideal mais urgente.',
                    'Quando alguém precisa de ajuda': 'Pode oferecer uma nova perspectiva, inspiração ou '
                                                      'orientação que ajude a pessoa a recuperar esperança, '
                                                      'sem presumir saber melhor que ela o que precisa.'},
      'desenvolvimento': 'Unir inspiração e execução, escutar outras opiniões, cuidar das necessidades '
                         'materiais e tratar intuições como impressões a examinar, não como certezas.',
      'frase': 'Quero compreender algo maior e inspirar outras pessoas a enxergar novas possibilidades.'},
 22: {'titulo': 'Construção de grandes realizações e benefício coletivo',
      'motivacao_central': 'Sua busca interior é transformar ideais em realizações concretas, organizadas e '
                           'duradouras, com impacto que possa ultrapassar sua vida pessoal. O material chama '
                           'esse perfil de mestre construtor: não se trata necessariamente de construir '
                           'edifícios, mas de criar instituições, projetos, sistemas ou soluções capazes de '
                           'beneficiar muitas pessoas.',
      'necessidades_emocionais': 'Propósito de longo prazo, capacidade de realizar, cooperação, autonomia para '
                                 'organizar, impacto concreto e segurança coletiva.',
      'caracteristicas': 'Visão ampla, capacidade administrativa, praticidade, persistência, idealismo, '
                         'diplomacia e interesse por projetos de grande alcance.',
      'em_equilibrio': 'Combina planejamento e propósito, organiza equipes, usa recursos de forma ética e '
                       'transforma ideias em soluções sustentáveis. Respeita sentimentos e necessidades '
                       'individuais durante a construção.',
      'em_desequilibrio': 'Pode querer controlar projetos e pessoas, tornar-se severo, sobrecarregar-se ou '
                          'medir tudo pelo impacto esperado. A ambição pode virar exploração ou busca de poder '
                          'sem ética; a atenção ao coletivo pode fazê-lo esquecer o próprio afeto e descanso.',
      'situacoes': {'No trabalho': 'Pode desejar estruturar uma operação que continue funcionando mesmo sem '
                                   'sua presença, definindo processos, equipes e indicadores para alcançar um '
                                   'objetivo de longo prazo.',
                    'Em um relacionamento amoroso': 'Valoriza parceria e construção de um futuro '
                                                    'compartilhado. Pode dedicar tanta energia a grandes '
                                                    'projetos que falte disponibilidade emocional para o '
                                                    'parceiro.',
                    'Na convivência familiar': 'Tende a planejar a segurança e as oportunidades futuras da '
                                               'família. Pode estabelecer regras excessivas ou esquecer que '
                                               'nem tudo precisa ser organizado como um projeto.',
                    'Ao receber uma crítica ou enfrentar um conflito': 'Pode avaliar como a divergência afeta '
                                                                       'a missão e a execução. Em equilíbrio, '
                                                                       'integra contribuições úteis; em '
                                                                       'excesso, pode pressionar os envolvidos '
                                                                       'a seguir sua visão.',
                    'Diante de uma mudança inesperada': 'Tende a reorganizar recursos, processos e '
                                                        'responsabilidades para preservar o objetivo maior, '
                                                        'considerando efeitos de longo prazo.',
                    'Na relação com dinheiro': 'Pode enxergar dinheiro como recurso para viabilizar projetos, '
                                               'criar estrutura e ampliar impacto. Precisa equilibrar '
                                               'expansão, prudência e responsabilidade ética.',
                    'Quando alguém precisa de ajuda': 'Pode ir além de uma ajuda pontual e organizar um '
                                                      'serviço, rede de apoio ou sistema que resolva a causa '
                                                      'do problema para outras pessoas também.'},
      'desenvolvimento': 'Equilibrar grandes ambições com humildade, ética, afeto e autocuidado. Delegar, '
                         'ouvir e medir o benefício real das soluções, sem sacrificar pessoas em nome da '
                         'missão.',
      'frase': 'Quero transformar grandes ideias em algo concreto que continue beneficiando pessoas.'}}

def exibir_interpretacao(numero):
    perfil = INTERPRETACOES[numero]
    print(f"\n=== MOTIVAÇÃO {numero} — {perfil['titulo'].upper()} ===")
    campos = [
        ('Motivação central', 'motivacao_central'),
        ('Necessidades emocionais', 'necessidades_emocionais'),
        ('Características predominantes', 'caracteristicas'),
        ('Em equilíbrio', 'em_equilibrio'),
        ('Em desequilíbrio', 'em_desequilibrio'),
    ]
    for titulo, chave in campos:
        print(f"\n{titulo}:\n{perfil[chave]}")
    print("\n--- COMPORTAMENTO COTIDIANO ---")
    for situacao, exemplo in perfil['situacoes'].items():
        print(f"\n{situacao}:\n{exemplo}")
    print(f"\nDesenvolvimento pessoal:\n{perfil['desenvolvimento']}")
    print(f"\nFrase de identificação:\n{perfil['frase']}")
    print("\nNota: leitura simbólica, não uma avaliação psicológica ou previsão de comportamento.")


def reduzir(numero, preservar_mestres=True):
    while numero > 9 and (not preservar_mestres or numero not in (11, 22)):
        numero = sum(int(digito) for digito in str(numero))
    return numero


def categorizar(caractere):
    if caractere in SINAIS:
        return 'sinal', SINAIS[caractere]

    # Ç tem valor próprio; não deve ser tratado como C.
    if caractere == 'Ç':
        return 'consoante', TABELA['Ç']

    partes = unicodedata.normalize('NFD', caractere)
    base = partes[0]
    if base not in TABELA:
        return 'não mapeado', None

    valor = TABELA[base]
    for acento in partes[1:]:
        if acento == '\u0301':      # agudo
            valor += 2
        elif acento == '\u0302':    # circunflexo
            valor += 7
        elif acento == '\u0303':    # til
            valor += 3
        elif acento in ('\u0308', '\u0300'):  # trema e grave
            valor *= 2
        else:
            return 'não mapeado', None

    categoria = 'vogal' if base in VOGAIS else 'consoante'
    return categoria, valor



# Perfis de Impressão — adaptação do PDF, páginas 1 a 6.
INTERPRETACOES_IMPRESSAO = {1: {'titulo': 'Independência, determinação e liderança',
     'imagem_externa': 'Você pode transmitir a imagem de alguém que sabe o que quer, toma iniciativas e não '
                       'espera que os outros decidam por você. Sua comunicação direta pode fazer com que as '
                       'pessoas esperem que assuma a liderança, mesmo quando essa não é sua intenção.',
     'caracteristicas': 'Postura firme, objetividade, autoconfiança, energia, originalidade e insistência.',
     'em_equilibrio': 'Passa segurança e iniciativa. É visto como alguém capaz de defender suas ideias, '
                      'assumir responsabilidades e conduzir situações difíceis.',
     'em_desequilibrio': 'Pode parecer autoritário, impaciente, centrado em si ou pouco aberto a opiniões. '
                         'Uma fala objetiva pode ser interpretada como agressividade, mesmo sem intenção de '
                         'ofender.',
     'estilo': 'O material associa este número a um visual marcante, original ou arrojado, capaz de destacar '
               'a individualidade.',
     'situacoes': {'No trabalho': 'Em uma reunião sem direção definida, ao sugerir um caminho e distribuir '
                                  'tarefas, pode ser visto como líder natural; se não consultar ninguém, '
                                  'como dominador.',
                   'Em um relacionamento amoroso': 'Ao escolher o programa do casal ou iniciar uma conversa '
                                                   'difícil, pode transmitir segurança e independência, mas '
                                                   'também a impressão de querer decidir por ambos.',
                   'Na convivência familiar': 'Ao assumir a resolução de um problema doméstico, pode parecer '
                                              'a pessoa que comanda a família, mesmo que esteja cansada de '
                                              'tomar decisões.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao defender suas intenções '
                                                                      'imediatamente e com firmeza, pode '
                                                                      'parecer seguro ou pouco receptivo à '
                                                                      'crítica.',
                   'Diante de uma mudança inesperada': 'Ao propor um novo caminho sem esperar instruções, '
                                                       'transmite iniciativa e coragem; alguns podem '
                                                       'interpretar a rapidez como imposição.',
                   'Na relação com dinheiro': 'Ao negociar com firmeza ou defender suas escolhas '
                                              'financeiras, pode parecer autossuficiente. Isso não revela '
                                              'sua real situação econômica.',
                   'Quando alguém precisa de ajuda': 'Ao tomar a iniciativa para resolver um problema de '
                                                     'alguém, pode transmitir competência e proteção, mas '
                                                     'também parecer que está assumindo o controle.'},
     'desenvolvimento': 'Demonstrar abertura para ouvir, compartilhar decisões e comunicar limites sem '
                        'transformar firmeza em imposição.',
     'frase': 'Essa pessoa parece capaz de assumir a direção.'},
 2: {'titulo': 'Gentileza, sensibilidade e cooperação',
     'imagem_externa': 'Você pode parecer uma pessoa acessível, discreta e atenta ao que os outros sentem. '
                       'Sua calma facilita a aproximação, embora esperar a opinião alheia possa ser '
                       'confundido com falta de iniciativa ou dependência.',
     'caracteristicas': 'Cordialidade, paciência, discrição, escuta e diplomacia.',
     'em_equilibrio': 'Transmite confiança, tranquilidade e disposição para cooperar. Pode ser visto como '
                      'alguém que consegue aproximar pessoas com interesses diferentes.',
     'em_desequilibrio': 'Pode parecer indeciso, excessivamente concessivo ou vulnerável a pressões. Ser '
                         'gentil não significa concordar com tudo nem ser incapaz de decidir.',
     'estilo': 'O texto associa o 2 a uma apresentação discreta, simples e de bom gosto, sem necessidade de '
               'chamar atenção.',
     'situacoes': {'No trabalho': 'Em uma reunião, ao ouvir todos antes de falar e propor um acordo, pode '
                                  'ser visto como colaborativo; se nunca apresentar sua posição, como '
                                  'indeciso.',
                   'Em um relacionamento amoroso': 'Ao perguntar o que o parceiro prefere e negociar os '
                                                   'planos, transmite consideração. Ceder sempre pode fazer '
                                                   'parecer que não tem vontades próprias.',
                   'Na convivência familiar': 'Ao tentar acalmar uma discussão familiar, pode ser percebido '
                                              'como conciliador, mesmo que tenha uma opinião firme sobre o '
                                              'assunto.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao responder com delicadeza e evitar '
                                                                      'elevar o tom, pode transmitir '
                                                                      'maturidade ou parecer que não sabe se '
                                                                      'defender.',
                   'Diante de uma mudança inesperada': 'Ao consultar as pessoas envolvidas antes de agir, '
                                                       'transmite cautela e cooperação, embora possa parecer '
                                                       'hesitante.',
                   'Na relação com dinheiro': 'Ao discutir despesas em conjunto e procurar um acordo, pode '
                                              'transmitir equilíbrio. Isso não permite concluir quanto '
                                              'possui ou como administra suas finanças.',
                   'Quando alguém precisa de ajuda': 'Ao escutar alguém sem interromper e oferecer '
                                                     'companhia, pode ser visto como uma pessoa em quem se '
                                                     'pode confiar.'},
     'desenvolvimento': 'Expressar preferências e discordâncias claramente, mantendo a gentileza sem '
                        'aparentar disponibilidade ilimitada.',
     'frase': 'Essa pessoa parece fácil de conversar e de conviver.'},
 3: {'titulo': 'Expressividade, charme e criatividade',
     'imagem_externa': 'Você pode causar uma impressão alegre, comunicativa e espontânea. Sua maneira de '
                       'apresentar ideias e demonstrar sentimentos pode atrair atenção, ainda que '
                       'internamente esteja enfrentando preocupações que não aparecem no primeiro contato.',
     'caracteristicas': 'Entusiasmo, expressão artística, humor, persuasão, sociabilidade e sensibilidade ao '
                        'reconhecimento.',
     'em_equilibrio': 'Inspira, comunica ideias com facilidade e torna o ambiente mais agradável. Pode ser '
                      'visto como talentoso e envolvente.',
     'em_desequilibrio': 'A leveza pode ser confundida com imaturidade ou falta de compromisso. A '
                         'intensidade emocional e a necessidade de atenção podem passar a impressão de '
                         'exagero ou vaidade.',
     'estilo': 'O PDF associa o 3 à criatividade no vestir, ao interesse estético e a um visual expressivo; '
               'também menciona a possibilidade de descuido quando há frustração.',
     'situacoes': {'No trabalho': 'Ao apresentar uma ideia com exemplos, entusiasmo e humor, pode ser visto '
                                  'como criativo e persuasivo. Se faltar preparação, pode parecer '
                                  'superficial.',
                   'Em um relacionamento amoroso': 'Ao expressar afeto abertamente e propor experiências '
                                                   'divertidas, transmite espontaneidade. O parceiro pode '
                                                   'interpretar mudanças de humor como inconstância.',
                   'Na convivência familiar': 'Ao animar uma reunião de família com histórias ou '
                                              'brincadeiras, pode ser visto como quem dá vida ao ambiente, '
                                              'mesmo tendo problemas pessoais.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao reagir de forma expressiva ou '
                                                                      'tentar aliviar a tensão com uma '
                                                                      'piada, pode parecer comunicativo ou '
                                                                      'pouco disposto a encarar a seriedade '
                                                                      'do assunto.',
                   'Diante de uma mudança inesperada': 'Ao apresentar uma possibilidade interessante diante '
                                                       'de um imprevisto, pode transmitir entusiasmo, ainda '
                                                       'que não tenha definido todos os passos.',
                   'Na relação com dinheiro': 'Ao valorizar beleza, lazer ou apresentação pessoal, pode '
                                              'passar uma imagem de gosto estético; não significa '
                                              'necessariamente gastar demais.',
                   'Quando alguém precisa de ajuda': 'Ao usar palavras de incentivo ou fazer alguém rir em '
                                                     'um dia difícil, transmite acolhimento por meio da '
                                                     'expressão e da alegria.'},
     'desenvolvimento': 'Combinar espontaneidade com consistência, ouvir sem monopolizar a conversa e '
                        'mostrar que leveza não exclui responsabilidade.',
     'frase': 'Essa pessoa parece tornar o ambiente mais vivo.'},
 4: {'titulo': 'Estabilidade, disciplina e confiabilidade',
     'imagem_externa': 'Você pode transmitir solidez, responsabilidade e capacidade de trabalhar com método. '
                       'Os outros podem esperar que cumpra combinados, enfrente dificuldades com '
                       'persistência e entregue resultados concretos.',
     'caracteristicas': 'Praticidade, franqueza, organização, atenção aos detalhes, perseverança e respeito '
                        'a compromissos.',
     'em_equilibrio': 'Passa a imagem de alguém confiável, honesto e consistente, em quem se pode contar '
                      'quando há trabalho difícil a fazer.',
     'em_desequilibrio': 'Pode parecer rígido, excessivamente convencional ou difícil de compreender quando '
                         'insiste em regras e critérios que os outros não compartilham.',
     'estilo': 'O material associa o 4 ao estilo clássico, resistente, funcional e bem cuidado, priorizando '
               'qualidade e praticidade.',
     'situacoes': {'No trabalho': 'Ao organizar as etapas de uma tarefa e entregar no prazo, transmite '
                                  'confiabilidade. Revisões excessivas podem fazer parecer inflexível.',
                   'Em um relacionamento amoroso': 'Ao cumprir promessas e demonstrar cuidado por atitudes '
                                                   'concretas, pode passar segurança; pouca demonstração '
                                                   'verbal pode ser confundida com frieza.',
                   'Na convivência familiar': 'Ao organizar horários e dividir tarefas da casa, pode ser '
                                              'visto como responsável pela estabilidade familiar ou como '
                                              'exigente demais.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao pedir fatos e defender o '
                                                                      'combinado, pode transmitir '
                                                                      'honestidade e firmeza, mas também '
                                                                      'parecer pouco aberto a exceções.',
                   'Diante de uma mudança inesperada': 'Ao reorganizar uma agenda após um imprevisto, pode '
                                                       'transmitir resistência e método; se insistir no '
                                                       'plano antigo, parecer rígido.',
                   'Na relação com dinheiro': 'Ao comparar qualidade e utilidade antes de comprar, transmite '
                                              'prudência e praticidade, sem que isso prove estabilidade '
                                              'financeira.',
                   'Quando alguém precisa de ajuda': 'Ao oferecer ajuda com documentos, reparos ou tarefas, '
                                                     'pode parecer alguém em quem se pode contar para '
                                                     'resolver problemas concretos.'},
     'desenvolvimento': 'Mostrar flexibilidade quando as circunstâncias mudam e comunicar afeto e '
                        'compreensão, além de cumprir responsabilidades.',
     'frase': 'Essa pessoa parece confiável e mantém os pés no chão.'},
 5: {'titulo': 'Versatilidade, movimento e originalidade',
     'imagem_externa': 'Você pode ser percebido como alguém curioso, inquieto e aberto a novidades, que '
                       'prefere testar caminhos diferentes. A capacidade de mudar rapidamente de abordagem '
                       'pode transmitir entusiasmo e inovação, mas também imprevisibilidade.',
     'caracteristicas': 'Adaptabilidade, magnetismo social (facilidade de despertar interesse), energia, '
                        'iniciativa, comunicação e gosto por experiências novas.',
     'em_equilibrio': 'Transmite versatilidade e capacidade de encontrar soluções diferentes, envolver '
                      'pessoas e dar impulso a mudanças.',
     'em_desequilibrio': 'Pode parecer rebelde, agitado, inconstante ou excessivamente voltado à novidade. '
                         'Discordar de convenções não significa ser incapaz de assumir compromissos.',
     'estilo': 'O texto associa o 5 a roupas atuais, cores vivas e escolhas originais, transmitindo '
               'movimento e juventude de espírito.',
     'situacoes': {'No trabalho': 'Ao sugerir uma ferramenta nova em vez de repetir o processo habitual, '
                                  'pode parecer inovador; se mudar o método a todo momento, pode parecer '
                                  'difícil de acompanhar.',
                   'Em um relacionamento amoroso': 'Ao propor passeios diferentes e preservar seu espaço '
                                                   'individual, transmite energia e independência; mudanças '
                                                   'frequentes de planos podem ser interpretadas como '
                                                   'instabilidade.',
                   'Na convivência familiar': 'Ao sugerir atividades fora da rotina, pode ser visto como '
                                              'divertido ou como alguém que desafia os hábitos familiares.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao questionar uma regra ou propor '
                                                                      'outra saída, transmite inventividade, '
                                                                      'mas pode parecer que resiste a '
                                                                      'qualquer orientação.',
                   'Diante de uma mudança inesperada': 'Ao improvisar um novo plano quando algo dá errado, '
                                                       'pode ser percebido como adaptável e corajoso.',
                   'Na relação com dinheiro': 'Ao demonstrar interesse por viagens, novidades ou '
                                              'experiências, pode parecer aventureiro; não se pode inferir '
                                              'seus gastos reais.',
                   'Quando alguém precisa de ajuda': 'Ao apresentar alternativas, contatos ou caminhos que '
                                                     'ninguém havia considerado, pode transmitir entusiasmo '
                                                     'e capacidade de abrir possibilidades.'},
     'desenvolvimento': 'Mostrar continuidade, cumprir acordos e explicar por que propõe mudanças para que a '
                        'versatilidade seja percebida como capacidade, não falta de compromisso.',
     'frase': 'Essa pessoa parece sempre descobrir um caminho diferente.'},
 6: {'titulo': 'Acolhimento, cuidado e orientação',
     'imagem_externa': 'Você pode transmitir uma presença afetuosa, protetora e receptiva. As pessoas podem '
                       'procurar você para pedir conselhos ou sentir-se confortáveis em compartilhar '
                       'problemas, mesmo quando você não está disponível para cuidar delas.',
     'caracteristicas': 'Convivência agradável, empatia, capacidade de orientar, lealdade e atenção à '
                        'harmonia.',
     'em_equilibrio': 'Passa confiança e conforto. É visto como alguém que compreende diferentes '
                      'perspectivas, ensina e oferece apoio com consideração.',
     'em_desequilibrio': 'Pode parecer excessivamente envolvido na vida alheia, controlador ou paternalista '
                         '(quando trata outra pessoa como se não pudesse decidir por si). A disponibilidade '
                         'aparente pode gerar expectativas excessivas.',
     'estilo': 'O documento associa o 6 a roupas confortáveis, tecidos agradáveis e combinações harmoniosas, '
               'com cuidado estético.',
     'situacoes': {'No trabalho': 'Ao orientar um colega novo e perguntar se precisa de ajuda, pode ser '
                                  'visto como referência de apoio ou como quem quer supervisionar tudo.',
                   'Em um relacionamento amoroso': 'Ao cuidar de detalhes que tornam o dia do parceiro mais '
                                                   'confortável, transmite carinho; conselhos constantes '
                                                   'podem parecer controle.',
                   'Na convivência familiar': 'Ao reunir familiares ou se oferecer para cuidar de alguém, '
                                              'pode ser visto como ponto de apoio da casa, mesmo quando '
                                              'também precisa de descanso.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao tentar conciliar e orientar as '
                                                                      'partes, transmite cuidado. Se '
                                                                      'insistir em dizer o que todos devem '
                                                                      'fazer, pode parecer autoritário.',
                   'Diante de uma mudança inesperada': 'Ao perguntar como o imprevisto afetou as pessoas '
                                                       'envolvidas e oferecer suporte, transmite proteção e '
                                                       'preocupação.',
                   'Na relação com dinheiro': 'Ao priorizar conforto, bem-estar ou presentes para pessoas '
                                              'queridas, pode transmitir generosidade, sem revelar sua '
                                              'situação financeira.',
                   'Quando alguém precisa de ajuda': 'Ao acolher um desabafo e oferecer orientação, pode ser '
                                                     'visto como alguém seguro para pedir ajuda; isso não '
                                                     'obriga a assumir o problema.'},
     'desenvolvimento': 'Perguntar antes de orientar, respeitar a autonomia de quem recebe ajuda e comunicar '
                        'a própria disponibilidade.',
     'frase': 'Essa pessoa parece alguém com quem posso contar para me acolher.'},
 7: {'titulo': 'Reserva, profundidade e especialização',
     'imagem_externa': 'Você pode parecer observador, seletivo e intelectualmente exigente. A preferência '
                       'por analisar antes de falar ou por permanecer um tempo sozinho pode despertar '
                       'respeito e curiosidade, mas também dificultar a aproximação.',
     'caracteristicas': 'Discrição, pensamento investigativo, serenidade, sinceridade, refinamento e '
                        'exigência.',
     'em_equilibrio': 'Transmite profundidade, competência especializada e reflexão. Pode ser visto como '
                      'alguém que oferece contribuições bem fundamentadas quando decide participar.',
     'em_desequilibrio': 'Pode parecer distante, inacessível, misterioso ou superior. A expressão torre de '
                         'marfim descreve aqui a impressão de alguém isolado em seu universo intelectual, '
                         'não necessariamente arrogante.',
     'estilo': 'O PDF associa o 7 a uma apresentação bem cuidada e discreta, com preferência simbólica por '
               'cores clássicas e sobriedade.',
     'situacoes': {'No trabalho': 'Ao observar uma reunião e falar apenas após analisar os dados, pode '
                                  'parecer especialista ou pouco participativo, dependendo de como comunica '
                                  'seu raciocínio.',
                   'Em um relacionamento amoroso': 'Ao levar tempo para demonstrar interesse e compartilhar '
                                                   'sentimentos, pode transmitir seletividade e seriedade; o '
                                                   'parceiro pode interpretar a reserva como desinteresse.',
                   'Na convivência familiar': 'Ao buscar silêncio depois de um encontro familiar, pode '
                                              'parecer distante, embora apenas deseje privacidade.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao pedir evidências e refletir antes '
                                                                      'de responder, transmite pensamento '
                                                                      'crítico. Um tom muito exigente pode '
                                                                      'soar frio ou superior.',
                   'Diante de uma mudança inesperada': 'Ao investigar o que causou um imprevisto antes de '
                                                       'decidir, pode parecer ponderado ou lento para agir.',
                   'Na relação com dinheiro': 'Ao avaliar uma compra pela qualidade e utilidade, pode passar '
                                              'uma imagem criteriosa; isso não revela seus recursos reais.',
                   'Quando alguém precisa de ajuda': 'Ao estudar o problema e compartilhar uma explicação '
                                                     'precisa, pode transmitir competência, mesmo que '
                                                     'ofereça pouco conforto verbal.'},
     'desenvolvimento': 'Explicar a necessidade de privacidade, compartilhar o raciocínio e mostrar abertura '
                        'afetiva sem abandonar a profundidade.',
     'frase': 'Essa pessoa parece saber mais do que demonstra.'},
 8: {'titulo': 'Autoridade, competência e imponência',
     'imagem_externa': 'Você pode passar uma imagem de força, controle e capacidade de administrar recursos '
                       'ou situações complexas. Os outros podem atribuir a você influência e prosperidade '
                       'mesmo quando está passando por dificuldades pessoais ou financeiras.',
     'caracteristicas': 'Postura executiva, objetividade, segurança, capacidade de decisão, organização e '
                        'influência.',
     'em_equilibrio': 'Transmite autoridade tranquila, competência e responsabilidade. Pode ser visto como '
                      'alguém capaz de negociar, liderar e colocar uma operação em ordem.',
     'em_desequilibrio': 'Pode parecer dominante, calculista, intimidante ou preocupado demais com status. A '
                         'postura controlada não prova frieza emocional, riqueza ou competência real.',
     'estilo': 'O material associa o 8 a uma apresentação de qualidade, bem-acabada e profissional; em '
               'excesso, a busca por impressionar pode parecer ostentação.',
     'situacoes': {'No trabalho': 'Ao estruturar metas, recursos e responsabilidades, pode ser visto como '
                                  'alguém com autoridade executiva; decidir tudo sozinho pode transmitir '
                                  'controle excessivo.',
                   'Em um relacionamento amoroso': 'Ao propor objetivos concretos para o casal e assumir '
                                                   'responsabilidades, pode passar segurança e generosidade. '
                                                   'Uma postura muito dominante pode intimidar.',
                   'Na convivência familiar': 'Ao organizar despesas ou negociar uma decisão familiar, pode '
                                              'parecer uma figura de autoridade, mesmo que tenha dúvidas '
                                              'internas.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao manter um tom firme e defender uma '
                                                                      'decisão com argumentos, pode '
                                                                      'transmitir autocontrole; reagir mal a '
                                                                      'questionamentos pode parecer orgulho '
                                                                      'ferido.',
                   'Diante de uma mudança inesperada': 'Ao reorganizar recursos e estabelecer prioridades '
                                                       'durante um problema, pode transmitir capacidade de '
                                                       'comando.',
                   'Na relação com dinheiro': 'Ao apresentar-se com segurança em uma negociação ou usar '
                                              'itens de boa qualidade, pode parecer financeiramente '
                                              'bem-sucedido, sem que isso comprove riqueza.',
                   'Quando alguém precisa de ajuda': 'Ao mobilizar contatos, recursos ou organizar uma '
                                                     'solução, pode transmitir influência e generosidade; '
                                                     'convém não transformar ajuda em controle.'},
     'desenvolvimento': 'Exercer autoridade com escuta, transparência e respeito, demonstrando que segurança '
                        'também inclui reconhecer limites e pedir ajuda.',
     'frase': 'Essa pessoa parece capaz de administrar situações importantes.'},
 9: {'titulo': 'Compaixão, compreensão e presença humanitária',
     'imagem_externa': 'Você pode transmitir uma imagem de generosidade, compreensão e interesse pelo '
                       'bem-estar coletivo. O amor impessoal, neste contexto, é parecer capaz de se importar '
                       'com pessoas sem exigir proximidade ou retorno; não significa indiferença afetiva.',
     'caracteristicas': 'Cordialidade, tolerância, solidariedade, visão abrangente, presença marcante e '
                        'capacidade de aconselhar.',
     'em_equilibrio': 'Transmite acolhimento sem discriminação, ponderação e disposição para contribuir. '
                      'Pode inspirar confiança em pessoas de diferentes origens.',
     'em_desequilibrio': 'Pode parecer idealista, preocupado com muitos problemas mas pouco disposto a agir, '
                         'ou disponível para todos enquanto dá pouca atenção a necessidades próximas. A '
                         'imagem de bondade não garante ações concretas.',
     'estilo': 'O texto associa o 9 a um visual artístico, expressivo e confortável, que pode chamar atenção '
               'sem depender de ostentação.',
     'situacoes': {'No trabalho': 'Ao considerar o impacto de uma decisão sobre pessoas de vários setores, '
                                  'pode parecer compreensivo e orientado ao bem comum. Sem ações concretas, '
                                  'pode parecer apenas idealista.',
                   'Em um relacionamento amoroso': 'Ao demonstrar compreensão e interesse pelos valores do '
                                                   'parceiro, transmite afeto e abertura. Dedicação a causas '
                                                   'externas pode ser percebida como pouca atenção '
                                                   'individual.',
                   'Na convivência familiar': 'Ao defender inclusão e acolhimento de pessoas diferentes, '
                                              'pode ser visto como generoso; familiares podem sentir falta '
                                              'de atenção se os problemas externos ocuparem todo o espaço.',
                   'Ao receber uma crítica ou enfrentar um conflito': 'Ao ouvir as razões de cada lado e '
                                                                      'procurar perdoar, pode transmitir '
                                                                      'tolerância. Defender um ideal com '
                                                                      'intensidade pode parecer '
                                                                      'inflexibilidade.',
                   'Diante de uma mudança inesperada': 'Ao considerar quem será afetado por uma mudança, '
                                                       'transmite visão ampla e preocupação coletiva, embora '
                                                       'possa parecer pouco prático se não agir.',
                   'Na relação com dinheiro': 'Ao apoiar uma causa ou demonstrar disposição para '
                                              'compartilhar recursos, pode passar uma imagem solidária; isso '
                                              'não comprova patrimônio nem capacidade de doar.',
                   'Quando alguém precisa de ajuda': 'Ao acolher um desconhecido sem exigir retorno, pode '
                                                     'transmitir o amor universal descrito no material: '
                                                     'preocupação com a pessoa por sua condição humana.'},
     'desenvolvimento': 'Aliar compaixão a ações verificáveis, manter limites e dedicar atenção também aos '
                        'vínculos próximos.',
     'frase': 'Essa pessoa parece se importar com o bem-estar dos outros.'}}


# Perfis de Expressão — adaptação do PDF, páginas 2 a 11.
# Os exemplos são ilustrações novas, não previsões nem testes de aptidão.
SITUACOES_EXPRESSAO = (
    'No trabalho', 'Em um relacionamento amoroso', 'Na convivência familiar',
    'Ao receber uma crítica ou enfrentar um conflito', 'Diante de uma mudança inesperada',
    'Na relação com dinheiro', 'Quando alguém precisa de ajuda'
)


def perfil_expressao(titulo, central, talentos, caracteristicas, equilibrio,
                     desequilibrio, areas, exemplos, desenvolvimento, frase):
    return dict(titulo=titulo, expressao_central=central, talentos=talentos,
                caracteristicas=caracteristicas, em_equilibrio=equilibrio,
                em_desequilibrio=desequilibrio, areas=areas,
                situacoes=dict(zip(SITUACOES_EXPRESSAO, exemplos)),
                desenvolvimento=desenvolvimento, frase=frase)


INTERPRETACOES_EXPRESSAO = {
    1: perfil_expressao(
        'Iniciativa, originalidade e liderança',
        'Você pode manifestar sua individualidade tomando a iniciativa, defendendo suas ideias e criando caminhos que ainda não existem. O desenvolvimento do Eu, no sentido do material, significa aprender a agir por conta própria sem desconsiderar os demais.',
        'Criar soluções originais, iniciar projetos, assumir decisões, coordenar pessoas e defender propostas com coragem.',
        'Autonomia, energia, ambição, determinação e comunicação direta.',
        'Assume a responsabilidade por suas escolhas, lidera com clareza e dá espaço para que os outros também desenvolvam suas capacidades.',
        'Pode impor seu método, rejeitar sugestões úteis, confundir discordância com desafio à autoridade ou começar projetos sem concluí-los.',
        'Empreendedorismo, liderança de equipes, criação de produtos e funções com autonomia; são possibilidades para explorar, não destinos obrigatórios.',
        ['Ao receber um problema sem solução definida, pode elaborar uma proposta própria e assumir a frente da execução.',
         'Pode propor planos e tomar iniciativas para o casal; precisa consultar o parceiro em decisões que afetam ambos.',
         'Diante de uma dificuldade doméstica, pode decidir rapidamente o que fazer e distribuir tarefas, às vezes sem consultar a família.',
         'Pode defender sua ideia com firmeza. Em equilíbrio, distingue uma crítica ao projeto de um ataque pessoal.',
         'Se um projeto é cancelado, pode iniciar outro caminho em vez de esperar que alguém indique a saída.',
         'Pode buscar fontes próprias de renda e assumir a gestão de seus projetos; convém avaliar riscos e ouvir especialistas quando necessário.',
         'Pode ensinar a pessoa a resolver o problema por conta própria ou tomar a iniciativa de abrir uma oportunidade para ela.'],
        'Concluir o que inicia, desenvolver cooperação e aceitar que liderança não significa decidir por todos.',
        'Eu abro caminhos e transformo iniciativa em ação.'),
    2: perfil_expressao(
        'Diplomacia, cooperação e mediação',
        'Você pode agir aproximando pessoas e conciliando necessidades diferentes. O meio-termo construtivo é a capacidade de encontrar uma solução que respeite os interesses de ambos os lados, sem exigir que um deles abra mão de tudo.',
        'Escuta, negociação, percepção de detalhes, trabalho em equipe, mediação e colaboração criativa.',
        'Paciência, sensibilidade, receptividade, atenção e tato.',
        'Facilita acordos, percebe dificuldades pouco visíveis e contribui para o grupo mesmo sem ocupar o centro das atenções.',
        'Pode adiar decisões, depender de aprovação, evitar discordâncias e aceitar exigências injustas para manter a paz.',
        'Mediação, apoio a equipes, relações institucionais, atendimento, atividades artísticas colaborativas e funções de coordenação de bastidores.',
        ['Quando dois colegas discordam, pode ouvir ambos e propor um acordo que permita continuar o projeto.',
         'Pode conversar sobre necessidades do casal e fazer concessões; precisa também comunicar o que não aceita.',
         'Ao perceber uma tensão entre familiares, pode criar uma oportunidade de diálogo sem tomar partido precipitadamente.',
         'Pode buscar uma resposta cuidadosa e reconhecer a parte válida da crítica, mas evitar responder apenas por medo de conflito.',
         'Pode conversar com as pessoas envolvidas e ajudar a ajustar a rotina em conjunto.',
         'Pode negociar despesas compartilhadas e observar detalhes dos compromissos; deve evitar aceitar condições ruins por constrangimento.',
         'Pode ouvir com atenção, identificar a necessidade real e conectar a pessoa a quem pode auxiliá-la.'],
        'Exercitar iniciativa, decisões independentes e limites claros. Preservar a harmonia não exige tolerar humilhações.',
        'Eu aproximo pessoas e construo acordos.'),
    3: perfil_expressao(
        'Comunicação, criatividade e síntese',
        'Você pode transformar ideias dispersas em algo compreensível, atraente e original. Síntese significa reunir informações diferentes em uma mensagem coerente: por exemplo, transformar uma explicação técnica em uma história que todos entendam.',
        'Expressão oral e escrita, artes, persuasão, idiomas, apresentação de ideias e criação de conteúdos.',
        'Espontaneidade, imaginação, entusiasmo, sociabilidade e versatilidade.',
        'Comunica com clareza, inspira outras pessoas e transforma criatividade em entregas que podem ser compartilhadas.',
        'Pode dividir energia entre projetos demais, esconder dificuldades sob uma aparência alegre ou agir por impulso quando frustrado.',
        'Literatura, artes, comunicação, ensino de idiomas, vendas, apresentações e produção criativa.',
        ['Pode transformar uma apresentação monótona em uma história visual e envolvente, facilitando a compreensão da equipe.',
         'Pode expressar afeto por palavras, humor e surpresas; precisa abrir espaço também para conversas difíceis.',
         'Pode inventar brincadeiras, organizar encontros e criar lembranças em família, mesmo em dias comuns.',
         'Pode responder espontaneamente ou usar humor para aliviar a tensão; em equilíbrio, escuta e ajusta sua criação.',
         'Pode imaginar várias alternativas quando um plano muda, mas precisa escolher uma delas e executá-la.',
         'Pode usar habilidades criativas para gerar renda e gastar com experiências; planejamento ajuda a manter seus projetos viáveis.',
         'Pode explicar uma dificuldade de maneira simples, encorajar a pessoa e usar sua criatividade para apresentar alternativas.'],
        'Priorizar projetos, administrar o tempo e concluir entregas. A alegria não exige esconder preocupações.',
        'Eu dou forma às ideias e as comunico ao mundo.'),
    4: perfil_expressao(
        'Construção, método e responsabilidade',
        'Você pode expressar suas capacidades ao transformar planos em coisas concretas, úteis e confiáveis. A imagem do construtor representa quem estabelece bases, organiza recursos e sustenta o trabalho até a conclusão.',
        'Organização, disciplina, planejamento, execução prática, habilidade manual e controle de recursos.',
        'Realismo, persistência, honestidade, atenção aos fatos e consistência.',
        'Cumpre compromissos, mantém padrões de qualidade e constrói segurança por meio de ações constantes.',
        'Pode tornar-se rígido, exigir dos outros o mesmo esforço que exige de si, resistir a métodos novos ou assumir obrigações excessivas.',
        'Construção, operações, manutenção, administração, finanças e atividades que exijam organização ou execução técnica.',
        ['Pode decompor uma tarefa complexa em etapas, registrar prazos e acompanhar a execução até a entrega.',
         'Pode demonstrar afeto cumprindo combinados e construindo uma rotina estável; precisa lembrar de verbalizar sentimentos.',
         'Pode organizar contas, manutenção e responsabilidades da casa; regras devem ser negociadas, não impostas.',
         'Pode solicitar fatos concretos antes de aceitar uma crítica e ajustar o procedimento quando identifica um erro.',
         'Pode revisar o planejamento e criar uma nova rotina; talvez precise de tempo para testar um método desconhecido.',
         'Pode acompanhar despesas, planejar reservas e preferir decisões baseadas em números e necessidades concretas.',
         'Pode reparar algo, organizar documentos ou acompanhar uma pessoa até que a solução esteja funcionando.'],
        'Praticar flexibilidade, testar mudanças em pequena escala e respeitar limites físicos e emocionais.',
        'Eu construo com constância e transformo planos em realidade.'),
    5: perfil_expressao(
        'Adaptação, inovação e exploração',
        'Você pode agir questionando métodos antigos, experimentando alternativas e convertendo mudanças em aprendizado. O oportunismo citado no material pode ser entendido como perceber oportunidades a tempo, sem explorar pessoas ou abandonar a ética.',
        'Improvisação, comunicação, descoberta de oportunidades, investigação, negociação e apresentação de novidades.',
        'Curiosidade, ousadia, versatilidade, rapidez e abertura a experiências.',
        'Encontra alternativas, explica mudanças de forma acessível e usa experiências diferentes para promover melhorias.',
        'Pode agir com pressa, trocar de direção antes de terminar, buscar estímulos em excesso ou rejeitar regras úteis apenas por serem restritivas.',
        'Marketing, vendas, escrita, ensino, produção de eventos, atividades com o público e projetos de inovação ou exploração.',
        ['Pode testar uma ferramenta nova quando o procedimento tradicional demora demais, comparando os resultados antes de recomendar a troca.',
         'Pode propor viagens e experiências diferentes, negociando espaço individual e compromissos com o parceiro.',
         'Pode improvisar um programa novo no fim de semana ou encontrar outra forma de resolver uma tarefa repetitiva.',
         'Pode questionar o método criticado e apresentar uma alternativa; convém não abandonar o diálogo por impulso.',
         'Pode adaptar-se a uma viagem cancelada, reorganizar os planos rapidamente e descobrir uma nova atividade.',
         'Pode identificar oportunidades de renda variadas; precisa avaliar custos e riscos antes de assumir novos compromissos.',
         'Pode pesquisar serviços, testar caminhos alternativos e encontrar rapidamente uma opção que a pessoa desconhecia.'],
        'Concluir projetos, exercitar paciência e distinguir liberdade de ausência de responsabilidade.',
        'Eu experimento novas possibilidades e transformo mudanças em progresso.'),
    6: perfil_expressao(
        'Ensino, cuidado e responsabilidade coletiva',
        'Você pode agir considerando o bem-estar do grupo, ajustando interesses pessoais para cooperar. A passagem do eu para o nós significa trabalhar por objetivos compartilhados, sem precisar abandonar a própria identidade.',
        'Ensinar, acolher, organizar ambientes, trabalhar em equipe, compreender perspectivas e desenvolver senso estético.',
        'Generosidade, responsabilidade, sociabilidade, lealdade e preocupação ética.',
        'Cuida, ensina e coopera respeitando a autonomia de quem recebe ajuda. Considera tanto os objetivos quanto a forma de alcançá-los.',
        'Pode sacrificar necessidades pessoais, esperar reciprocidade sem comunicá-la ou tentar resolver tudo pelos outros, reagindo intensamente a críticas.',
        'Educação, atividades comunitárias, acolhimento, trabalho em equipe, artes e organização de ambientes.',
        ['Pode orientar um colega novo e adaptar a explicação ao ritmo dele, em vez de apenas entregar instruções.',
         'Pode demonstrar afeto por gestos cotidianos e construir projetos em conjunto; precisa comunicar expectativas de reciprocidade.',
         'Pode criar um ambiente acolhedor e assumir cuidados, mas distribuir responsabilidades evita sobrecarga.',
         'Pode sentir a crítica como desvalorização de seu esforço; em equilíbrio, pergunta o que precisa mudar sem assumir toda a culpa.',
         'Pode reorganizar a rotina pensando em quem será afetado e incluir as pessoas na solução.',
         'Pode priorizar conforto, educação e necessidades da família; é importante reservar recursos também para si.',
         'Pode acompanhar uma pessoa em dificuldade, ensinar uma habilidade ou organizar apoio de maneira respeitosa.'],
        'Cuidar sem substituir a autonomia alheia, estabelecer limites e aceitar que dedicação não garante reconhecimento.',
        'Eu ensino, cuido e fortaleço o que construímos juntos.'),
    7: perfil_expressao(
        'Investigação, especialização e discernimento',
        'Você pode desenvolver sua maneira própria de compreender o mundo por estudo, reflexão e especialização. Individuação, no contexto do PDF, é formar uma visão própria; autopurificação é revisar hábitos e crenças para agir de forma coerente com seus valores.',
        'Pesquisa, análise crítica, concentração, reflexão ética, investigação especializada e transmissão de conhecimento aprofundado.',
        'Reserva, exigência, curiosidade intelectual, independência de pensamento e busca de coerência.',
        'Investiga com rigor, distingue hipóteses de fatos e compartilha conhecimentos que ajudam outras pessoas a compreender questões complexas.',
        'Pode isolar-se, exigir perfeição, desconfiar sem evidência suficiente ou permanecer analisando sem chegar a uma decisão.',
        'Pesquisa científica, filosofia, ensino especializado, análise técnica, estudos éticos e investigação de temas espirituais conforme suas crenças.',
        ['Pode investigar por que uma falha ocorre, comparar evidências e propor uma correção fundamentada.',
         'Pode construir intimidade aos poucos e valorizar conversas profundas; comunicar afeto evita que o silêncio seja mal interpretado.',
         'Pode reservar momentos de estudo e silêncio, compartilhando descobertas quando a família demonstra interesse.',
         'Pode pedir exemplos e evidências, refletir antes de responder e rever sua posição se encontrar bons argumentos.',
         'Pode investigar as causas da mudança e seus efeitos antes de decidir; nem toda decisão permite esperar por certeza total.',
         'Pode estudar contratos, comparar alternativas e priorizar qualidade ou conhecimento; a análise precisa ter um ponto de conclusão.',
         'Pode estudar o problema, separar informações confiáveis de especulações e explicar à pessoa como prosseguir.'],
        'Comunicar o raciocínio e os sentimentos, aceitar decisões com informação incompleta e equilibrar solitude com convivência.',
        'Eu investigo, compreendo e compartilho conhecimento com profundidade.'),
    8: perfil_expressao(
        'Gestão, poder de realização e resultados',
        'Você pode agir administrando recursos, tomando decisões importantes e buscando resultados concretos. Poder, aqui, representa capacidade de influenciar decisões e organizar estruturas, não o direito de controlar outras pessoas.',
        'Administração, negociação, julgamento de alternativas, planejamento estratégico, execução e perseverança.',
        'Objetividade, força de decisão, ambição, organização e dedicação profissional.',
        'Usa autoridade de forma responsável, mobiliza recursos e sustenta resultados sem abandonar a justiça ou a dimensão humana.',
        'Pode priorizar metas a qualquer custo, tornar-se controlador, confundir valor pessoal com status ou demonstrar pouca abertura emocional.',
        'Gestão, empreendedorismo, administração de recursos, comércio, operações e atividades que valorizem desempenho e perseverança.',
        ['Pode definir metas, distribuir recursos, acompanhar indicadores e decidir como corrigir um projeto que está atrasado.',
         'Pode demonstrar carinho oferecendo estabilidade e apoio concreto; precisa compartilhar sentimentos e decisões, não apenas soluções.',
         'Pode organizar objetivos financeiros e responsabilidades familiares, respeitando a autonomia de cada pessoa.',
         'Pode avaliar o impacto da crítica sobre os resultados e negociar ajustes; em desequilíbrio, pode defender a autoridade em vez da solução.',
         'Pode reorganizar orçamento, equipe e prioridades para reduzir perdas sem prejudicar injustamente as pessoas envolvidas.',
         'Pode administrar receitas e despesas, negociar condições e estabelecer metas materiais, sem medir todas as relações por retorno financeiro.',
         'Pode mobilizar recursos, contatos e oportunidades para resolver uma dificuldade, sem exigir controle sobre quem recebe ajuda.'],
        'Unir eficiência e ética, desenvolver autocontrole, ouvir divergências e reconhecer que resultados não justificam qualquer meio.',
        'Eu organizo recursos e transformo decisões em resultados.'),
    9: perfil_expressao(
        'Solidariedade, visão universal e serviço',
        'Você pode expressar seus talentos por ações que beneficiam pessoas para além do seu círculo pessoal. Ser impessoal, neste sentido, é ajudar sem exigir parentesco, amizade ou retorno. O encerramento de ciclos simboliza aprender a concluir experiências e seguir em frente.',
        'Compreensão ampla, raciocínio, criatividade, aconselhamento, ensino e mobilização em favor de causas humanas.',
        'Compaixão, tolerância, intensidade emocional, idealismo e generosidade.',
        'Transforma valores em ações solidárias, respeita diferenças, reconhece limites e pratica perdão sem confundi-lo com tolerância a abusos.',
        'Pode envolver-se demais numa causa, confundir convicção pessoal com imparcialidade, querer decidir pelos demais ou negligenciar suas próprias necessidades.',
        'Educação, projetos sociais, filosofia, artes, ações humanitárias e atividades que promovam compreensão e inclusão.',
        ['Pode propor mudanças que tornem um serviço acessível a mais pessoas e acompanhar se o benefício realmente acontece.',
         'Pode apoiar os projetos do parceiro e respeitar sua liberdade; dedicar tempo ao vínculo evita que causas externas ocupem todo o espaço.',
         'Pode ensinar solidariedade pelo exemplo, incluindo familiares em ações comunitárias sem impor suas crenças.',
         'Pode tentar compreender o contexto de quem discorda e procurar uma solução justa; deve distinguir fatos de sua própria dedicação à causa.',
         'Pode reavaliar o significado de uma etapa encerrada e buscar uma ação útil para as pessoas afetadas.',
         'Pode financiar causas ou compartilhar recursos, mas precisa de orçamento para que a generosidade seja sustentável.',
         'Pode acolher um desconhecido, encaminhá-lo a serviços disponíveis ou dedicar tempo a uma causa sem esperar recompensa.'],
        'Praticar limites, finalizar ciclos, cuidar das finanças e manter ações solidárias compatíveis com a própria vida.',
        'Eu transformo compreensão e solidariedade em ações úteis.'),
    11: perfil_expressao(
        'Inspiração, visão e liderança de ideias',
        'Na leitura simbólica do número mestre 11, você pode expressar uma visão de mundo por meio de ideias, criação e liderança inspiradora. Intuição, aqui, pode ser entendida como uma percepção inicial que merece reflexão e verificação, não como garantia de saber o que os outros pensam.',
        'Criação artística e inventiva, comunicação inspiradora, ensino, percepção de perspectivas e liderança em projetos com propósito.',
        'Idealismo, sensibilidade, coragem, imaginação e convicção em princípios.',
        'Transforma inspiração em obras, propostas ou ensinamentos; aproxima pessoas sem exigir que aceitem todas as suas convicções.',
        'Pode sentir críticas e ingratidão intensamente, insistir em ideias sem verificá-las, hesitar ou negligenciar etapas práticas.',
        'Artes, ensino, comunicação, projetos cívicos, sociais, inventivos e estudos espirituais conforme suas crenças.',
        ['Pode visualizar uma maneira diferente de atender uma necessidade e apresentar um protótipo ou mensagem que mobilize a equipe.',
         'Pode compartilhar ideais e conversas significativas, respeitando diferenças de crença e necessidades práticas do casal.',
         'Pode incentivar talentos familiares e transmitir valores por histórias ou experiências, sem exigir adesão às suas ideias.',
         'Pode sentir que sua visão foi rejeitada; em equilíbrio, separa a qualidade da ideia do valor pessoal e testa a proposta.',
         'Pode imaginar novas possibilidades diante de uma ruptura, escolhendo uma ação verificável para iniciar a transição.',
         'Pode direcionar recursos a projetos criativos ou significativos, definindo um orçamento e verificando sua viabilidade.',
         'Pode oferecer uma perspectiva encorajadora, ensinar algo ou criar uma iniciativa que ajude a pessoa a encontrar novos caminhos.'],
        'Unir inspiração a execução, verificar intuições, acolher críticas e evitar transformar diferenças em hierarquias entre pessoas.',
        'Eu transformo visão e inspiração em ideias que podem beneficiar os outros.'),
    22: perfil_expressao(
        'Construção em escala, liderança e legado',
        'Na leitura simbólica do número mestre 22, você pode expressar grandes ideais por meio de estruturas concretas e duradouras. Mestre construtor significa organizar pessoas, recursos e conhecimento para criar algo útil que possa continuar funcionando no futuro.',
        'Planejamento amplo, administração, coordenação de equipes, persuasão, previsão e execução de projetos complexos.',
        'Disciplina, idealismo prático, ambição, persistência e senso de responsabilidade.',
        'Integra visão e execução, estabelece processos sustentáveis e considera os efeitos de decisões de grande alcance sobre as pessoas.',
        'Pode concentrar poder, recusar colaboração, perder a dimensão humana diante de grandes metas ou usar influência de modo pouco transparente.',
        'Grandes projetos, instituições, infraestrutura, administração, serviços públicos, comércio internacional e iniciativas comunitárias.',
        ['Pode transformar uma ideia em um plano com orçamento, responsáveis, etapas e critérios de manutenção após a entrega.',
         'Pode construir planos de longo prazo com o parceiro; precisa preservar espaço para afeto, descanso e decisões compartilhadas.',
         'Pode criar estruturas de apoio e planejamento familiar, evitando tratar todos os vínculos como tarefas a administrar.',
         'Pode avaliar se a crítica revela um risco estrutural, corrigindo o plano sem desconsiderar quem a apresentou.',
         'Pode reorganizar equipes e recursos e revisar a estratégia para preservar a finalidade do projeto.',
         'Pode elaborar um orçamento de longo prazo para viabilizar uma iniciativa, com transparência e atenção aos impactos.',
         'Pode ir além da ajuda imediata e organizar um serviço, processo ou rede que continue atendendo outras pessoas no futuro.'],
        'Distribuir responsabilidades, preservar a integridade, manter visão de longo prazo e lembrar que o impacto coletivo inclui o cuidado individual.',
        'Eu transformo grandes ideias em estruturas úteis e duradouras.'),
}


def calcular_expressao(dados):
    """Métodos 1 e 3 usam valores brutos; método 2 é uma conferência."""
    valores = [v for _, c, v in dados['caracteres'] if c in ('vogal', 'consoante')]
    if not valores:
        return None
    soma = sum(valores)
    inicial = reduzir(soma)
    subtotais = []
    for palavra in dados['palavras']:
        total = sum(v for c, v in map(categorizar, palavra) if c in ('vogal', 'consoante'))
        subtotais.append((palavra, total, reduzir(total)))

    def aplicar_regra(total):
        parcial = reduzir(total)
        parciais = subtotais if parcial in (2, 4) else []
        resultado = reduzir(sum(r for _, _, r in parciais)) if parciais else parcial
        return dict(soma=total, inicial=parcial, parciais=parciais, resultado=resultado)

    principal = aplicar_regra(soma)
    motivacao = calcular_motivacao(dados)
    impressao = calcular_impressao(dados)
    principal['metodo2'] = None
    if motivacao is not None and impressao is not None:
        principal['metodo2'] = aplicar_regra(motivacao['resultado'] + impressao)
        principal['motivacao'] = motivacao['resultado']
        principal['impressao'] = impressao
    principal['metodo3'] = aplicar_regra(sum(dados['vogais']) + sum(dados['consoantes']))
    return principal


def exibir_expressao(dados):
    calculo = calcular_expressao(dados)
    print('\n--- CÁLCULO DA EXPRESSÃO ---')
    if calculo is None:
        print('Nenhuma letra válida encontrada. Expressão não calculada.')
        return None

    def mostrar_etapas(c):
        etapa = c['soma']
        while etapa > 9 and etapa not in (11, 22):
            digitos = [int(d) for d in str(etapa)]
            etapa = sum(digitos)
            print(f'{" + ".join(map(str, digitos))} = {etapa}')
        if c['parciais']:
            print('Regra especial: 2 ou 4. Recálculo por palavra (todas as letras):')
            for palavra, subtotal, parcial in c['parciais']:
                print(f'{palavra}: {subtotal} -> {parcial}')
            valores = [r for _, _, r in c['parciais']]
            print(f'Nova soma: {" + ".join(map(str, valores))} = {sum(valores)} -> {c["resultado"]}')
        else:
            print('Regra especial: não aplicada.')
        print(f'Resultado: {c["resultado"]}')

    print('\nMétodo 1 — Soma de todas as letras (principal):')
    valores = [v for _, c, v in dados['caracteres'] if c in ('vogal', 'consoante')]
    print(f'{" + ".join(map(str, valores))} = {calculo["soma"]}')
    mostrar_etapas(calculo)
    print('\nMétodo 2 — Motivação + Impressão (conferência):')
    m2 = calculo['metodo2']
    if m2 is None:
        print('Indisponível: falta um dos números componentes.')
    else:
        print(f'{calculo["motivacao"]} + {calculo["impressao"]} = {m2["soma"]}')
        mostrar_etapas(m2)
        if m2['resultado'] != calculo['resultado']:
            print('ATENÇÃO: métodos divergentes. O PDF não define desempate; mantém-se o método 1 como referência.')
    print('\nMétodo 3 — Soma bruta de vogais e consoantes:')
    print(f'{sum(dados["vogais"])} + {sum(dados["consoantes"])} = {calculo["metodo3"]["soma"]}')
    mostrar_etapas(calculo['metodo3'])
    resultado = calculo['resultado']
    print(f'\nNÚMERO DE EXPRESSÃO: {resultado}')
    perfil = INTERPRETACOES_EXPRESSAO[resultado]
    print(f'\n=== EXPRESSÃO {resultado} — {perfil["titulo"].upper()} ===')
    for titulo, chave in [('Forma de agir', 'expressao_central'), ('Talentos e aptidões', 'talentos'),
                          ('Características predominantes', 'caracteristicas'), ('Em equilíbrio', 'em_equilibrio'),
                          ('Em desequilíbrio', 'em_desequilibrio'), ('Áreas de atuação para explorar', 'areas')]:
        print(f'\n{titulo}:\n{perfil[chave]}')
    print('\n--- COMPORTAMENTO COTIDIANO ---')
    for situacao, exemplo in perfil['situacoes'].items():
        print(f'\n{situacao}:\n{exemplo}')
    print(f'\nDesenvolvimento pessoal:\n{perfil["desenvolvimento"]}')
    print(f'\nFrase de identificação:\n{perfil["frase"]}')
    print('\nNota: leitura simbólica, não avaliação psicológica, teste vocacional ou previsão de comportamento.')
    return resultado


# Destino — perfis adaptados do PDF "Número de Destino", páginas 2–10.
# As situações são ilustrações originais, não previsões de acontecimentos.
def perfil_destino(titulo, caminho, aprendizado, equilibrio, desequilibrio,
                   areas, exemplos, desenvolvimento, frase):
    assert len(exemplos) == len(SITUACOES_EXPRESSAO)
    return dict(titulo=titulo, caminho=caminho, aprendizado=aprendizado,
                em_equilibrio=equilibrio, em_desequilibrio=desequilibrio,
                areas=areas, situacoes=dict(zip(SITUACOES_EXPRESSAO, exemplos)),
                desenvolvimento=desenvolvimento, frase=frase)


INTERPRETACOES_DESTINO = {
    1: perfil_destino(
        'Autonomia, pioneirismo e superação',
        'Na tradição cabalística, seu caminho envolve construir autonomia, tomar iniciativas e transformar cada conquista em base para um novo desafio. Isso não significa precisar vencer sempre nem fazer tudo sozinho.',
        'Confiar nos próprios recursos, defender convicções, assumir decisões e descobrir como liderar em colaboração com outras pessoas.',
        'Abre caminhos, assume responsabilidade por erros e acertos, reconhece o mérito da equipe e decide depois de ouvir.',
        'Pode confundir independência com isolamento, querer reconhecimento exclusivo, trabalhar em excesso ou reagir mal a orientações.',
        'Empreendedorismo, gestão, projetos pioneiros e funções que permitam decisões autônomas.',
        ['Ao receber uma tarefa inédita, pode aprender a definir uma direção e reunir colaboradores em vez de esperar instruções completas.',
         'Ao tomar uma decisão que afeta o casal, o desafio é exercer autonomia sem ignorar a vontade do parceiro.',
         'Quando a família enfrenta uma dificuldade, pode coordenar a solução e aprender a distribuir responsabilidades.',
         'Diante de uma crítica à sua liderança, pode separar o conteúdo útil do desconforto de ser questionado.',
         'Se uma oportunidade acaba, pode criar uma alternativa própria e pedir apoio quando necessário.',
         'Ao organizar as finanças, pode buscar autonomia econômica e aprender a avaliar riscos antes de assumir compromissos.',
         'Pode orientar alguém a desenvolver independência, sem fazer escolhas em seu lugar.'],
        'Ouvir conselhos, reconhecer contribuições alheias, concluir projetos e reservar tempo para descanso. Liderar não equivale a impor ordens.',
        'Aprendo a abrir meus próprios caminhos sem caminhar necessariamente sozinho.'),
    2: perfil_destino(
        'Cooperação, paciência e discernimento do momento certo',
        'O caminho é aprender a unir pessoas e ideias, perceber quando agir e construir oportunidades por meio de parcerias. A expressão poder por trás do trono significa influenciar resultados sem precisar ocupar a posição de maior visibilidade.',
        'Praticar diplomacia e paciência ativa: preparar-se, observar e agir no momento adequado, sem ficar esperando indefinidamente.',
        'Escuta, negocia acordos voluntários, reconhece diferenças e toma iniciativas mesmo quando não recebe aprovação de todos.',
        'Pode adiar decisões, perder oportunidades por receio de contrariar alguém ou tentar reconciliar pessoas que não desejam aproximação.',
        'Mediação, diplomacia, atendimento, coordenação de equipes e projetos colaborativos.',
        ['Quando colegas discordam, pode reunir informações e propor um acordo, sem renunciar à própria opinião.',
         'Ao surgir uma divergência no casal, pode buscar uma solução conjunta em vez de ceder automaticamente.',
         'Em um conflito familiar, pode facilitar o diálogo sem obrigar parentes a se reconciliar.',
         'Pode ouvir a crítica com atenção e aprender a dizer quando considera uma exigência injusta.',
         'Se um plano muda, pode negociar novas condições e agir mesmo sem garantia de aprovação.',
         'Ao dividir despesas, pode buscar um acordo claro, sem aceitar custos desproporcionais para evitar desconforto.',
         'Pode oferecer escuta e conectar a pessoa a uma rede de apoio, respeitando se ela não quiser ajuda.'],
        'Cultivar iniciativa, lealdade e limites. Não confundir paz com submissão, nem paciência com inércia.',
        'Aprendo a construir união sem abrir mão da minha voz.'),
    3: perfil_destino(
        'Comunicação, criatividade e sociabilidade',
        'O caminho envolve desenvolver a expressão de ideias e sentimentos, criar beleza e usar a comunicação para transformar experiências em algo significativo. O termo aspectos decorativos inclui arte, cultura e atividades que tornam a vida mais expressiva, não apenas decoração.',
        'Cultivar talentos artísticos e comunicativos, desenvolver vínculos de qualidade e direcionar a imaginação para projetos realizáveis.',
        'Expressa ideias com clareza, anima pessoas sem negar suas dificuldades e usa criatividade para superar contratempos.',
        'Pode dispersar esforços, desprezar opiniões diferentes, atrasar compromissos ou confiar demais no entusiasmo sem planejar.',
        'Escrita, artes, palestras, comunicação, literatura, design e atividades que combinem criatividade e expressão.',
        ['Ao apresentar um projeto, pode transformar informações complexas em uma narrativa clara e aprender a cumprir o prazo.',
         'Pode expressar afeto por palavras e experiências compartilhadas, aprendendo também a conversar sobre assuntos difíceis.',
         'Pode organizar atividades que aproximem a família, sem desconsiderar quem prefere momentos mais tranquilos.',
         'Diante de uma crítica, pode buscar uma maneira criativa de melhorar a proposta, sem ridicularizar quem criticou.',
         'Se um evento é cancelado, pode inventar outra atividade e organizar os recursos necessários para realizá-la.',
         'Pode reservar dinheiro para projetos culturais e lazer, mantendo orçamento para compromissos essenciais.',
         'Pode ajudar alguém a expressar sentimentos ou comunicar uma ideia que não conseguia explicar.'],
        'Escolher prioridades, cumprir horários, cultivar amizades pela qualidade e concluir aquilo que começa.',
        'Aprendo a transformar minha criatividade em uma contribuição que permanece.'),
    4: perfil_destino(
        'Construção, disciplina e estabilidade',
        'O caminho simbólico é o de construir resultados sólidos por meio de esforço contínuo, conhecimento prático e organização. A ideia de trabalhar repetidamente a mesma coisa se refere a aprimorar processos e desenvolver bases confiáveis ao longo do tempo.',
        'Aprender a persistir, estabelecer rotinas sustentáveis, respeitar regras justas e flexibilizar métodos quando novas informações surgem.',
        'Cumpre compromissos, organiza recursos e constrói segurança gradualmente, com responsabilidade e respeito pelo ritmo dos outros.',
        'Pode tornar a rotina rígida, cobrar perfeição, resistir ao novo e buscar atalhos questionáveis quando se sente pressionado por resultados.',
        'Operações, construção, atividades técnicas, gestão de processos e trabalho que produza resultados concretos.',
        ['Em um projeto longo, pode criar etapas, documentar processos e aprimorá-los sem exigir perfeição de todos.',
         'Pode demonstrar compromisso com atitudes constantes, aprendendo a acolher mudanças nos planos do casal.',
         'Pode organizar tarefas e despesas familiares, sem transformar a casa em um conjunto de regras inflexíveis.',
         'Ao receber uma crítica, pode examinar fatos e revisar procedimentos, aceitando que errar faz parte do aprendizado.',
         'Diante de uma mudança de trabalho, pode testar a novidade em pequena escala e reconstruir sua rotina.',
         'Pode construir reservas e planejar compras ao longo do tempo, evitando sacrificar todo o lazer ou buscar ganhos fáceis.',
         'Pode ajudar criando uma solução prática e confiável, como organizar documentos ou montar um cronograma de tarefas.'],
        'Equilibrar persistência e flexibilidade, respeitar o direito de errar e não confundir esforço constante com ausência de descanso.',
        'Aprendo a construir bases duradouras com disciplina e humanidade.'),
    5: perfil_destino(
        'Transformação, liberdade e aprendizado pela experiência',
        'O caminho é desenvolver capacidade de lidar com mudanças e ampliar horizontes. O material associa esse destino à exploração dos sentidos, viagens e novidades; isso pode ser compreendido como aprender por experiências variadas, não como obrigação de viver em risco.',
        'Usar a liberdade de forma responsável, selecionar oportunidades e aproveitar mudanças para crescer sem abandonar compromissos importantes.',
        'Adapta-se, investiga possibilidades e transforma situações desorganizadas em novas soluções com objetivos claros.',
        'Pode buscar novidades impulsivamente, acumular projetos inacabados, gastar além do orçamento ou romper vínculos antes de dialogar.',
        'Comunicação, atividades com público, inovação, exploração de novos ambientes e projetos variados.',
        ['Ao receber uma ferramenta nova, pode experimentá-la e comparar resultados antes de substituir um processo que funciona.',
         'Pode propor experiências diferentes ao casal, aprendendo a negociar espaço individual sem abandonar acordos.',
         'Pode organizar atividades variadas em família, preservando as rotinas essenciais de quem depende delas.',
         'Ao ser questionado, pode testar uma alternativa sem tratar toda regra como uma ameaça à liberdade.',
         'Se surgir uma oportunidade inesperada, pode avaliar custos e benefícios antes de mudar de direção.',
         'Pode separar um orçamento para viagens ou experiências, evitando compras impulsivas e dívidas desnecessárias.',
         'Pode apresentar caminhos que a pessoa ainda não considerou, respeitando a decisão final dela.'],
        'Escolher um propósito, concluir projetos e transformar curiosidade em aprendizado, sem assumir riscos desnecessários.',
        'Aprendo a usar minha liberdade para crescer e transformar.'),
    6: perfil_destino(
        'Responsabilidade, harmonia e vínculos',
        'O caminho envolve aprender o valor da cooperação, do cuidado e das responsabilidades compartilhadas na família e na comunidade. Abrir mão de algo pessoal significa negociar interesses em favor do grupo, não tolerar abusos nem abandonar a própria identidade.',
        'Desenvolver proteção, liderança cuidadosa e capacidade de agir mesmo em situações pouco harmoniosas, sem assumir todos os encargos alheios.',
        'Oferece apoio, divide responsabilidades, defende ideias com gentileza e respeita a autonomia de quem recebe cuidado.',
        'Pode acomodar-se, confiar sem verificar fatos, interferir excessivamente ou sacrificar o próprio bem-estar para evitar conflitos.',
        'Educação, atendimento ao público, cuidado, iniciativas comunitárias e coordenação de equipes.',
        ['Quando um colega está sobrecarregado, pode ajudá-lo a organizar o trabalho sem assumir permanentemente suas tarefas.',
         'Pode investir no bem-estar do casal e aprender a comunicar necessidades mesmo quando isso gera discordância.',
         'Pode apoiar parentes e dividir as tarefas de cuidado, em vez de se tornar a única pessoa responsável por tudo.',
         'Ao receber uma crítica de alguém querido, pode ouvi-la e responder sem tentar eliminar todo desconforto.',
         'Se a família passa por uma mudança, pode buscar apoio e adaptar responsabilidades de maneira negociada.',
         'Pode planejar gastos com a casa e necessidades familiares sem comprometer os próprios recursos essenciais.',
         'Pode acolher e orientar alguém, ajudando dentro de limites que preservem sua saúde e seus compromissos.'],
        'Praticar limites, defender opiniões, verificar fatos e aprender que cuidar não é resolver a vida de todos.',
        'Aprendo a cuidar de outras pessoas sem deixar de cuidar de mim.'),
    7: perfil_destino(
        'Sabedoria, especialização e autoconhecimento',
        'O caminho é aprofundar conhecimentos e buscar o sentido das experiências por estudo e reflexão. O recolhimento citado no material significa reservar espaço para pensar e aprender, não necessariamente solidão emocional ou afastamento da sociedade. Pode envolver ciência ou espiritualidade, conforme seus interesses.',
        'Desenvolver capacidade de análise e síntese (examinar partes e reunir conclusões), cultivar educação e tornar o conhecimento útil.',
        'Investiga com profundidade, aceita limites do próprio saber, comunica descobertas e respeita diferentes trajetórias de aprendizagem.',
        'Pode se isolar, tornar-se crítico ou perfeccionista, exigir respostas definitivas e ter dificuldade de comunicar afeto.',
        'Pesquisa científica, educação, direito, ensino especializado, escrita e estudos filosóficos ou espirituais.',
        ['Diante de um problema complexo, pode buscar formação e investigação aprofundada, compartilhando a solução em linguagem clara.',
         'Pode reservar tempo individual para refletir e aprender a explicar essa necessidade sem afastar o parceiro.',
         'Em uma reunião familiar, pode ouvir e contribuir quando tem algo a dizer, sem exigir que todos compartilhem seus interesses.',
         'Pode examinar a evidência por trás de uma crítica e aceitar que uma pessoa menos especializada também pode trazer uma boa observação.',
         'Se surgir uma mudança de carreira, pode pesquisar o campo novo e estabelecer um prazo para decidir, evitando análise interminável.',
         'Pode estudar contratos e alternativas antes de gastar, sem esperar certeza absoluta para toda decisão.',
         'Pode investigar a dúvida da pessoa e explicar o que descobriu, sem substituir a orientação de um profissional quando necessária.'],
        'Investir em formação, comunicar sentimentos, transformar estudo em ação e distinguir solitude escolhida de isolamento que causa sofrimento.',
        'Aprendo a transformar conhecimento profundo em sabedoria compartilhada.'),
    8: perfil_destino(
        'Realização material, autoridade e justiça',
        'O caminho envolve aprender a administrar recursos, liderar e corrigir desequilíbrios em situações importantes. A imagem de ações fortes no material representa enfrentar problemas estruturais com decisões firmes e proporcionais, não usar violência nem impor poder a qualquer custo.',
        'Desenvolver negociação, eficiência e discernimento no uso da autoridade e do dinheiro, equilibrando conquistas materiais e vida afetiva ou espiritual.',
        'Planeja, organiza, enfrenta problemas com justiça e busca resultados sustentáveis sem perder a atenção às pessoas.',
        'Pode priorizar ganhos e status acima de vínculos, tratar divergências como disputas de poder ou esquecer o próprio bem-estar.',
        'Administração, negócios, engenharia, direito, gestão financeira e funções de supervisão.',
        ['Quando uma operação apresenta perdas, pode revisar processos, distribuir responsabilidades e ouvir a equipe antes de decidir.',
         'Pode construir objetivos materiais em parceria, aprendendo a expressar afeto além das conquistas financeiras.',
         'Pode planejar a segurança econômica da família e reservar tempo para estar presente sem transformar tudo em metas.',
         'Ao ter sua autoridade questionada, pode avaliar o argumento e corrigir uma decisão quando necessário.',
         'Diante de uma crise profissional, pode reorganizar recursos e renegociar prazos sem recorrer a pressões abusivas.',
         'Pode aprender a administrar orçamento, avaliar riscos e usar recursos de modo ético, sem confundir riqueza com valor pessoal.',
         'Pode mobilizar contatos ou recursos para resolver uma necessidade, garantindo condições justas e respeitando a pessoa.'],
        'Combinar eficiência, ética, autocontrole e atenção às relações. Reconhecer que sucesso material não substitui saúde, afeto ou valores.',
        'Aprendo a exercer poder com responsabilidade e equilíbrio.'),
    9: perfil_destino(
        'Universalidade, compaixão e serviço',
        'O caminho é ampliar a visão para além do círculo pessoal, compreender experiências humanas diversas e contribuir para o bem coletivo. Ser impessoal, neste contexto, significa oferecer cuidado sem exigir vínculo pessoal ou recompensa; não significa ser frio nem abandonar a família.',
        'Aprender a servir, ensinar e acolher diferenças, praticando desprendimento (não condicionar o cuidado à posse, ao controle ou à retribuição).',
        'Atua com solidariedade, respeita pessoas de diferentes origens e transforma entusiasmo por causas amplas em contribuição responsável.',
        'Pode envolver-se em causas demais, negligenciar oportunidades e vínculos próximos ou defender ideais com intolerância a opiniões diferentes.',
        'Educação, artes, sociologia, iniciativas comunitárias, trabalho humanitário e comunicação de causas.',
        ['Pode buscar projetos com benefício social, aprendendo a conciliar impacto, remuneração justa e continuidade profissional.',
         'Pode compartilhar valores humanitários com o parceiro sem deixar que causas externas substituam o cuidado com o relacionamento.',
         'Pode ensinar respeito às diferenças e solidariedade, mantendo atenção às necessidades concretas dos familiares.',
         'Ao enfrentar discordância sobre uma causa, pode ouvir argumentos sem classificar automaticamente a outra pessoa como egoísta.',
         'Se uma iniciativa termina, pode reconhecer o que foi aprendido e encontrar outro modo de contribuir.',
         'Pode planejar doações ou apoio a projetos sociais sem comprometer necessidades próprias e de dependentes.',
         'Pode ajudar alguém desconhecido e perceber se existe uma questão coletiva que merece atenção, sem exigir gratidão.'],
        'Cultivar generosidade com limites, concluir iniciativas, respeitar diferenças e reservar espaço para a própria vida.',
        'Aprendo a servir ao coletivo sem deixar de reconhecer minhas próprias necessidades.'),
    11: perfil_destino(
        'Inspiração, sensibilidade e mensagem ao mundo',
        'O caminho simbólico é transmitir ideias e valores capazes de inspirar outras pessoas, conciliando intuição, sensibilidade e vida prática. A referência espiritual do texto pode ser explorada como reflexão sobre sentido e princípios, sem presumir capacidades sobrenaturais.',
        'Cultivar diplomacia, humildade e equilíbrio entre ideais, necessidades físicas e materiais; aprender quando esperar e quando agir.',
        'Inspira pelo exemplo, transforma percepções em propostas verificáveis e aceita que outras pessoas não precisam compartilhar sua visão.',
        'Pode acumular frustrações diante de imperfeições, ficar inquieto, cobrar padrões excessivos ou deixar necessidades cotidianas em segundo plano.',
        'Ensino, comunicação de ideias, artes, projetos sociais e atividades de reflexão filosófica ou espiritual.',
        ['Pode apresentar uma visão inovadora à equipe e testar sua viabilidade antes de comprometer recursos.',
         'Pode compartilhar ideais com o parceiro, aprendendo a respeitar crenças diferentes e a cuidar da rotina do casal.',
         'Pode incentivar o desenvolvimento de familiares pelo exemplo, sem exigir que sigam o mesmo caminho.',
         'Ao ver uma ideia contestada, pode acolher a crítica e distinguir sensibilidade pessoal da qualidade da proposta.',
         'Diante de uma reviravolta, pode imaginar possibilidades e escolher uma ação concreta, verificando seus pressupostos.',
         'Pode financiar estudos ou iniciativas com propósito, mantendo planejamento para despesas básicas.',
         'Pode incentivar uma pessoa desanimada e ajudá-la a encontrar uma perspectiva nova, sem prometer resultados que não controla.'],
        'Integrar intuição e verificação, cultivar humildade, cuidar da vida material e agir com constância sem exigir perfeição.',
        'Aprendo a transformar inspiração em exemplo e ação.'),
    22: perfil_destino(
        'Mestre construtor e contribuição duradoura',
        'O caminho é transformar ideias amplas em estruturas concretas que beneficiem pessoas. Mestre construtor é uma metáfora para organizar conhecimento, recursos e grupos em projetos de longo alcance. O texto associa esse número também à espiritualidade e à magia; aqui são referências da tradição, não capacidades demonstradas.',
        'Desenvolver visão de longo prazo, planejamento, cooperação, responsabilidade e ética proporcional ao alcance das decisões.',
        'Converte ideais em projetos viáveis, coordena grupos, compartilha conhecimento e considera quem será afetado por suas escolhas.',
        'Pode buscar reconhecimento a qualquer custo, desprezar contribuições menores, concentrar poder ou sacrificar a ética para alcançar grandes metas.',
        'Gestão de grandes projetos, educação, serviços públicos, instituições, iniciativas internacionais e construção de soluções coletivas.',
        ['Ao identificar um problema recorrente, pode organizar um projeto com etapas, recursos, responsáveis e manutenção futura.',
         'Pode planejar um futuro com o parceiro, aprendendo a valorizar decisões compartilhadas e momentos que não produzem resultados mensuráveis.',
         'Pode criar redes de apoio e planejamento familiar sem impor um projeto de vida a todos os parentes.',
         'Quando alguém aponta um risco no seu plano, pode revisar a estrutura e reconhecer limites em vez de defender sua reputação a qualquer custo.',
         'Se um projeto perde recursos, pode reorganizar prioridades e alianças sem abandonar compromissos éticos.',
         'Pode planejar o financiamento de uma iniciativa de longo prazo com transparência, limites e atenção aos beneficiários.',
         'Pode ajudar a pessoa imediatamente e organizar um processo que permita atender outras com o mesmo problema no futuro.'],
        'Cultivar justiça, cooperação e autoconhecimento; dividir poder, preservar os vínculos e medir o benefício real das realizações.',
        'Aprendo a transformar grandes ideias em obras úteis, éticas e duradouras.'),
}


def validar_data(texto):
    """Aceita DD/MM/AAAA e rejeita datas impossíveis ou futuras."""
    partes = texto.strip().split('/')
    if len(partes) != 3 or any(not p.isascii() or not p.isdigit() for p in partes) or any(len(p) not in (1, 2) for p in partes[:2]) or len(partes[2]) != 4:
        raise ValueError('Use DD/MM/AAAA.')
    dia, mes, ano = map(int, partes)
    data = date(ano, mes, dia)
    if data > date.today():
        raise ValueError('A data de nascimento não pode estar no futuro.')
    return data


def solicitar_data():
    while True:
        try:
            return validar_data(input('Digite a data de nascimento (DD/MM/AAAA): '))
        except ValueError as erro:
            print(f'Data inválida: {erro} Tente novamente.')


def calcular_destino(data):
    if isinstance(data, str):
        data = validar_data(data)
    partes = [('Dia', f'{data.day:02d}'), ('Mês', f'{data.month:02d}'), ('Ano', f'{data.year:04d}')]
    digitos = [int(d) for _, texto in partes for d in texto]
    soma = sum(digitos)
    inicial = reduzir(soma)
    parciais = []
    if inicial in (2, 4):
        for rotulo, texto in partes:
            subtotal = sum(map(int, texto))
            parciais.append((rotulo, texto, subtotal, reduzir(subtotal)))
    resultado = reduzir(sum(r for _, _, _, r in parciais)) if parciais else inicial
    return dict(data=data, digitos=digitos, soma=soma, inicial=inicial,
                parciais=parciais, resultado=resultado)


def trilha_reducao(numero):
    etapas = [numero]
    while numero > 9 and numero not in (11, 22):
        numero = sum(map(int, str(numero)))
        etapas.append(numero)
    return ' -> '.join(map(str, etapas))


def exibir_destino(data):
    calculo = calcular_destino(data)
    print('\n--- CÁLCULO DO DESTINO ---')
    print(f'Data de nascimento: {data.day:02d}/{data.month:02d}/{data.year:04d}')
    print(f'Algarismos: {" + ".join(map(str, calculo["digitos"]))} = {calculo["soma"]}')
    print(f'Redução inicial: {trilha_reducao(calculo["soma"])}')
    if calculo['parciais']:
        print('Regra especial: 2 ou 4. Recálculo separado de dia, mês e ano:')
        for rotulo, texto, subtotal, _ in calculo['parciais']:
            print(f'{rotulo} ({texto}): {" + ".join(texto)} = {trilha_reducao(subtotal)}')
        valores = [r for _, _, _, r in calculo['parciais']]
        print(f'Nova soma: {" + ".join(map(str, valores))} = {trilha_reducao(sum(valores))}')
    else:
        print('Regra especial: não aplicada.')
    numero = calculo['resultado']
    perfil = INTERPRETACOES_DESTINO[numero]
    print(f'\nNÚMERO DE DESTINO: {numero}' + (' (número mestre)' if numero in (11, 22) else ''))
    print(f'\n=== DESTINO {numero} — {perfil["titulo"].upper()} ===')
    for titulo, chave in [('Caminho de vida', 'caminho'), ('Aprendizados centrais', 'aprendizado'),
                          ('Em equilíbrio', 'em_equilibrio'), ('Em desequilíbrio', 'em_desequilibrio'),
                          ('Áreas para explorar', 'areas')]:
        print(f'\n{titulo}:\n{perfil[chave]}')
    print('\n--- SITUAÇÕES COTIDIANAS E APRENDIZADOS ---')
    for situacao, exemplo in perfil['situacoes'].items():
        print(f'\n{situacao}:\n{exemplo}')
    print(f'\nDesenvolvimento pessoal:\n{perfil["desenvolvimento"]}')
    print(f'\nFrase de identificação:\n{perfil["frase"]}')
    print('\nNota: leitura simbólica; não prevê acontecimentos, sucesso ou vocação.')
    return numero


# Missão — adaptação do PDF "Missão", páginas 1–4.
# Exemplos e exercícios são ilustrações originais de uma leitura simbólica.
def perfil_missao(titulo, vocacao, virtudes, equilibrio, desequilibrio,
                  contribuicao, areas, exemplos, desenvolvimento, frase):
    assert len(exemplos) == len(SITUACOES_EXPRESSAO)
    return dict(titulo=titulo, vocacao=vocacao, virtudes=virtudes,
                em_equilibrio=equilibrio, em_desequilibrio=desequilibrio,
                contribuicao=contribuicao, areas=areas,
                situacoes=dict(zip(SITUACOES_EXPRESSAO, exemplos)),
                desenvolvimento=desenvolvimento, frase=frase)


INTERPRETACOES_MISSAO = {
    1: perfil_missao(
        'Liderar, inovar e abrir caminhos',
        'Sua vocação simbólica é tomar a iniciativa, criar alternativas e assumir a liderança quando necessário. Dominar o ego e abrir o coração significa reconhecer que ter autonomia não torna suas necessidades mais importantes que as dos outros.',
        'Coragem, originalidade, independência, prudência e consideração pelas pessoas.',
        'Conduz projetos pioneiros, ouve colaboradores, assume a responsabilidade por decisões e compartilha o mérito das conquistas.',
        'Pode impor decisões, rejeitar sugestões ou confundir respeito com obediência. A ambição pode acabar prejudicando vínculos próximos.',
        'Abrir possibilidades que outras pessoas também possam aproveitar, formando novos líderes em vez de criar dependência.',
        'Empreendedorismo, inovação, coordenação de equipes e projetos pioneiros; não exige cargo de chefia.',
        ['Ao perceber um processo ineficiente, propõe uma alternativa e reúne colegas para testá-la, sem impor sua ideia.',
         'Ao planejar o futuro do casal, toma iniciativa e inclui o parceiro nas escolhas que afetam ambos.',
         'Diante de uma dificuldade familiar, organiza os primeiros passos e distribui responsabilidades.',
         'Se sua proposta for questionada, procura ouvir os argumentos antes de defender ou revisar a decisão.',
         'Quando um plano deixa de funcionar, testa uma nova abordagem sem precipitar a equipe.',
         'Busca autonomia financeira por meio de planejamento, sem usar dinheiro para controlar outras pessoas.',
         'Ensina alguém a iniciar um projeto próprio, oferecendo orientação sem decidir por essa pessoa.'],
        'Antes de decidir por um grupo, peça uma opinião diferente da sua. Pratique delegar e reconhecer a contribuição dos demais.',
        'Abro caminhos com coragem e lidero respeitando a autonomia dos outros.'),
    2: perfil_missao(
        'Unir, conciliar e cooperar',
        'Sua vocação simbólica é aproximar pessoas e organizar a colaboração. Ser mediador de retaguarda significa facilitar acordos mesmo sem ocupar o centro das atenções. A harmonia entre pesquisar e executar é transformar o que se aprende em ações coerentes.',
        'Paciência, diplomacia, discrição, perseverança, discernimento e lealdade.',
        'Escuta versões diferentes, identifica pontos comuns e ajuda a transformar boas intenções em acordos praticáveis.',
        'Pode evitar decisões difíceis, ceder além dos próprios limites ou confiar em promessas sem verificar sua consistência.',
        'Criar ambientes em que as pessoas cooperem, resolvam diferenças com respeito e tenham voz nas decisões.',
        'Mediação, atendimento, negociação, apoio a equipes e organização de parcerias.',
        ['Quando dois colegas discordam sobre prioridades, ajuda a formular um plano que contemple as necessidades de ambos.',
         'Em um desentendimento amoroso, escuta e expressa também o que precisa, em vez de concordar apenas para evitar tensão.',
         'Ajuda familiares a repartir tarefas e a chegar a combinações realistas, sem forçar reconciliações.',
         'Se alguém critica sua postura, procura esclarecer o mal-entendido e mantém seus limites.',
         'Com uma mudança de planos, consulta os envolvidos e ajuda a coordenar a adaptação.',
         'Organiza despesas compartilhadas com transparência e evita aceitar encargos por medo de desagradar.',
         'Oferece escuta e ajuda a identificar apoios disponíveis, sem assumir compromissos que não consegue cumprir.'],
        'Pratique dizer não com gentileza. Defina um prazo para decisões difíceis e verifique acordos antes de confiar neles.',
        'Promovo a paz sem apagar minhas próprias necessidades.'),
    3: perfil_missao(
        'Expressar, criar e comunicar',
        'Sua vocação simbólica é usar palavras, arte e imaginação para compartilhar ideias e despertar alegria. Estar em um palco não exige ser artista famoso: pode significar falar em uma reunião, escrever um texto ou apresentar um projeto a outras pessoas.',
        'Criatividade, espontaneidade, sociabilidade, autenticidade e discernimento.',
        'Comunica sentimentos com clareza, dá forma às ideias e usa seu talento para aproximar e animar pessoas.',
        'Pode depender de aprovação, aceitar sugestões sem avaliá-las, dispersar energia ou esconder dificuldades atrás do bom humor.',
        'Tornar ideias acessíveis e despertar a expressão criativa de outras pessoas.',
        'Escrita, música, artes, ensino, apresentações, comunicação e atividades criativas.',
        ['Transforma uma explicação complicada em uma apresentação envolvente e fácil de entender.',
         'Compartilha sentimentos e cria momentos de diversão com o parceiro, sem recorrer a brincadeiras para evitar conversas sérias.',
         'Incentiva atividades criativas em família e escuta as ideias de quem prefere não participar.',
         'Ao receber crítica a uma criação, separa a avaliação do trabalho de seu próprio valor.',
         'Se um evento for cancelado, imagina outro formato e organiza a entrega em vez de abandonar tudo.',
         'Reserva recursos para cultura e lazer sem comprometer despesas essenciais.',
         'Ajuda alguém a encontrar palavras para expressar o que sente ou ensina uma habilidade criativa.'],
        'Escolha um projeto de expressão, estabeleça etapas e conclua-o. Cultive alegria sem negar sentimentos difíceis.',
        'Uso minha criatividade e minha voz para aproximar e inspirar pessoas.'),
    4: perfil_missao(
        'Construir com disciplina e responsabilidade',
        'Sua vocação simbólica é tornar objetivos concretos por meio de trabalho constante, métodos confiáveis e atenção ao coletivo. Ser construtor não se limita a erguer edifícios: pode significar criar processos, organizar um serviço ou estabelecer uma rotina que funcione.',
        'Disciplina, honestidade, paciência, perseverança, tolerância e senso prático.',
        'Entrega resultados duráveis, cumpre acordos e usa métodos que permitem a outras pessoas manter o que foi construído.',
        'Pode tornar-se rígido, cobrar produtividade excessiva ou concentrar-se no método sem perceber que a situação mudou.',
        'Construir bases úteis e estáveis que tragam segurança também ao grupo, não somente a si.',
        'Operações, construção, manutenção, planejamento, administração e atividades que exigem constância.',
        ['Organiza um procedimento de trabalho, testa etapas e documenta como executá-las com qualidade.',
         'Demonstra compromisso por atitudes consistentes e negocia rotinas sem impor regras unilateralmente.',
         'Planeja despesas e responsabilidades da casa com participação dos familiares.',
         'Ao ouvir que um método falhou, verifica os fatos e aceita revisar o procedimento.',
         'Diante de um imprevisto, estabelece novas etapas realistas e preserva o que ainda funciona.',
         'Constrói uma reserva gradualmente e evita atalhos incompatíveis com seus valores.',
         'Ajuda a reparar um objeto ou a organizar um serviço, ensinando o processo para que outros possam mantê-lo.'],
        'Faça planos com margens para imprevistos e descanso. Pergunte a quem será beneficiado se a solução realmente atende às necessidades.',
        'Construo com constância, honestidade e respeito ao bem coletivo.'),
    5: perfil_missao(
        'Explorar e exercer liberdade responsável',
        'Sua vocação simbólica é investigar possibilidades, experimentar e comunicar descobertas. Liberdade interior significa poder pensar e escolher de acordo com seus valores; não significa fugir de compromissos sempre que surge uma dificuldade.',
        'Curiosidade, ousadia, versatilidade, abertura, responsabilidade e respeito.',
        'Aprende com mudanças, apresenta alternativas ao público e termina o que começa antes de assumir novos compromissos.',
        'Pode trocar de direção por impulso, acumular tarefas inacabadas ou tratar opiniões diferentes como obstáculos à liberdade.',
        'Ampliar horizontes e ajudar outras pessoas a experimentar novas maneiras de agir com segurança e autonomia.',
        'Comunicação, pesquisa exploratória, viagens, inovação, educação e atividades com contato com públicos diversos.',
        ['Testa uma ferramenta nova em pequena escala, compara resultados e apresenta uma alternativa útil à equipe.',
         'Combina espaço individual e experiências novas com acordos de confiança e compromisso.',
         'Propõe uma atividade diferente para a família, respeitando os limites de quem não deseja participar.',
         'Ao receber uma crítica, investiga a parte útil em vez de romper a relação ou abandonar o projeto.',
         'Se um plano muda, identifica oportunidades de aprendizagem e reorganiza os compromissos assumidos.',
         'Planeja gastos com experiências novas sem depender de compras impulsivas.',
         'Apresenta caminhos alternativos a alguém que se sente preso a uma única solução.'],
        'Defina o que significa concluir cada projeto. Antes de mudar de direção, avalie consequências e compromissos.',
        'Exploro novas possibilidades e transformo liberdade em crescimento responsável.'),
    6: perfil_missao(
        'Cuidar, acolher e harmonizar',
        'Sua vocação simbólica é contribuir para o bem-estar da família e dos grupos dos quais participa. Harmonizar significa criar condições para convivência respeitosa, e não obrigar todos a pensar igual ou resolver todos os problemas por eles.',
        'Lealdade, integridade, afeto, equilíbrio, compreensão e disposição para ajudar.',
        'Acolhe, protege e ensina, respeitando diferenças e a capacidade de cada pessoa de tomar suas decisões.',
        'Pode envolver-se demais com problemas alheios, negligenciar necessidades próprias ou aceitar pedidos por culpa.',
        'Criar vínculos e ambientes acolhedores, oferecendo cuidado sustentável à família, à comunidade e a quem necessita.',
        'Educação, apoio comunitário, atividades de cuidado e voluntariado, sem obrigação de exercer uma profissão específica.',
        ['Percebe que um colega está sobrecarregado e oferece ajuda delimitada, sem assumir toda a função dele.',
         'Demonstra afeto e conversa sobre necessidades de ambos, evitando transformar cuidado em vigilância.',
         'Reparte os deveres da casa e permite que familiares aprendam com seus próprios erros.',
         'Ao ouvir que sua ajuda não foi desejada, pergunta o que a pessoa realmente precisa.',
         'Em uma mudança familiar, organiza apoio prático e também reserva tempo para cuidar de si.',
         'Contribui para despesas essenciais do grupo dentro de um orçamento que preserve suas necessidades.',
         'Acolhe alguém em dificuldade, pergunta como pode ajudar e encaminha a outros apoios quando necessário.'],
        'Antes de ajudar, verifique se a ajuda foi solicitada, se cabe nos seus limites e se preserva a autonomia da outra pessoa.',
        'Cuido com amor, respeito as diferenças e não esqueço de mim.'),
    7: perfil_missao(
        'Investigar, compreender e ensinar',
        'Sua vocação simbólica é buscar sabedoria por estudo, pesquisa, silêncio e reflexão, compartilhando o que aprende. Buscar a essência significa investigar causas, valores e significados além das aparências. A introspecção é observar pensamentos e sentimentos para conhecer a si mesmo.',
        'Discernimento, observação, rigor, humildade intelectual, reflexão e intuição entendida como impressão a examinar.',
        'Estuda com profundidade, distingue fatos de crenças e explica descobertas com respeito às diferentes experiências.',
        'Pode se isolar, tornar-se autoritário sobre o que conhece, exigir perfeição ou desprezar necessidades materiais e sociais.',
        'Ser educador em essência: tornar o conhecimento útil e compreensível, mesmo fora de uma sala de aula.',
        'Pesquisa, ciência, educação, filosofia, análise técnica e estudos espirituais, conforme os interesses pessoais.',
        ['Investiga a causa de uma falha, registra evidências e compartilha a solução para que a equipe aprenda.',
         'Explica ao parceiro por que precisa de silêncio e reserva tempo para conversar e ouvir.',
         'Compartilha uma descoberta com familiares em linguagem acessível, sem exigir que tenham o mesmo interesse.',
         'Ao ser questionado, verifica os argumentos e admite quando ainda não possui uma resposta.',
         'Pesquisa as causas de um imprevisto e define um limite para a análise antes de agir.',
         'Avalia contratos e alternativas com cuidado, sem negligenciar o orçamento cotidiano por estar concentrado nos estudos.',
         'Orienta alguém a encontrar fontes confiáveis e a desenvolver entendimento próprio, sem oferecer certezas infundadas.'],
        'Cultive estudo e reflexão, mas estabeleça momentos para compartilhar descobertas e manter vínculos. Examine intuições antes de agir.',
        'Busco a sabedoria e compartilho conhecimento com humildade.'),
    8: perfil_missao(
        'Prosperar com justiça e generosidade',
        'Sua vocação simbólica é organizar recursos, produzir resultados materiais e exercer autoridade com justiça. Justiça da consciência significa avaliar se uma decisão é honesta e respeitosa, além de simplesmente verificar se é permitida pela lei.',
        'Disciplina, persistência, senso de justiça, generosidade e capacidade de organização.',
        'Administra recursos com transparência, remunera contribuições de forma justa e busca soluções produtivas em vez de disputas de poder.',
        'Pode transformar dinheiro em medida de valor pessoal, insistir em conflitos improdutivos ou distribuir benefícios de forma injusta.',
        'Usar prosperidade e influência para ampliar oportunidades, remunerar com justiça e sustentar projetos úteis.',
        'Administração, negócios, propriedades, direito, serviço público e gestão de recursos.',
        ['Distribui orçamento com critérios claros e reconhece o esforço da equipe ao avaliar resultados.',
         'Negocia objetivos financeiros do casal como parceria, sem usar renda ou posição para impor decisões.',
         'Organiza as contas familiares e reserva recursos para responsabilidades comuns de maneira transparente.',
         'Ao enfrentar uma disputa profissional, procura uma negociação justa em vez de gastar energia para vencer a discussão.',
         'Com uma perda de recursos, reorganiza prioridades e comunica decisões aos afetados.',
         'Busca progresso econômico com planejamento, mantendo compromissos e considerando a distribuição dos ganhos.',
         'Pode oferecer recursos, capacitação ou acesso a oportunidades, respeitando a dignidade de quem recebe.'],
        'Inclua critérios éticos e humanos ao avaliar resultados. Revise como recursos, responsabilidades e reconhecimento são distribuídos.',
        'Transformo prosperidade e autoridade em oportunidades justas.'),
    9: perfil_missao(
        'Transformar experiência em sabedoria e compaixão',
        'Sua vocação simbólica é aprender com as experiências vividas e transformar esse aprendizado em orientação e serviço à humanidade. A universalidade significa reconhecer necessidades humanas além do círculo pessoal. A imagem de irmão mais velho é a de quem aconselha e ampara, não uma posição de superioridade.',
        'Generosidade, compaixão, tolerância, compromisso com a verdade e equilíbrio emocional.',
        'Aprende com vivências diversas, oferece orientação sem esperar recompensa e mantém condições emocionais para ajudar efetivamente.',
        'Pode absorver sofrimento alheio, esquecer suas necessidades ou supor que sabe o que é melhor para todos.',
        'Compartilhar sabedoria adquirida na vida, ampliar a solidariedade e orientar pessoas sem apagar sua própria história.',
        'Educação, aconselhamento dentro de sua competência, voluntariado, projetos humanitários e iniciativas culturais.',
        ['Compartilha aprendizados de um projeto difícil para que outros evitem os mesmos erros.',
         'Conversa sobre causas que considera importantes e protege o tempo e a atenção dedicados ao parceiro.',
         'Ensina respeito a diferentes culturas e realidades sem descuidar das necessidades dos familiares.',
         'Ao enfrentar divergências de valores, procura compreender a história do outro e preserva limites.',
         'Reflete sobre o aprendizado de uma perda ou mudança e identifica o que pode fazer no presente.',
         'Destina uma parte possível de seus recursos a iniciativas solidárias sem comprometer a própria segurança financeira.',
         'Escuta uma pessoa em sofrimento e oferece apoio concreto, em vez de apenas sofrer junto ou assumir tudo por ela.'],
        'Transforme experiências em lições compartilháveis. Estabeleça limites para a ajuda e preserve sua vida emocional, familiar e financeira.',
        'Transformo o que vivo em sabedoria que pode beneficiar outras pessoas.'),
    11: perfil_missao(
        'Cultivar fé, inspirar e conciliar diferenças',
        'Sua vocação simbólica é desenvolver confiança em seus ideais e alinhar projetos pessoais ao crescimento espiritual. Fé, neste material, não exige religião: é confiança na vida, nos propósitos e na capacidade de seguir adiante. Harmonizar opostos é buscar acordos entre perspectivas diferentes, sem apagar divergências.',
        'Fé, diplomacia, imparcialidade, comunicação, justiça e capacidade de inspirar.',
        'Comunica ideais com clareza, examina suas intuições, facilita diálogos e procura resolver mágoas com respeito.',
        'Pode apegar-se a uma visão idealizada, guardar ressentimentos, supor que a intuição basta ou esquecer questões práticas.',
        'Inspirar mudanças por meio da palavra, do exemplo e da capacidade de aproximar grupos com interesses diferentes.',
        'Oratória, educação, liderança comunitária, projetos sociais, atividades políticas ou religiosas, conforme escolha pessoal.',
        ['Apresenta uma visão para um projeto e busca um acordo entre colegas com prioridades diferentes.',
         'Expõe seus valores ao parceiro e acolhe diferenças de crença sem tentar convencê-lo a qualquer custo.',
         'Em uma discórdia familiar, ouve os lados envolvidos e sugere uma conversa justa, sem impor reconciliação.',
         'Ao receber uma crítica a seus ideais, verifica o conteúdo e procura resolver o desconforto antes que vire ressentimento.',
         'Quando um plano falha, mantém o propósito e revisa suas hipóteses para encontrar outra forma de agir.',
         'Planeja recursos para projetos significativos e considera também despesas essenciais e compromissos.',
         'Ajuda alguém a recuperar confiança e considerar novas perspectivas, sem prometer resultados nem substituir apoio profissional.'],
        'Pratique oratória, escuta imparcial e verificação de intuições. Converta cada ideal importante em uma ação possível e observável.',
        'Confio em meus propósitos e inspiro pela palavra, pela justiça e pelo exemplo.'),
    22: perfil_missao(
        'Construir soluções de benefício coletivo',
        'Sua vocação simbólica é unir idealismo e praticidade para concluir projetos capazes de beneficiar pessoas e o planeta. Visão em larga escala significa considerar efeitos de longo prazo e a possibilidade de ampliar uma solução. Renúncia significa abrir mão de conveniências quando necessário, sem exigir o abandono da própria saúde ou dos vínculos.',
        'Altruísmo, paciência, tolerância, dedicação, sabedoria, responsabilidade e senso prático.',
        'Traduz grandes objetivos em etapas, reúne colaboradores, acompanha resultados e mantém critérios éticos ao exercer influência.',
        'Pode assumir responsabilidades excessivas, tornar-se inflexível ou priorizar a dimensão de um projeto em detrimento das pessoas que o realizam.',
        'Criar estruturas, serviços e iniciativas sustentáveis que continuem beneficiando pessoas além da contribuição individual.',
        'Grandes projetos, políticas públicas, organizações sociais, gestão de recursos, negócios e iniciativas ambientais.',
        ['Transforma uma proposta de melhoria coletiva em um projeto com metas, responsáveis e formas de medir os benefícios.',
         'Compartilha planos de longo prazo com o parceiro e protege o espaço para o relacionamento.',
         'Organiza um projeto familiar duradouro sem tratar familiares como subordinados.',
         'Ao receber uma crítica ao projeto, avalia o impacto real sobre as pessoas e ajusta o plano com transparência.',
         'Com uma mudança de condições, reorganiza recursos e etapas para preservar o objetivo coletivo.',
         'Planeja financiamento e manutenção de iniciativas, verifica custos e evita comprometer recursos essenciais em nome de uma visão grandiosa.',
         'Além do apoio imediato a alguém, investiga como criar uma solução replicável para outras pessoas em situação semelhante.'],
        'Comece por uma necessidade real, teste uma solução pequena, avalie resultados e só então amplie. Compartilhe responsabilidades e preserve vínculos.',
        'Transformo grandes ideais em construções úteis, éticas e duradouras.'),
}


def calcular_missao(destino, expressao):
    """Usa os resultados finais; preserva 11 e 22, sem regra especial de 2/4."""
    if destino is None or expressao is None:
        return None
    if destino not in INTERPRETACOES_DESTINO or expressao not in INTERPRETACOES_EXPRESSAO:
        raise ValueError('Destino e Expressão devem ser números finais válidos.')
    soma = destino + expressao
    return dict(destino=destino, expressao=expressao, soma=soma, resultado=reduzir(soma))


def exibir_missao(destino, expressao):
    calculo = calcular_missao(destino, expressao)
    print('\n--- CÁLCULO DA MISSÃO ---')
    if calculo is None:
        print('Missão não calculada: falta o Destino ou a Expressão.')
        return None
    print(f'Destino: {destino}')
    print(f'Expressão: {expressao}')
    print(f'Soma: {destino} + {expressao} = {calculo["soma"]}')
    print(f'Redução: {trilha_reducao(calculo["soma"])}')
    print('Preserva 11 e 22; sem recálculo especial para 2 ou 4.')
    numero = calculo['resultado']
    perfil = INTERPRETACOES_MISSAO[numero]
    print(f'\nNÚMERO DE MISSÃO: {numero}' + (' (número mestre)' if numero in (11, 22) else ''))
    print(f'\n=== MISSÃO {numero} — {perfil["titulo"].upper()} ===')
    for titulo, chave in [('Vocação e propósito', 'vocacao'), ('Virtudes a desenvolver', 'virtudes'),
                          ('Em equilíbrio', 'em_equilibrio'), ('Em desequilíbrio', 'em_desequilibrio'),
                          ('Contribuição para os outros', 'contribuicao'), ('Áreas para explorar', 'areas')]:
        print(f'\n{titulo}:\n{perfil[chave]}')
    print('\n--- COMO PRATICAR A MISSÃO NO COTIDIANO ---')
    for situacao, exemplo in perfil['situacoes'].items():
        print(f'\n{situacao}:\n{exemplo}')
    print(f'\nDesenvolvimento pessoal:\n{perfil["desenvolvimento"]}')
    print(f'\nFrase de identificação:\n{perfil["frase"]}')
    print('\nNota: leitura simbólica; não determina profissão, personalidade ou acontecimentos futuros.')
    return numero


def selecionar_calculo():
    print('======================================')
    print('       NUMEROLOGIA CABALÍSTICA V6')
    print('======================================')
    print('1 - Número de Motivação')
    print('2 - Número de Impressão')
    print('3 - Número de Expressão')
    print('4 - Número de Destino')
    print('5 - Número de Missão')
    print('6 - Todos os números')
    print('0 - Sair')
    while True:
        opcao = input('Selecione uma opção: ').strip()
        if opcao in ('0', '1', '2', '3', '4', '5', '6'):
            return opcao
        print('Opção inválida. Escolha uma opção de 0 a 6.')


def analisar_nome(nome):
    nome = unicodedata.normalize('NFC', nome.strip().upper())
    dados = dict(nome=nome, palavras=nome.split(), vogais=[], consoantes=[],
                 sinais=[], ignorados=[], subtotais=[], caracteres=[])
    for palavra in dados['palavras']:
        subtotal = 0
        for caractere in palavra:
            categoria, valor = categorizar(caractere)
            dados['caracteres'].append((caractere, categoria, valor))
            if categoria == 'vogal':
                dados['vogais'].append(valor)
                subtotal += valor
            elif categoria == 'consoante':
                dados['consoantes'].append(valor)
            elif categoria == 'sinal':
                dados['sinais'].append(valor)
            else:
                dados['ignorados'].append(caractere)
        dados['subtotais'].append((palavra, subtotal))
    return dados


def exibir_resumo(dados):
    print('\n--- VALORES POR CARACTERE ---')
    for caractere, categoria, valor in dados['caracteres']:
        print(f'{caractere}: {valor if valor is not None else "—"} ({categoria})')
    print('\n--- RESUMO DO NOME ---')
    print(f"Nome: {dados['nome']}")
    print(f"Palavras: {len(dados['palavras'])}")
    print(f"Letras válidas: {len(dados['vogais']) + len(dados['consoantes'])}")
    for chave in ('vogais', 'consoantes'):
        valores = dados[chave]
        print(f'Total de {chave}: {len(valores)}')
        print(f'Soma das {chave}: {" + ".join(map(str, valores)) or "0"} = {sum(valores)}')
    print(f"Soma de todas as letras: {sum(dados['vogais']) + sum(dados['consoantes'])}")
    print(f"Soma dos sinais isolados (fora dos cálculos): {sum(dados['sinais'])}")
    if dados['ignorados']:
        print(f"Caracteres não mapeados (ignorados): {', '.join(dados['ignorados'])}")


def calcular_motivacao(dados):
    if not dados['vogais']:
        return None
    soma = sum(dados['vogais'])
    inicial = reduzir(soma)
    parciais = [(p, v, reduzir(v)) for p, v in dados['subtotais']] if inicial in (2, 4) else []
    resultado = reduzir(sum(r for _, _, r in parciais)) if parciais else inicial
    return dict(soma=soma, inicial=inicial, parciais=parciais, resultado=resultado)


def calcular_impressao(dados):
    if not dados['consoantes']:
        return None
    soma = sum(dados['consoantes'])
    return reduzir(soma, preservar_mestres=False)


def exibir_motivacao(dados):
    calculo = calcular_motivacao(dados)
    print('\n--- CÁLCULO DA MOTIVAÇÃO ---')
    if calculo is None:
        print('Nenhuma vogal válida encontrada. Motivação não calculada.')
        return None
    print(f"Resultado inicial: {calculo['soma']} -> {calculo['inicial']}")
    if calculo['parciais']:
        print('Regra especial: 2 ou 4. Recálculo por palavra:')
        for palavra, subtotal, parcial in calculo['parciais']:
            print(f'{palavra}: {subtotal} -> {parcial}')
        valores = [r for _, _, r in calculo['parciais']]
        print(f'Nova soma: {" + ".join(map(str, valores))} = {sum(valores)}')
    else:
        print('Regra especial: não aplicada.')
    resultado = calculo['resultado']
    print(f'\nNÚMERO DE MOTIVAÇÃO: {resultado}')
    exibir_interpretacao(resultado)
    return resultado


def exibir_impressao(dados):
    resultado = calcular_impressao(dados)
    print('\n--- CÁLCULO DA IMPRESSÃO ---')
    if resultado is None:
        print('Nenhuma consoante válida encontrada. Impressão não calculada.')
        return None
    soma = sum(dados['consoantes'])
    print(f'Soma das consoantes: {soma}')
    print('Redução obrigatória a um algarismo (inclusive 11 e 22):')
    etapa = soma
    while etapa > 9:
        digitos = [int(d) for d in str(etapa)]
        etapa = sum(digitos)
        print(f'{" + ".join(map(str, digitos))} = {etapa}')
    print(f'\nNÚMERO DE IMPRESSÃO: {resultado}')
    perfil = INTERPRETACOES_IMPRESSAO[resultado]
    print(f"\n=== IMPRESSÃO {resultado} — {perfil['titulo'].upper()} ===")
    campos = [('Imagem externa', 'imagem_externa'),
              ('Características percebidas', 'caracteristicas'),
              ('Impressão construtiva', 'em_equilibrio'),
              ('Possíveis interpretações desfavoráveis', 'em_desequilibrio'),
              ('Estilo e apresentação pessoal (associação simbólica)', 'estilo')]
    for titulo, chave in campos:
        print(f'\n{titulo}:\n{perfil[chave]}')
    print('\n--- COMO OS OUTROS PODEM PERCEBER VOCÊ ---')
    for situacao, exemplo in perfil['situacoes'].items():
        print(f'\n{situacao}:\n{exemplo}')
    print(f"\nDesenvolvimento pessoal:\n{perfil['desenvolvimento']}")
    print(f"\nFrase que sintetiza a impressão:\n{perfil['frase']}")
    print('\nNota: leitura simbólica, não uma avaliação psicológica ou previsão de comportamento.')
    return resultado


def main():
    opcao = selecionar_calculo()
    if opcao == '0':
        return

    dados = None
    data = None
    if opcao in ('1', '2', '3', '5', '6'):
        while True:
            dados = analisar_nome(input('Digite o nome completo: '))
            if dados['vogais'] or dados['consoantes']:
                break
            print('Nenhuma letra válida encontrada. Tente novamente.')
    if opcao in ('4', '5', '6'):
        data = solicitar_data()
    if dados is not None:
        exibir_resumo(dados)
    motivacao = exibir_motivacao(dados) if opcao in ('1', '6') else None
    impressao = exibir_impressao(dados) if opcao in ('2', '6') else None
    expressao = exibir_expressao(dados) if opcao in ('3', '6') else None
    destino = exibir_destino(data) if opcao in ('4', '6') else None
    if opcao == '5':
        # Calcula os componentes sem imprimir as interpretações completas.
        e = calcular_expressao(dados)
        expressao = e['resultado'] if e is not None else None
        destino = calcular_destino(data)['resultado']
        if e is not None and e['metodo2'] is not None and e['metodo2']['resultado'] != expressao:
            print('ATENÇÃO: métodos de Expressão divergentes; a Missão usa o método 1 (soma direta).')
    missao = exibir_missao(destino, expressao) if opcao in ('5', '6') else None
    if opcao == '6':
        print('\n=== SÍNTESE DOS RESULTADOS ===')
        for nome, numero, perfis in [
            ('Motivação', motivacao, INTERPRETACOES),
            ('Impressão', impressao, INTERPRETACOES_IMPRESSAO),
            ('Expressão', expressao, INTERPRETACOES_EXPRESSAO),
            ('Destino', destino, INTERPRETACOES_DESTINO),
            ('Missão', missao, INTERPRETACOES_MISSAO),
        ]:
            print(f"{nome} {numero}: {perfis[numero]['titulo']}" if numero is not None else f'{nome}: não calculado.')
        print('Motivação: desejo interior; Impressão: imagem percebida; Expressão: forma de agir; Destino: caminho e aprendizados; Missão: vocação e contribuição.')
        print('Os números podem ser diferentes sem significar contradição na personalidade.')


if __name__ == '__main__':
    main()
