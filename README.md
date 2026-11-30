<div align="center">

# Numerologia Cabalística e Hermética

**Mapa numerológico gratuito com interpretações aprofundadas, exemplos práticos e PDF. Sem cadastro e sem e-mail.**

![Versão](https://img.shields.io/badge/vers%C3%A3o-9-24463B)
![HTML](https://img.shields.io/badge/HTML-CSS-JavaScript-C7A56C)
![Python](https://img.shields.io/badge/Python-refer%C3%AAncia-3776AB)
![Idioma](https://img.shields.io/badge/idioma-PT--BR-24463B)
![Execução](https://img.shields.io/badge/execu%C3%A7%C3%A3o-local-24463B)

[Como utilizar](#como-utilizar) · [Funcionalidades](#funcionalidades) · [Metodologia](METODOLOGIA.md) · [Relatórios](#relatórios-e-pdf)

</div>

---

## Sobre o projeto

Uma aplicação web independente para estudo e consulta de Numerologia Cabalística e Hermética. A partir do nome de nascimento, da data de nascimento e da data de consulta, o sistema calcula indicadores numerológicos, apresenta suas interpretações e permite acompanhar a memória de cálculo.

A proposta é combinar profundidade de leitura, simplicidade de uso e transparência matemática: não apenas mostrar o resultado, mas explicar como ele foi obtido. Todos os módulos disponíveis, suas interpretações e os relatórios em PDF são gratuitos e não exigem cadastro, login ou e-mail.

## Funcionalidades

| Módulo | O que apresenta |
| --- | --- |
| Motivação | Desejos e valores interiores, a partir das vogais do nome. |
| Impressão | Imagem externa percebida pelos outros, a partir das consoantes. |
| Expressão | Características, talentos e formas de expressão, a partir do nome completo. |
| Destino | Trajetória simbólica associada à data de nascimento. |
| Missão | Integração dos resultados de Expressão e Destino. |
| Ano pessoal | Ciclo simbólico anual, com referência no aniversário. |
| Triângulo da Vida | Visualização das somas sucessivas dos valores do nome. |
| Sequências numéricas | Identificação de repetições consecutivas no triângulo. |

- Oito módulos com cálculo automático, sem preenchimento manual de resultados ou modo experimental.
- Interpretações dos cinco números fundamentais, com exemplos cotidianos, equilíbrio, desequilíbrio e sugestões de reflexão.
- Tratamento de acentos, números mestres e regras especiais conforme cada cálculo.
- Interface responsiva, seleção de análises e memória de cálculo.
- Relatórios completos ou resumidos, preparados para papel A4 e PDF.

## Acesso online

- [Calculadora de numerologia cabalística gratuita](https://erikasrcastro.github.io/numerologia-cabalistica/)
- [Como calcular numerologia cabalística: tabela e passo a passo](https://erikasrcastro.github.io/numerologia-cabalistica/como-calcular-numerologia-cabalistica/)

## Como utilizar

### Pelo navegador

1. Baixe este repositório em **Code → Download ZIP** e extraia os arquivos.
2. Abra o arquivo `index.html` em um navegador moderno.
3. Informe o nome completo de nascimento e, quando necessário, a data de nascimento e a data de consulta.
4. Selecione a análise desejada e consulte os resultados.

Não é necessário criar conta, instalar dependências ou iniciar um servidor.

### Para desenvolvimento local

```bash
git clone https://github.com/erikasrcastro/numerologia-cabalistica.git
cd numerologia-cabalistica
python3 -m http.server 8000
```

Acesse [http://localhost:8000](http://localhost:8000). O servidor local é opcional.

### Implementação de referência em Python

```bash
python3 numerologia_referencia.py
```

O script de referência contém os cinco números fundamentais. A interface web executa sua própria implementação em JavaScript; Python não é um backend obrigatório.

## Relatórios e PDF

Na análise gerada, selecione **Imprimir / PDF**:

| Opção | Conteúdo |
| --- | --- |
| Completo | Resultados e interpretações detalhadas. |
| Resumido | Identificação, resultados e principais significados. |
| Memória de cálculo | Inclusão opcional dos passos matemáticos e do triângulo. |

Na janela de impressão do navegador, escolha uma impressora ou **Salvar como PDF**. O layout foi preparado para A4, sem os menus e controles da interface.

## Arquitetura

```text
numerologia-cabalistica/
├── index.html                  # Aplicação web autossuficiente
├── numerologia_referencia.py   # Implementação de referência
├── METODOLOGIA.md              # Fórmulas, fontes e limitações
├── como-calcular-numerologia-cabalistica/ # Guia estático
├── sitemap.xml                # URLs para indexação
├── README.md                  # Guia do projeto
└── .gitignore                 # Arquivos locais excluídos
```

**Tecnologias:** HTML5, CSS, JavaScript e Python 3 (biblioteca padrão).

Os cálculos da aplicação são executados no navegador. A aplicação não exige API, banco de dados ou cadastro. Evite compartilhar relatórios com informações pessoais sem autorização.

## Metodologia e rastreabilidade

O projeto busca respeitar a tradição cabalística e hermética estudada na formação da IHSA, utilizando materiais de referência e publicações públicas de Daniél Fidélis / Alquimia Operativa. A procedência integral dos cinco cálculos fundamentais não foi validada independentemente pela IHSA; os critérios e limites constam em [METODOLOGIA.md](METODOLOGIA.md).

Novos módulos somente devem ser incluídos quando tiverem fórmula fundamentada, exceções documentadas, cálculo automático e exemplos verificáveis. Não são utilizadas funcionalidades de registro manual como substituto de fórmulas desconhecidas.

Referências públicas:
- [Ano Pessoal](https://alquimiaoperativa.com/ano-pessoal-numerologia-cabalistica/)
- [Sequências negativas](https://alquimiaoperativa.com/sequencias-negativas-numerologia/)
- [Formação em Numerologia Cabalística e Hermética](https://alquimiaoperativa.com/treinamento-numerologia-cabalistica/)

## Publicação estática

O GitHub Pages está habilitado para este repositório. A aplicação e o guia são páginas estáticas, com URLs canônicas, metadados de busca e compartilhamento, dados estruturados e [sitemap.xml](sitemap.xml). A publicação de cada commit depende da implantação do GitHub Pages.

## Contribuições

Sugestões e relatos de erros podem ser enviados pelas [Issues](https://github.com/erikasrcastro/numerologia-cabalistica/issues). Para questões metodológicas, inclua a referência da regra, um exemplo de entrada e o resultado esperado, sem dados pessoais de terceiros.

## Aviso

A numerologia é uma prática simbólica de estudo e reflexão, não uma avaliação psicológica cientificamente validada nem uma previsão garantida de acontecimentos. Este é um projeto independente, sem afiliação, certificação ou endosso oficial da IHSA.

Os materiais didáticos originais não fazem parte do repositório. Os textos interpretativos são adaptações e exemplos elaborados para a aplicação; os direitos de terceiros permanecem reservados. A visibilidade pública do repositório não implica concessão automática de uma licença de redistribuição.

---

<div align="center">

Desenvolvido por [@erikasrcastro](https://github.com/erikasrcastro).

**Tecnologia, simbolismo e autoconhecimento.**

</div>

## Biblioteca pública e recursos para agentes

- [53 interpretações e 371 exemplos](https://erikasrcastro.github.io/numerologia-cabalistica/significado-dos-numeros/)
- [Documentação para agentes](https://erikasrcastro.github.io/numerologia-cabalistica/agentes/)
- [Manifesto](dados/manifest.json), [interpretações JSON](dados/interpretacoes.json) e [módulo local](dados/calculadora.mjs)
- [SEO e Search Console](SEO.md) · [AdSense e consentimento](ADSENSE.md)

O módulo local reaproveita as funções matemáticas da interface. A biblioteca funciona sem JavaScript, e os cálculos não exigem backend nem envio de nome ou data a um serviço remoto.
