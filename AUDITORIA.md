# Auditoria técnica e prioridades orgânicas — 30/11/2026

## Escopo e resultados

- 10 páginas HTML do sitemap: título H1 único no HTML estático, landmark main único, canonical correspondente e IDs estáticos sem duplicação. 9 documentos JSON-LD parseados; política de privacidade não necessita de marcação específica.
- 294 ocorrências de links internos no HTML estático, incluindo âncoras e referências locais: destinos resolvidos na árvore conhecida do projeto, sem referências quebradas encontradas. Isso não substitui teste HTTP de cada URL.
- HTML principal reduzido de 186.214 para aproximadamente 40 mil caracteres ao mover os três scripts de aplicação para dados/aplicacao.js, com defer e possibilidade de cache separado. O peso total inicial não caiu na mesma proporção; o efeito real deve ser medido no navegador.
- Menu mobile agora visível; links de salto, foco visível, alvos interativos maiores, preferência por movimento reduzido e teclado nas abas. Não constitui certificação WCAG 2.2 AA; requer inspeção visual, contraste, zoom/reflow, teclado e leitor de tela.
- Popup de medição compacto e não bloqueante no primeiro acesso; recusa tão acessível quanto aceite, sem preseleção; preferências reabertas em diálogo modal nativo. Cinco cenários simulados de consentimento verificados, sem enviar eventos reais.
- Privacidade: GA4 permanece opt-in; metatag de CSP limita base-uri, object-src e submissão nativa de formulários; política de referrer strict-origin. Não é auditoria de segurança completa; scripts de publicidade permanecem suspensos.
- Módulo local de agentes preservado. Sintaxe dos scripts verificada e três exemplos de cálculo conferidos, incluindo Ana Elias (9,2,11,1,3,1), Maria Bonifacio (Motivação 11) e Ana (Motivação 2 e triângulo 1,5,1 → 6,6 → 3).
- AEO: guia com resposta objetiva em cinco passos, tabela e exceções; página inicial esclarece oferta gratuita integral. Conteúdo estático e manifesto JSON mantidos. llms.txt é auxiliar, não garantia de ranqueamento ou citação.

## Prioridade 1 — aquisição orgânica

| Consulta | URL preferencial |
| --- | --- |
| numerologia cabalística | https://erikasrcastro.github.io/numerologia-cabalistica/ |
| como calcular numerologia cabalística | https://erikasrcastro.github.io/numerologia-cabalistica/como-calcular-numerologia-cabalistica/ |

Meta: disputar top 10 em ambas, depois top 3; não há garantia de posição ou prazo. Search Console: propriedade verificada e solicitações de indexação de oito URLs informadas pela responsável; leitura do sitemap e indexação ainda a confirmar. Acompanhar impressões, cliques, CTR e posição média por consulta e página, separando Brasil e dispositivo. Comparar períodos equivalentes quando houver dados suficientes. Conquistar referências editoriais relevantes (comunidades de estudo, blogs, materiais educacionais) sem compra de links ou spam.

## Critérios de validação pendentes

- PageSpeed Insights mobile e desktop: medir LCP, CLS e diagnósticos de laboratório. Campo (CrUX) depende de volume de visitantes; INP requer interações reais, não pode ser inferido da pontuação Lighthouse. Metas boas no percentil 75: LCP ≤ 2,5 s; INP ≤ 200 ms; CLS ≤ 0,1.
- Acessibilidade: conferir 320 px, zoom 200%/400%, contraste e foco, leitores de tela, diálogos, formulário, PDF.
- Testar deployment e todas as respostas HTTP, Rich Results Test e indexação; auditoria estática não prova aprovação em todos os validadores.
- Validar eventos personalizados somente com tráfego real, conforme orientação da responsável.
- Testar CMP publicitária após aprovação e antes de reativar anúncios.

Referências: https://developers.google.com/search/docs/appearance/core-web-vitals ; https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials ; https://developers.google.com/search/docs/appearance/ai-features ; https://www.w3.org/TR/WCAG22/ .
