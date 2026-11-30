# Medição e consentimento

GA4: G-GM4K1FV13K. Integração direta via gtag.js; o contêiner GTM-PC4JZ7KQ não é carregado para evitar disparos duplicados ou tags não auditadas. Modo básico: sem carregar o Google Analytics até autorização explícita; publicidade negada por padrão. O site inteiro permanece disponível em caso de recusa.

Eventos: page_view, map_generated (formulário com renderização bem-sucedida), interpretation_viewed (clique em aba/cartão), print_requested (solicitação, não confirmação de PDF), calculation_viewed (visibilidade da seção), library_viewed, agent_docs_viewed, guide_viewed. Parâmetros próprios: categoria da página, URL canônica sem query/hash e tipo de análise em lista fechada. Não há envio de campos de nome, datas ou números pessoais pelos eventos próprios. GA4 pode coletar identificadores técnicos/pseudônimos.

Antes de validar a coleta no painel: desativar Medição otimizada do fluxo Web, coleta de dados fornecidos pelo usuário, Google Signals e personalização de anúncios. Não adicionar o mesmo GA4 ao GTM. Revisar destinos vinculados à Google tag e desativar tags publicitárias; não usar cross-domain. Testar com Tag Assistant/DevTools: recusa sem rede Google Analytics; autorização, page_view e eventos; revogação e recarga; ausência de valores pessoais nas requisições. Eventos aparecem no Tempo real após teste consentido. Não marcar print_requested como PDF concluído.

A mensagem europeia do AdSense está publicada no painel conforme confirmação da responsável, mas seu script permanece suspenso até aprovação, integração e teste do consentimento de anúncios. A escolha de Analytics não autoriza publicidade.

Referência: https://developers.google.com/tag-platform/security/guides/consent?consentmode=basic

## Interface de consentimento

Popup compacto e não bloqueante no primeiro acesso; escolhas equivalentes e explícitas, sem aceite pré-selecionado. Fechar equivale a recusar. A reabertura pelo controle de preferências usa diálogo modal nativo com foco no título. A preferência anterior permanece válida. O popup não ocupa espaço no fluxo da página e é ocultado na impressão. Eventos e configuração GA4 preservados.

## Compartilhamento e exportações

Story PNG 1080×1920: módulo `dados/stories.mjs` importado apenas após clicar em Criar cartão, com números calculados do mapa atual e sem nome/data. Compartilhamento de arquivo por Web Share API quando disponível, com fallback para download. Link público e QR fixos, sem identificador individual. QR do relatório aponta para campanha `utm_source=pdf&utm_medium=qr&utm_campaign=mapa_numerologico`; a medição só preserva essa sequência exata de parâmetros, descartando outras queries e fragmentos. Não envia nada ao Analytics antes de consentimento. Eventos `story_requested`, `story_download_requested`, `story_share_requested` e `share_requested` registram intenção, não publicação confirmada. O PDF continua incondicionalmente disponível. Nenhuma tag ou biblioteca externa foi adicionada. OG PNGs (1200×630): home, guia e biblioteca; cinco páginas temáticas reutilizam imagem da biblioteca. Plataformas sociais podem manter previews em cache; não há preview individual dinâmico. Validação visual do Story/PDF no navegador e eventos com tráfego real continuam pendentes.

## Cartões por dimensão — revisão editorial

53 cartões específicos (Motivação, Impressão, Expressão, Destino e Missão), com frases aspiracionais adaptadas dos campos `frase` e `em_equilibrio` da biblioteca e três qualidades associadas. Apenas dimensões efetivamente calculadas aparecem na seleção. O número é usado somente na lógica interna para selecionar a interpretação; não é exibido na imagem, na legenda, no texto alternativo ou no nome do arquivo. O texto é protagonista. Geração local, PNG 1080×1920, QR público, sem nome ou datas. Não constitui avaliação de personalidade ou promessa de características. Os eventos GA4 não recebem a dimensão escolhida, o número ou a frase do cartão. A impressão gratuita continua independente.
