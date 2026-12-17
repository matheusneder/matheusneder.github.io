# Plano de ajustes do currículo, do site e dos perfis

Plano para revisar o currículo ([`cv/`](../cv/), em português e inglês), o site e os perfis registrados em [`perfis.md`](perfis.md), a partir de uma avaliação automatizada do currículo e de uma revisão própria do conteúdo.

- **Data:** 2026-12-17.
- **Base:** avaliação do PDF em inglês feita por uma ferramenta de IA de revisão de currículos (o relatório não fica no repositório), somada à leitura dos dois currículos, das duas páginas do site, do [`llms.txt`](../llms.txt) e de [`perfis.md`](perfis.md).
- **Situação:** etapa 0 (confirmações) concluída em 2026-12-17; etapa 1 (site e currículos) publicada em 2026-12-17 ([#12](https://github.com/matheusneder/matheusneder.github.io/pull/12)); etapa 2 (portais) concluída em 2026-12-17; etapa 3 pendente. Ao concluir, registrar o resultado em [`perfis.md`](perfis.md) e no [README](../README.md) e apagar este arquivo.

> O repositório é público: valem aqui as mesmas restrições de [`perfis.md`](perfis.md) (sem telefone, e-mail, candidaturas, preferências de vaga e afins).

## Decisões do titular

Tomadas em 2026-12-17, antes de escrever este plano.

| Tema | Decisão | Consequência |
| --- | --- | --- |
| Formato do currículo | Duas páginas, versão única, nos dois idiomas | Hoje cada PDF tem 5 páginas. Saem detalhes dos cargos antigos e das seções secundárias; o site e o LinkedIn passam a ser as fontes detalhadas |
| Componente de SQL da TOTVS | Só na descrição do cargo da TOTVS | Os resumos (currículo, site, LinkedIn, MyGreenhouse, Indeed) destacam a trajetória em bancos, a modernização de sistemas legados e a arquitetura de nuvem |
| Métricas | Nenhum número novo | Texto qualitativo, mais direto e sem expressões vagas. Os fatos já publicados (mais de 20 anos, períodos, "maior plataforma de e-learning do Brasil até 2017") continuam |
| Nome no currículo | "Matheus Neder" no topo, o mesmo do site e dos perfis | O nome completo (Matheus Villela Neder Issa) fica numa linha menor, logo abaixo |

## Avaliação do feedback

| Ponto do feedback | Avaliação | Como fica |
| --- | --- | --- |
| Trocar o texto corrido por bullets em todos os cargos (prioridade 1) | Adotar | Cada cargo com uma frase de contexto e de 2 a 4 bullets, o formato que o site já usa. O texto parte do site, que é a fonte de verdade, adaptado para a primeira pessoa |
| Reduzir para 1 a 2 páginas | Adotar | Duas páginas; uma cortaria demais para mais de 20 anos de carreira. Veja a [estrutura-alvo](#estrutura-alvo) |
| Resultados mensuráveis (equipe, sistemas migrados, usuários, prazos) | Não adotar | Decisão do titular. Fica a ideia por trás: cada bullet diz o que mudou, sem adjetivos de efeito e sem afirmar o que não se pode demonstrar |
| Sobreposição entre Itaú e Banco Mercantil, com o rótulo "(Contract)" no Itaú | Adaptar | O rótulo só entra se for verdade. A sobreposição aparente vem de o Itaú ter mês e o Mercantil só ter ano: mês e ano nos quatro cargos desde 2017 (o LinkedIn já os tem) resolvem |
| Os dois cargos autônomos de 2003 a 2009 parecem duplicados | Adaptar | Juntar em um item só, como o site já faz, em vez do rótulo sugerido |
| Advérbios vazios ("significantly improving", "directly supporting") | Adotar e ampliar | Há mais frases de enchimento; veja a [lista](#frases-a-remover) |
| Resumo profissional em 3 linhas, começando pela especialização | Adotar a forma, não o texto | O texto sugerido exagera ("Brazil's largest financial institutions and ERP vendors", "Deep expertise") e usa o componente da TOTVS como gancho, contra a decisão acima. Veja o [rascunho](#rascunho-do-resumo) |
| Habilidades legadas (VB6, ASP clássico, PHP-GTK, COM+, Clojure) | Adotar com ressalva | Competências agrupadas por área, como no site, abrindo pela stack atual. Saem do currículo, entre outras, VB6, ASP clássico, PHP-GTK, COM+, Win32, HC08 e GTKmm. Clojure não é legado: vai para a linha "Também trabalhei com". No site, a linha "Também trabalhou com" fica como está, porque conhecer tecnologia legada conta a favor em modernização |
| CONAB e AHMG sem descrição | Adaptar | Uma seção "Início de carreira" com uma linha por cargo, como no site, em vez de bullets inventados. Se o titular lembrar, cada linha ganha a tecnologia e a tarefa principal |
| Localização no bloco de contato | Adotar | "Belo Horizonte, MG" no currículo e também no site, que hoje só cita a cidade de passagem. A lista de verificações de ATS do relatório aprova "Location in header", o que contradiz este item; o item está certo |
| Textos sugeridos para a TOTVS | Não adotar | Acrescentam afirmações que o texto original não faz, como "higher accuracy than rule-based approaches" e "reducing customer infrastructure costs" |

As verificações de ATS sem alerta (PDF com texto, uma coluna, seções padrão, formato de data, cabeçalho) confirmam que a geração atual do PDF, com fontes estáticas, funciona. No máximo o cabeçalho pede um ajuste de CSS em [`scripts/build_cv.py`](../scripts/build_cv.py).

## Constatações próprias

### Autoria divergente

A mesma conquista aparece com graus diferentes de responsabilidade no site e no currículo, e às vezes dentro do próprio site. O verbo escolhido vale em todos os lugares: site, currículos e portais.

**Resolvido na [etapa 0](#etapa-0-confirmações-do-titular):** o titular conduziu as quatro, então vale o verbo forte em todas ("reformulou", "definiu", "adotou"; "redesigned", "set up", "adopted"). O que muda: Itaú no site e nos portais ("Participou da reformulação" passa a "Reformulou"); comissionamento no "Sobre" do site ("participou da reformulação", "helped redesign"); "Helped adopt" no site em inglês; e os quatro itens no currículo.

| Conquista | Site | Currículo |
| --- | --- | --- |
| Arquitetura de oferta de crédito (Itaú) | "Participou da reformulação"; "Worked on redesigning" | "Fui responsável pela reformulação"; "I was responsible for redesigning" |
| Serviços de comissionamento com Kafka (Olé) | Experiência: "Reformulou", "Redesigned". Sobre: "participou da reformulação", "helped redesign" | "Contribuí para a reformulação"; "Contributed to redesigning" |
| Processo com revisão de código e testes (Olé) | "Definiu"; "Set up" | "Contribuí para a definição"; "Helped design" |
| Tecnologias de código aberto (Mercantil) | "Adotou" em português; "Helped adopt" em inglês | "Adoção de"; "Adopting" |

### Outras constatações

1. **Currículo em inglês:** "Analyst Developer" (WebAula e AHMG) é tradução literal; o site e o LinkedIn em inglês usam "Software Developer". "Companhia Nacional do Abastecimento" deve ser "de Abastecimento" (o LinkedIn em português tem o mesmo erro). "S/A" e "S.A." podem sair dos nomes das empresas, como no site.
2. **Primeira pessoa explícita:** quase toda frase do inglês começa com "I". O padrão de currículo é a primeira pessoa implícita, com o verbo no início ("Led", "Designed"; "Liderei", "Defini"). A regra de primeira pessoa de [`perfis.md`](perfis.md) continua, com esse ajuste.
3. **Cabeçalho incompleto:** abaixo do nome só há contatos, sem título profissional, sem localização e sem o endereço do site.
4. **Lacuna aparente de 2009 a 2012:** a iniciação científica (2010 a 2011) fica numa seção à parte. Como item de "Início de carreira", ela preenche o intervalo, como já acontece no LinkedIn.
5. **Competências no fim:** a lista vem depois de Idiomas e mistura tecnologias atuais e antigas sem ordem. Um bloco curto logo após o resumo ajuda a leitura rápida e a busca por palavra-chave.
6. **Formação complementar de pouco peso para o nível sênior** (Yellow Belt de 8 horas e um programa de 2009): sai do currículo e continua no site e nos perfis.
7. **MyGreenhouse com currículo antigo:** o PDF anexado é uma versão em português anterior às atualizações de novembro, num portal em inglês. É a correção de maior efeito entre os perfis.
8. **`llms.txt` e README** apresentam o currículo como a fonte mais detalhada. Com duas páginas, deixa de ser.
9. **Site:** "Preparou treinamentos" (Olé, em português) diverge de "Gave internal training sessions" e de "Ministrei"; o certo é "Ministrou". O JSON-LD não tem localização.
10. **Contexto das empresas no inglês (opcional):** quem lê de fora do Brasil não conhece TOTVS, Banco Mercantil ou Olé Consignado. Uma descrição neutra, sem superlativo nem número (por exemplo, "Brazilian enterprise software company"), conferida na fonte oficial de cada empresa, ajuda.

## 1. Currículo (`cv/`, PT e EN)

### Estrutura-alvo

Cabeçalho em inglês (o português segue igual, com "Especialista em Engenharia e Arquitetura de Software · Belo Horizonte, MG, Brasil"):

```markdown
# Matheus Neder

Matheus Villela Neder Issa  
Software Engineering and Architecture Specialist · Belo Horizonte, MG, Brazil

- **Website:** [matheusneder.com](https://matheusneder.com/)
- **LinkedIn:** (como hoje)
- **GitHub:** (como hoje)
- **Email:** (como hoje)
- **Phone:** (como hoje)
```

As duas linhas abaixo do nome ficaram em parágrafos separados, sem depender de espaços no fim da linha: o CSS de [`scripts/build_cv.py`](../scripts/build_cv.py) mostra o nome completo em cinza (`h1 + p`), o cargo e a cidade em seminegrito (`h1 + p + p`) e os contatos em linha (`h1 + p + p + ul`). O título do PDF, tirado do `#`, passa a ser "Matheus Neder - Curriculum Vitae" e "Matheus Neder - Currículo".

Seções, nesta ordem:

1. **Resumo**, de 3 a 4 linhas (veja o [rascunho](#rascunho-do-resumo)).
2. **Competências principais**, agrupadas como os cartões do site:
   - Arquitetura: arquitetura de soluções, microsserviços, DDD, arquitetura orientada a eventos, modernização de mainframe, CDC.
   - Nuvem, infraestrutura e DevOps: AWS, GCP, Azure, Kubernetes, Docker, Terraform, OpenTelemetry, GNU/Linux, Bash.
   - Mensageria e dados: Apache Kafka, RabbitMQ, SQL Server, PostgreSQL, Oracle, MySQL, Elasticsearch, Apache Solr.
   - Linguagens: C#/.NET, Java, Go, Python, C/C++, JavaScript.
   - IA e práticas de engenharia: Claude Code, Codex, Antigravity, JetBrains Junie, Spec-kit (SDD), TDD, revisão de código, mentoria.
   - Também trabalhei com: ASP.NET MVC e Web API, Entity Framework, NHibernate, Xamarin, Android, Angular, Node.js, Clojure, PHP.
3. **Experiência**: TOTVS, Banco Mercantil, Itaú Unibanco, Olé Consignado e WebAula. Cada cargo com `###` (cargo), linha em negrito (empresa e período em mês e ano), uma frase de contexto, de 2 a 4 bullets e uma linha "Tecnologias" com as mesmas tags do site. O componente de SQL aparece aqui, no cargo da TOTVS, e em nenhum outro lugar do currículo. No Itaú, manter a menção ao trabalho remoto.
4. **Início de carreira**, uma linha por item:
   - Estagiário, CONAB (2012 a 2013);
   - Pesquisador de iniciação científica, PUC Minas (2010 a 2011), com a apresentação no seminário de 2011;
   - Analista Desenvolvedor, AHMG / Hospital Vila da Serra (2007 a 2009), com a frase definida na [etapa 0](#etapa-0-confirmações-do-titular);
   - Programador e administrador de sistemas Linux, autônomo (2003 a 2009): sistemas web em PHP, MySQL e JavaScript para empresas locais e servidores Apache, Postfix e MySQL.
5. **Formação e prêmios**: graduação em Engenharia de Computação (PUC Minas, 2008 a 2020); Destaque Acadêmico (2008 e 2011); ACM ICPC, fase final brasileira (2009), com a redação do site.
6. **Código aberto e palestras**: as contribuições (Kubernetes, documentação do Kubernetes e Prism) em uma ou duas linhas, com os links, e a palestra de 2018.
7. **Idiomas**, em uma linha.

Saem do currículo os parágrafos de reflexão ([lista abaixo](#frases-a-remover)) e a lista "Principais abordagens e tecnologias" do Mercantil, que vira a linha "Tecnologias". Também saem, mas continuam no site ou nos perfis, os clientes dos projetos autônomos, a formação complementar e as tecnologias antigas. Se ainda passar de duas páginas, cortar nesta ordem: a linha "Também trabalhei com", o último bullet do WebAula e a palestra.

**Como ficou na etapa 1:** a primeira versão deu três páginas. Para chegar a duas, saíram a linha "Também trabalhei com", o último bullet do WebAula e o último do Mercantil (apoio às equipes de negócio); Idiomas virou a última linha das competências; a palestra ficou só com o tema e o evento; os links de código aberto mostram só o número do pull request; e as frases do início de carreira e de alguns bullets ficaram mais curtas. A descrição da AHMG no currículo é uma versão resumida da definida na etapa 0; o site usa a frase inteira.

### Regras de redação

- Primeira pessoa implícita, verbo no início: passado nos cargos encerrados, presente no atual.
- Um fato por bullet, com no máximo duas linhas no PDF.
- Sem advérbios e adjetivos de efeito ("significativamente", "inovadora", "robustos") e sem números novos.
- Português e inglês dizem a mesma coisa, com os verbos de autoria definidos na [etapa 0](#etapa-0-confirmações-do-titular).
- Sem travessão. Períodos com hífen e mês abreviado, como no site: "abr 2021 - out 2021", "Apr 2021 - Oct 2021".
- Sem estado civil nem idade; o telefone continua.
- Nomes dos arquivos inalterados: o `llms.txt` e endereços já enviados apontam para eles.

### Frases a remover

| Inglês | Português |
| --- | --- |
| "with a consistent record of successful delivery" | "com um histórico consistente de entregas" |
| "I bring the same commitment and quality to solving routine and urgent day-to-day problems" | "Mantenho o mesmo compromisso com a qualidade na resolução de problemas rotineiros e urgentes do dia a dia" |
| "I work on technical challenges that support continuous learning" | "atuo em desafios técnicos que proporcionam aprendizado contínuo" |
| "an innovative solution" | "uma solução inovadora" |
| "This complex, high-impact initiative combined a system-wide perspective, technological innovation, and change management" | "Essa iniciativa de alta complexidade e impacto combinou visão sistêmica, inovação tecnológica e gestão de mudanças" |
| "This experience strengthened my understanding of enterprise architecture" | "Essa experiência fortaleceu minha visão de arquitetura corporativa" |
| "significantly improving quality and reducing rework" (fica "reducing rework") | "melhorando significativamente a qualidade e reduzindo o retrabalho" (fica "reduzindo o retrabalho") |
| "directly supporting the technical development of engineering teams" | "contribuindo para o desenvolvimento técnico das equipes" |
| "strategic projects that directly affected thousands of users" | "projetos estratégicos que impactaram diretamente milhares de usuários" |
| "robust, functional systems" | "sistemas robustos e funcionais" |
| "This experience built my technical foundation" e "These skills continue to support my work in technology" | "Essa experiência consolidou minha base técnica" e "Esses conhecimentos continuam a apoiar minha atuação em tecnologia" |

### Rascunho do resumo

Sem o componente de SQL e sem números além dos 20 anos. A menção genérica a IA aplicada à engenharia de software é a mesma que o topo do site já faz.

**Inglês:**

> Computer engineer with 20+ years in software development and solutions architecture, much of it at Brazilian banks: Itaú Unibanco, Santander (Olé Consignado) and Banco Mercantil. Designed architectures to move mainframe systems to the public cloud in stages, without interrupting services. Experience with distributed and event-driven systems, Kubernetes, Kafka, AWS and GCP, and with leading and mentoring engineering teams. Currently a Software Engineering Specialist at TOTVS, applying AI to software engineering.

**Português:**

> Engenheiro de computação com mais de 20 anos em desenvolvimento de software e arquitetura de soluções, boa parte em bancos: Itaú Unibanco, Santander (Olé Consignado) e Banco Mercantil. Defini arquiteturas para migrar sistemas de mainframe para a nuvem pública por etapas, sem interromper os serviços. Tenho experiência com sistemas distribuídos e orientados a eventos, Kubernetes, Kafka, AWS e GCP, e com liderança técnica e mentoria de equipes. Atualmente, sou Especialista em Engenharia de Software na TOTVS, aplicando IA à engenharia de software.

### Exemplo de cargo reescrito

O Olé Consignado em inglês, para mostrar o formato, já com as respostas da [etapa 0](#etapa-0-confirmações-do-titular).

```markdown
### Solutions Architect

**Banco Olé Consignado / Santander Brasil | Jun 2017 - Apr 2021**

Led the solutions architecture team at Olé Consignado, then a Santander subsidiary, working on infrastructure modernization and technical decisions for the payroll-loan business.

- Helped roll out one of the first on-premises Kubernetes clusters in Belo Horizonte, to run microservices and support DevOps practices.
- Redesigned the commission services around asynchronous messaging with Apache Kafka, making them easier to scale and trace.
- Set up a development process with regular code reviews and minimum automated test coverage, reducing rework.
- Gave internal training sessions and talks on software engineering, architecture and DevOps.

Technologies: Kubernetes, Apache Kafka, .NET, microservices, DevOps.
```

## 2. Site

O site já está no formato que o feedback pede (contexto e bullets, terceira pessoa, sem advérbios de efeito). As mudanças são de consistência, sempre em [`pt-br/index.html`](../pt-br/index.html) e [`en/index.html`](../en/index.html):

1. **Localização visível** na linha do cargo, no topo, com o `<span>` que o CSS já prevê e hoje não é usado (`.hero .role span`): "Especialista em Engenharia e Arquitetura de Software · Belo Horizonte, MG" e "Software Engineering and Architecture Specialist · Belo Horizonte, Brazil". A grade `.facts` tem três colunas fixas; um quarto item desarrumaria o layout.
2. **Localização no JSON-LD** (`Person`): `homeLocation` com um `Place` e um `PostalAddress` só com cidade, estado e país.
3. **Mês e ano** nos cargos da TOTVS, do Banco Mercantil e do Olé, como o Itaú já tem (`<time datetime="2021-10">out 2021</time>`), com os meses da [etapa 0](#etapa-0-confirmações-do-titular).
4. **Verbos de autoria** conforme a etapa 0, inclusive no parágrafo "Sobre" / "About", e "Ministrou" no lugar de "Preparou" (Olé, em português).
5. **AHMG em "Início de carreira":** a frase da etapa 0, num parágrafo abaixo do título do cargo (hoje os itens dessa lista só têm título).
6. **[`llms.txt`](../llms.txt):** localização nos fatos principais; meses nos cargos; a AHMG no início de carreira; a seção "CV" e o parágrafo de abertura deixam de dizer que o currículo é a fonte mais detalhada ("the most detailed source", "with more detail on each role") e passam a apresentá-lo como um resumo de duas páginas.
7. **Rotina de "Atualizar o conteúdo" do README:** `dateModified` no JSON-LD dos dois idiomas e `lastmod` no `sitemap.xml`.
8. **Opcional:** a cidade na `meta description`.

Ficam como estão: o topo (já sem o componente de SQL), as competências, os projetos, a formação e a seção de música.

## 3. README e `perfis.md`

- [README](../README.md), seção "Currículo": alvo de duas páginas, cargos em bullets e a nova estrutura do cabeçalho (`#` com o nome, parágrafo com nome completo e título, lista de contatos) na frase sobre o que o estilo do PDF pressupõe.
- README, seção "`llms.txt`": tirar a afirmação de que os currículos "trazem o mesmo conteúdo com mais detalhes".
- [`perfis.md`](perfis.md), seção "Fonte de verdade e padrão de texto": registrar as decisões que ficam valendo depois deste plano (currículo de duas páginas em primeira pessoa implícita e em bullets; componente de SQL só no cargo da TOTVS; sem métricas).
- [`perfis.md`](perfis.md), seções dos portais: atualizar cada uma e o histórico, a cada portal editado, e registrar o antes e o depois no arquivo do portal em [`social-history/`](social-history/).

## 4. Perfis nos portais

Os perfis já usam os textos do site (cargos em bullets, terceira pessoa), então mudam bem menos que o currículo. Valem os cuidados de "Como atualizar" de cada portal em [`perfis.md`](perfis.md); no LinkedIn, principalmente "Notificar a rede" desativado e o mês que volta sozinho nos cargos que só têm ano.

| Ordem | Portal | O que muda |
| --- | --- | --- |
| 1 | MyGreenhouse (EN) | Trocar o PDF antigo pelo novo `matheusneder-cv-en.pdf`. Alinhar "About you" (até 500 caracteres) ao novo resumo. Verbos de autoria nos cargos; descrição da AHMG; conferir os meses dos quatro cargos recentes |
| 2 | LinkedIn (PT e EN) | "Sobre": conferir se as primeiras linhas, que aparecem antes de "ver mais", trazem a especialização, os bancos e a nuvem; se não, reescrever só a abertura, sem o componente de SQL. Experiência: verbos de autoria (no português, só o Itaú ainda diverge), "Ministrou" no Olé, descrição da AHMG e "Companhia Nacional de Abastecimento" na CONAB. Opcional: competências em destaque (não alteradas até agora) alinhadas às competências principais do currículo |
| 3 | Glassdoor e Indeed (PT) | Resumo alinhado ao novo resumo. Verbos de autoria e "Ministrou" no Olé. Descrição da AHMG, o que resolve um dos "3 informações incompletas" (a CONAB continua sem descrição, por decisão do titular) |
| 4 | Escavador (PT) | Verbos de autoria e "Ministrou" no texto corrido dos cinco cargos principais. Descrição da AHMG no lugar da frase curta |
| | SoundCloud | Sem mudança: é o perfil de música |

Os dois cargos autônomos continuam separados nos portais, onde cargos simultâneos são comuns; ficam juntos só no currículo e no site. Registrar isso como divergência conhecida em [`perfis.md`](perfis.md).

## Execução

### Etapa 0: confirmações do titular

Concluída em 2026-12-17.

| Item | Resposta |
| --- | --- |
| Verbos de autoria ([tabela](#autoria-divergente)) | O titular conduziu as quatro conquistas: vale o verbo forte em todos os lugares |
| Períodos (lidos do LinkedIn e confirmados) | Olé Consignado / Santander: jun 2017 a abr 2021. Itaú Unibanco: abr 2021 a out 2021. Banco Mercantil: nov 2021 a set 2024. TOTVS: desde out 2024 |
| Itaú e o rótulo "(Contract)" | Sem rótulo. Com os meses, não há sobreposição: o Itaú termina em outubro e o Mercantil começa em novembro de 2021 |
| CONAB | Só cargo e período |
| AHMG | Nova descrição, abaixo |

AHMG / Hospital Vila da Serra (2007 a 2009), a partir do texto do titular ("Atuei na concepção, arquitetura e desenvolvimento de um sistema de gestão hospitalar na modalidade SaaS, utilizando tecnologias web e integrando nativamente os processos de troca eletrônica de informações com operadoras de saúde por meio de web services (padrão TISS/ANS)"). Rascunhos, a ajustar ao tamanho de cada lugar:

- **Currículo em português:** Atuei na concepção, na arquitetura e no desenvolvimento de um sistema de gestão hospitalar oferecido como SaaS, com tecnologias web e troca eletrônica de informações com as operadoras de saúde por web services, no padrão TISS da ANS.
- **Currículo em inglês:** Worked on the design, architecture and development of a SaaS hospital management system built with web technologies, with built-in electronic data exchange with health insurers through web services (TISS, the data exchange standard set by ANS, Brazil's health insurance regulator).
- **Site e portais (terceira pessoa):** "Atuou na concepção..." e "He worked on the design...", com o mesmo conteúdo.

### Etapa 1: site e currículos, num pull request

1. Site (seção 2), nos dois idiomas.
2. Currículos (seção 1), nos dois idiomas, a partir do texto do site.
3. README e `perfis.md` (seção 3, menos as seções dos portais).
4. Verificação: `scripts/check_site.py` sem erros; os dois PDFs do artefato `cv` do workflow com duas páginas cada; texto copiado do PDF na ordem certa (é o que um ATS lê); leitura lado a lado do português e do inglês.

### Etapa 2: portais

Concluída em 2026-12-17, nos quatro portais. O MyGreenhouse já tinha um arquivo chamado `matheusneder-cv-en.pdf`, e não o PDF em português citado nas constatações; foi substituído pelo novo. As competências em destaque do LinkedIn (item opcional) não foram alteradas.

Depois do deploy (o MyGreenhouse precisa do PDF novo), na ordem da seção 4, pelo Chrome com a sessão do titular. Antes de editar cada campo, copiar o texto atual; depois de salvar, conferir o resultado e registrar os dois no arquivo do portal em [`social-history/`](social-history/), além de atualizar [`perfis.md`](perfis.md).

### Etapa 3: fechamento

1. Conferência cruzada: cargos, empresas, períodos e verbos iguais no site, nos currículos e nos portais.
2. Opcional: repetir a avaliação automatizada com o PDF novo, para comparar.
3. Apagar este arquivo, com o resultado já registrado em [`perfis.md`](perfis.md).

## Fora do escopo

- Números e métricas (decisão do titular). Se aparecerem números publicáveis no futuro, entram primeiro no site.
- O componente de SQL da TOTVS nos resumos (decisão do titular).
- Currículo de uma página.
- O rótulo "(Contract)" no Itaú: os meses já mostram que não há sobreposição.
- GitHub, Spotify e YouTube: ligados ao site, mas fora dos perfis mantidos.
