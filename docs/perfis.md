<meta name="robots" content="noindex">

# Perfis em portais

Registro dos perfis mantidos em nome de Matheus Neder fora deste site: o que cada um contém, de onde vem o conteúdo e como atualizar.

**Este arquivo deve ser atualizado sempre que um perfil for criado ou editado em qualquer portal.** Registre a mudança na seção do portal e no [histórico](#histórico). O texto de antes e o de depois de cada campo editado vai para o arquivo do portal em [`social-history/`](social-history/), para que a mudança possa ser desfeita: copie o texto anterior do portal **antes** de editar.

> **O repositório é público.** Não registre aqui telefone, e-mail pessoal, candidaturas, pretensão salarial, preferências de vaga, visibilidade para recrutadores, empresas bloqueadas, dados de autoidentificação nem senhas. Registre apenas quais seções existem, de onde vem o conteúdo e como atualizar. A pasta `docs/` não é publicada no site (o workflow de deploy copia só os arquivos do site), mas fica visível no GitHub.

## Fonte de verdade e padrão de texto

- O conteúdo profissional vem deste site: [`pt-br/index.html`](../pt-br/index.html) e [`en/index.html`](../en/index.html). Ao mudar o site, revise os perfis abaixo; ao mudar um perfil, verifique se o site também precisa mudar.
- Os currículos em [`cv/`](../cv/) (`matheusneder-cv-pt.md` e `matheusneder-cv-en.md`, publicados em `/cv/` junto com os PDFs gerados no deploy) fazem parte do mesmo conjunto. **Ao ajustar informações do site ou de qualquer perfil documentado aqui, leia também os dois arquivos e atualize-os**, nos dois idiomas. Eles mantêm o estilo próprio (primeira pessoa implícita, com o verbo no início, em até duas páginas) e não trazem estado civil nem idade (veja [Currículo](../README.md#currículo-cv) no README).
- Textos em **terceira pessoa** ("Matheus..."), linguagem simples, humanizada e profissional, como no site.
- Sem travessão (—); use vírgula, dois-pontos ou parênteses.
- Sem métricas: nenhum número de resultado (percentuais, volumes, prazos) que o titular não tenha fornecido. O texto descreve o trabalho de forma direta, sem expressões vagas.
- **Tempo de experiência:** por decisão do titular (2026-12-18), os textos dizem desde quando ele trabalha com software ("desde 2003" / "since 2003"), nunca a contagem total de anos ("mais de 20 anos", "20+ years"), para manter um tom discreto. A exceção é o setor bancário, com texto definido pelo titular: "sete anos de experiência no setor bancário, entre 2017 e 2024, em instituições como Santander, Itaú Unibanco e Banco Mercantil" (do Olé Consignado, em jun 2017, ao Banco Mercantil, em set 2024), usado nos resumos dos currículos e dos portais. Vale para o site, o `llms.txt`, os currículos e os portais.
- O componente de SQL da TOTVS aparece só no cargo da TOTVS, nunca em resumos (Sobre, About you, resumo do currículo).
- **Autoria:** o titular conduziu estas quatro conquistas, então o verbo é o forte em todos os lugares (site, currículos e portais), nunca "participou" nem "helped":
  - Itaú Unibanco, arquitetura de oferta de crédito: "Reformulou" / "Redesigned";
  - Olé Consignado, serviços de comissionamento: "Reformulou" / "Redesigned";
  - Olé Consignado, arquiteturas de referência e processo de revisão de código: "Definiu" / "Defined" e "Set up". É a principal conquista desse cargo, segundo o titular, e vem como primeiro tópico. O texto do resultado foi definido por ele (2026-12-24);
  - Banco Mercantil, tecnologias de código aberto: "Adotou" / "Adopted".
- **Períodos** dos quatro cargos mais recentes, confirmados pelo titular: Olé Consignado, jun 2017 a abr 2021; Itaú Unibanco, abr 2021 a out 2021; Banco Mercantil, nov 2021 a set 2024; TOTVS, desde out 2024. Os anteriores têm só o ano.
- Quando o portal tem versões em português e inglês, as duas devem dizer a mesma coisa.
- **Link para este site:** por decisão do titular (2026-12-18), os currículos, o LinkedIn, o MyGreenhouse, o Glassdoor e o Indeed não trazem link para matheusneder.com. O link continua no SoundCloud e no GitHub (campo URL e README do perfil).

## Resumo

| Portal | Endereço | Idiomas | Última atualização |
| --- | --- | --- | --- |
| LinkedIn | https://www.linkedin.com/in/matheus-neder-66b16a16/ | Português (perfil principal) e inglês (perfil secundário) | 2026-12-24 |
| MyGreenhouse | https://my.greenhouse.io/profile | Inglês | 2026-12-24 |
| Glassdoor | https://www.glassdoor.com.br/member/profile | Português | 2026-12-24 |
| Indeed | https://profile.indeed.com/ | Português | 2026-12-24 |
| Escavador | https://matheusneder.escavador.com/ | Português | 2026-12-24 |
| SoundCloud | (endereço a registrar) | Inglês | 2026-11-28 |

Glassdoor e Indeed são da mesma empresa e compartilham o perfil: o que é editado em um aparece no outro (veja [Glassdoor e Indeed](#glassdoor-e-indeed)).

## LinkedIn

### O que é mantido

| Seção | Conteúdo | Idiomas | Origem |
| --- | --- | --- | --- |
| Título (headline) | PT: "Especialista em Arquitetura e Engenharia de Software"; EN: "Software Engineering and Architecture Specialist" | PT e EN | Mantido como estava (a ordem em PT difere do site) |
| Sobre | Apresentação (especialização, bancos e migração para a nuvem nas primeiras linhas), trajetória, decisões de arquitetura, principais áreas e tecnologias. Sem parágrafo específico sobre a TOTVS | PT e EN | Hero, "Sobre" e "Principais áreas" do site |
| Experiência | 11 cargos, do Editor de Vídeo (2001) à TOTVS (atual). Os 5 principais usam os textos do site, com uma linha de tecnologias; os antigos foram reescritos em 3ª pessoa preservando os fatos. Só a CONAB não tem descrição, por decisão do titular | PT e EN | Seção "Experiência" do site e textos anteriores do LinkedIn |
| Projetos | 3 antigos da webAula + Kubernetes/Fluentd (jan/2020), documentação do Kubernetes (set/2018), Prism (mai/2017) e palestra Docker e Kubernetes (2018), com link do GitHub na descrição | Só PT (o LinkedIn não traduz esta seção) | Seção "Projetos" do site; datas dos PRs vindas do GitHub |
| Reconhecimentos e prêmios | Destaque Acadêmico (2008 e 2011) e ACM ICPC, Fase Final Brasileira (2009, sem mês: o LinkedIn exibe "jan. de 2009") | Só PT | Seção "Formação" do site |
| Voluntariado | Teacher, PUC Minas, 2013 até hoje, causa Educação | Texto em inglês, também no perfil principal (o LinkedIn não traduz esta seção) | Fonte da seção "Voluntariado" do site |
| Formação acadêmica | Bachelor of Engineering (BEng), Computer Engineering, PUC Minas, 2008 a 2020 (só os anos, sem mês) | PT e EN (as datas são as mesmas nas duas versões) | Seção "Formação" do site |
| Informações de contato (campo Site) | Só o GitHub, sem o link deste site | Não se aplica | Titular |
| Licenças, cursos, competências, idiomas, recomendações | Não alterados | | |

Cargos em "Experiência" com só o ano (sem mês): webAula, CONAB, PUC Minas (pesquisa), AHMG / Hospital Vila da Serra, Programador e Sysadmin (autônomo) e Editor de Vídeo.

### Como atualizar

1. Abra o perfil no Chrome com a sessão do titular. As edições são feitas pelos formulários do próprio LinkedIn.
2. **Antes de salvar qualquer formulário, confirme que "Notificar a rede" está desativado.**
3. Versão em inglês: abra o formulário com `?language=en&country=US`, por exemplo `.../edit/forms/summary/new/?language=en&country=US` (Sobre) ou `.../details/experience/edit/forms/<id>/?language=en&country=US` (cargo). Só título, Sobre e cargos têm versão em inglês; projetos, prêmios e as demais seções não.
4. Cuidados conhecidos:
   - **Cargos com só o ano:** o formulário em português abre com o mês atual preenchido, e salvar a versão em inglês também grava o mês atual. Salve primeiro o inglês e por último o português, voltando "Mês de início" e "Mês de término" para "Month" antes de salvar.
   - **Cargo novo:** o formulário vem com "Trabalho aqui atualmente" marcado e, no fim, "Atualizar título do perfil" apontando para o novo cargo. Desmarque o primeiro se o cargo não for atual, não marque "Encerrar cargo atual" e mantenha o título atual.
   - **Formulários em inglês:** a digitação às vezes perde caracteres. Confira o texto salvo. O formulário de cargo em inglês só tem cargo, empresa e descrição (sem datas nem "Notificar a rede"); enquanto a descrição em inglês não é preenchida, ele mostra a do português.
   - **Título em inglês:** fica na aba "English" de "Editar introdução" (`.../edit/forms/intro/new/?language=en&country=US`). Em 2026-12-17 ele estava em português, sem registro de quando mudou; confira-o em `?locale=en-US` depois de mexer no perfil.
   - **Sobre:** o formulário não tem "Notificar a rede" e, depois de salvar, abre uma oferta do Premium, que pode ser fechada. Para trocar só um trecho, clique no texto antes de selecionar e confira antes de salvar: sem isso, o que é digitado pode ir para o fim do texto.
   - **Formação acadêmica:** ao salvar, o LinkedIn sugere compartilhar a atualização e depois conectar com pessoas da instituição. Clique em "Ignorar" e em "Pular". Diferente dos cargos, a formação com só o ano continua sem mês depois de salva.
5. Confira o resultado em `/details/experience/` (PT) e `/details/experience/?locale=en-US` (EN).

### Divergências conhecidas

- Voluntariado aparece como atual no LinkedIn; o site o descreve no passado.
- O cargo "Undergraduate Research Assistant" (PUC Minas) está em inglês também no perfil em português.
- O título em PT está em ordem diferente do site ("Arquitetura e Engenharia" no LinkedIn, "Engenharia e Arquitetura" no site).
- "Programador" e "Sysadmin" (autônomo, 2003 a 2009) são dois cargos aqui e nos outros portais; o site e os currículos juntam os dois num item só.
- Três empresas aparecem com outro nome: "Mercantil do Brasil" (site: "Banco Mercantil"), "Santander Brasil" (site: "Banco Olé Consignado · Santander Brasil") e "webAula" (site: "WebAula"). As descrições usam os nomes do site.
- "Editor de Vídeo" (Fundação Cultural Campos de Minas, 2001 a 2003) está aqui, no MyGreenhouse, no Glassdoor e no Indeed, mas não no site, nos currículos nem no Escavador.

## MyGreenhouse

### O que é mantido

| Seção | Conteúdo | Origem |
| --- | --- | --- |
| About you | Resumo em 3ª pessoa (até 500 caracteres) | Hero e "Sobre" do site |
| Employment | 11 cargos, espelhando a versão em inglês do LinkedIn, com resumo em cada um (exceto a CONAB, sem descrição por decisão do titular) | LinkedIn (EN) e site |
| Education | Bachelor's Degree em Computer Engineering (PUC Minas, 2008 a 2020). Lean Six Sigma Yellow Belt e Students to Business Program, cadastrados em 2026-11-25, não apareciam mais em 2026-12-17, antes das edições desse dia (causa não verificada) | Site e LinkedIn |
| Skills | 25 competências (limite do portal): arquitetura de software e de soluções, microsserviços, sistemas distribuídos, arquitetura orientada a eventos, modernização de legados, DDD, TDD, Apache Kafka, OpenTelemetry, AWS, GCP, Azure, Kubernetes, Terraform, C#, .NET, Java, Go, Python, SQL Server, PostgreSQL, Oracle Database, Linux e IA aplicada à engenharia de software | Seção "Competências" do site |
| Resume | `matheusneder-cv-en.pdf`, o currículo em inglês de duas páginas | [`cv/matheusneder-cv-en.md`](../cv/matheusneder-cv-en.md) |
| Contact info | Nome e sobrenome ("Matheus" e "Neder", como no topo do currículo, no LinkedIn, no Glassdoor e no Indeed), telefone e localização (valores não registrados aqui) | Titular |
| Online profiles | LinkedIn e GitHub. O campo Website fica vazio, por decisão do titular | Links do site |
| Work preferences | Preenchidas com o titular (valores não registrados aqui) | Titular e LinkedIn |
| Voluntary self-identification | Não preenchida, por decisão do titular | |

Os 7 cargos que só têm o ano no LinkedIn (webAula, CONAB, PUC Minas, AHMG, Programador, Sysadmin e Editor de Vídeo) aparecem de janeiro a dezembro, porque o Greenhouse exige mês. É uma aproximação.

Candidaturas ficam no próprio portal e não são registradas aqui. O MyGreenhouse não permite desistir de uma candidatura: "Mark as inactive" só move a candidatura para a aba de inativas, sem avisar a empresa. Para desistir, é preciso contatar a empresa.

### Como atualizar

1. Abra https://my.greenhouse.io/profile no Chrome com a sessão do titular e use o lápis de cada seção.
2. Cuidados conhecidos:
   - "About you" aceita até 500 caracteres; o resumo de cada cargo, até 10.000.
   - "Skills" aceita no máximo 25 itens.
   - Mês de início e de fim são obrigatórios em cada cargo.
   - **Enviar um PDF em "Resume" preenche o perfil na hora, sem clicar em "Save":** em 2026-12-17 mudou o sobrenome em "Contact info" e o grau em "Education". Depois do envio, confira o perfil inteiro.
   - Campos de seleção (mês, grau, escola, disciplina, local): digite e pressione Enter. Escola e disciplina aceitam valores que não estão na lista ("Create ...").
3. Recarregue a página e confira cada seção.

## Glassdoor e Indeed

O Glassdoor guarda o cabeçalho do perfil, habilidades, certificações e preferências, mas experiência, formação e resumo vêm do **Currículo Indeed** (perfil do Indeed). Os dois portais sincronizam esses dados: editar em um atualiza o outro. Tudo está em português.

### O que é mantido

| Seção | Onde editar | Conteúdo | Origem |
| --- | --- | --- | --- |
| Perfil (nome, situação, cargo, empresa e local) | Glassdoor, lápis do perfil | "Matheus Neder", trabalhando, cargo e empresa atuais (TOTVS), Belo Horizonte | Site e LinkedIn |
| Resumo | Currículo Indeed | Resumo curto em 3ª pessoa | Hero e "Sobre" do site |
| Experiência profissional | Currículo Indeed | 11 cargos com os textos do LinkedIn em português. Cargos que só têm o ano ficam só com o ano (o mês é opcional). CONAB sem descrição, por decisão do titular | LinkedIn (PT) e site |
| Escolaridade | Currículo Indeed | Graduação em Engenharia da Computação, PUC Minas, 2008 a 2020 | Site |
| Competências | Currículo Indeed (aparece em "Habilidades e idiomas" do Glassdoor) | 27 competências do site, em português | Seção "Competências" do site |
| Idiomas | Currículo Indeed | Português (língua materna) e inglês (avançado) | LinkedIn |
| Certificações | Glassdoor ou Currículo Indeed | Lean Six Sigma Yellow Belt | Site |
| Prêmios | Currículo Indeed | ACM ICPC, Fase Final Brasileira (2009); Destaque Acadêmico (jun/2011 e nov/2008) | Site e LinkedIn |
| Links | Currículo Indeed | LinkedIn e GitHub, sem o link deste site, por decisão do titular | Links do site |
| Preferências de vagas | Glassdoor ("Preferências de vagas") ou Indeed ("Preferências") | Preenchidas com o titular (valores não registrados aqui) | Titular |
| Visibilidade para recrutadores e empresas bloqueadas | Glassdoor ("Busca de vagas") ou Indeed (status do recrutamento) | Definidas pelo titular (valores não registrados aqui) | Titular |
| Telefone | Currículo Indeed | Preenchido (valor não registrado aqui) | |
| Dados pessoais | Currículo Indeed | Não preenchidos | |
| Currículo em arquivo | Glassdoor ou Indeed | Nenhum enviado | |

O Indeed mostra "1 informação incompleta" no currículo: é a descrição da CONAB, deixada em branco de propósito.

### Como atualizar

1. Abra o portal no Chrome com a sessão do titular.
   - Glassdoor: menu do perfil, "Currículo e experiência", "Preferências de vagas" ou o lápis do perfil.
   - Indeed: https://profile.indeed.com/, cartão "Currículo Indeed", menu "...", "Editar".
2. Cuidados conhecidos:
   - No aviso de cookies do Indeed, escolha "Recusar tudo".
   - Cargo, empresa, local e escolaridade são campos de autocompletar: digite e escolha a sugestão. Sem sugestão adequada, Escape mantém o texto digitado.
   - Habilidades, certificados e cargos desejados entram pelo botão "Adicionar" (Enter não adiciona). No Indeed, as sugestões de competência vêm em inglês; use o "+" para manter o texto em português.
   - O portal normaliza alguns cargos (por exemplo, "Especialista em Engenharia De Software", com "De" maiúsculo).
   - Antes de deixar o perfil visível para recrutadores, cadastre as empresas que não devem vê-lo em "Empresas bloqueadas". O próprio Glassdoor avisa que não garante o bloqueio.
   - Nas descrições, os marcadores são uma lista do próprio editor. Para mudar uma palavra, troque só o trecho, sem colar o texto inteiro.
   - Os formulários não têm opção de notificar contatos.
3. Recarregue "Currículo e experiência" no Glassdoor e o "Currículo Indeed" e confira.

### Divergências conhecidas

- Dois cargos estão traduzidos aqui e não no LinkedIn em português: "Pesquisador de Iniciação Científica" (LinkedIn: "Undergraduate Research Assistant") e "Administrador de Sistemas" (LinkedIn: "Sysadmin").
- "Students to Business Program" (curso) não foi cadastrado.
- O Banco Mercantil aparece como "Banco Mercantil do Brasil".
- O inglês aparece só como "Avançado"; o site e os currículos dizem "leitura e escrita avançadas, conversação intermediária".

## Escavador

Perfil público em português. Quase todo o conteúdo (formação, formação complementar, idiomas, áreas de atuação, eventos, produções, projeto de pesquisa e prêmios) é importado do Currículo Lattes. Só o "Histórico profissional" é editado à mão no próprio Escavador.

### O que é mantido

| Seção | Conteúdo | Origem |
| --- | --- | --- |
| Histórico profissional | 10 cargos: os 9 do site e dos currículos (TOTVS, Banco Mercantil, Itaú Unibanco, Banco Olé Consignado / Santander Brasil, WebAula, CONAB, AHMG / Hospital Vila da Serra, Programador e Administrador de Sistemas, os dois últimos como "Autônomo") e a monitoria na PUC Minas (2009 a 2010), vinda do Lattes. Os 5 principais usam os textos do site em texto corrido, terminando com uma linha de tecnologias; os dois autônomos usam o texto do currículo reescrito em 3ª pessoa | Seção "Experiência" do site e currículos |
| Cabeçalho ("Engenheiro da Computação", Belo Horizonte), texto de apresentação, serviços e seções importadas do Lattes | Não alterados | Lattes (a origem do texto de apresentação não foi verificada) |

Detalhes do histórico:

- **WebAula:** mantém o nome da empresa vindo do Lattes ("Webaula Produtos e Serviços para Educação S.A.", com link para a página da empresa no Escavador); a descrição cita "atual UOL Edtech".
- **CONAB:** recebeu o cargo "Estagiário" e manteve a descrição do Lattes ("Vínculo: Bolsista, Enquadramento Funcional: Estagiário, Carga horária: 20").
- **AHMG:** usa a descrição do site em texto corrido, sem o nome no começo, como os outros cargos daqui.
- **Itaú Unibanco:** o portal só aceita ano, então o período aparece como "2021 - 2021"; a descrição diz "de abril a outubro de 2021".
- **Programador e Administrador de Sistemas:** o site e os currículos juntam os dois num item só ("Programador e administrador de sistemas"); aqui ficam separados, como nos outros portais.

### Como atualizar

1. Abra https://matheusneder.escavador.com/ no Chrome com a sessão do titular (aparece o botão "Editar perfil").
2. Em "Histórico profissional", use "+ Adicionar experiência profissional" para um cargo novo, ou o menu de três pontos de cada cargo para "Editar" ou "Excluir".
3. Cuidados conhecidos:
   - O período só tem ano, sem mês. Para o cargo atual, marque "Trabalho aqui atualmente": o perfil mostra só o ano de início ("2024").
   - A descrição é obrigatória e não aceita quebra de linha (o Enter é ignorado e as linhas ficam grudadas). Escreva em texto corrido, sem marcadores.
   - O nome da empresa é um campo de autocompletar com nomes já cadastrados no portal. Sem sugestão adequada, clique fora da lista (no título do formulário) para manter o texto digitado.
   - "Adicionar atividade" cria subitens com mês, ano e descrição; não são usados.
   - A ordem dos cargos é do portal (ano de início, do mais recente ao mais antigo). Com o mesmo ano de início, o Itaú aparece antes do Banco Mercantil.
   - Os formulários não têm opção de notificar seguidores.
   - O botão "Atualizar Lattes" reimporta os dados do Lattes. As seções editadas no portal aparecem marcadas como "dados editados pelo usuário", mas não foi verificado se a reimportação preserva essas edições. Confira o histórico depois de usar o botão.
4. Recarregue o perfil e confira cada cargo.

### Divergências conhecidas

- A monitoria na PUC Minas (2009 a 2010), vinda do Lattes, não está no site nem nos currículos. Foi mantida por decisão do titular.
- O período do Itaú aparece como "2021 - 2021" (o site diz "abr 2021 a out 2021").
- O texto de apresentação, abaixo do nome, não foi alinhado ao site: diz que Matheus "atuou" na TOTVS, embora o cargo seja atual, e usa "S/A" nos nomes das empresas.
- As seções importadas do Lattes usam os textos de lá, diferentes do site: por exemplo, o ACM ICPC 2009 aparece como "Honorable Mention" e o Lean Six Sigma Yellow Belt aparece ligado ao Banco Olé Bonsucesso Consignado.

## SoundCloud

Perfil de música, não de carreira. Não tem link no site.

### O que é mantido

| Seção | Conteúdo | Origem |
| --- | --- | --- |
| Bio | Texto curto em inglês, em 3ª pessoa: guitarrista baseado em Belo Horizonte; em 2011 passou a publicar faixas instrumentais, que ganharam letras e melodias de voz do cantor inglês Johnny Gray (Neder & Gray); gravação à distância (guitarras e baixo em Belo Horizonte, vozes em Leeds); rock e hard rock dos anos 1970; influências Gary Moore, Steve Vai, Joe Satriani e Zakk Wylde | Seção "Music" do site ([`en/index.html`](../en/index.html)) |
| Links | Este site (mantido por decisão do titular) e perfis de música e redes sociais | Titular |

### Como atualizar

1. Edite a bio no próprio SoundCloud, com a sessão do titular.
2. Mantenha a bio alinhada à seção "Music" do site: ao mudar uma, revise a outra.

## Outros perfis ligados ao site

Referenciados pelo site, mas sem edições registradas até agora:

- **GitHub:** https://github.com/matheusneder (repositórios citados na seção "Projetos"). O campo URL e o README do perfil têm link para este site, mantido por decisão do titular.
- **Spotify:** perfil de artista Matheus Neder (seção "Música").
- **YouTube:** canal Neder & Gray (seção "Música").

## Histórico

| Data | Portal | Mudança |
| --- | --- | --- |
| 2026-11-24 | LinkedIn | Sobre e Experiência reescritos em 3ª pessoa a partir do site, em PT e EN. Cargo AHMG / Hospital Vila da Serra adicionado; títulos alinhados ao site (webAula, CONAB, Itaú em EN, "Autônomo"). Prêmio ACM ICPC 2009 e 4 projetos adicionados |
| 2026-11-24 | LinkedIn | Removido do Sobre (PT e EN) o parágrafo sobre o componente de SQL da TOTVS |
| 2026-11-25 | MyGreenhouse | Perfil atualizado em inglês: About you, 11 cargos, formação, 25 competências, GitHub e site, país do telefone e localização, preferências de trabalho |
| 2026-11-25 | Glassdoor e Indeed | Perfis preenchidos em português: cabeçalho do perfil, Currículo Indeed (resumo, 11 cargos, formação, 27 competências, idiomas, certificação, prêmios e links), preferências de vagas, visibilidade e empresas bloqueadas definidas pelo titular |
| 2026-11-26 | LinkedIn, MyGreenhouse, Glassdoor e Indeed | Ano de conclusão de Engenharia de Computação (PUC Minas) corrigido de 2017 para 2020, também no site e nos currículos |
| 2026-11-28 | SoundCloud | Bio em inglês escrita a partir da seção "Music" do site |
| 2026-12-01 | Escavador | Perfil registrado. "Histórico profissional" alinhado ao site e aos currículos: WebAula corrigida (cargo "Analista Desenvolvedor", período 2013 a 2017, não mais atual, e descrição do site), cargo "Estagiário" na CONAB e 7 cargos adicionados (TOTVS, Banco Mercantil, Itaú Unibanco, Banco Olé Consignado, AHMG e os dois autônomos). Monitoria na PUC Minas mantida |
| 2026-12-17 | MyGreenhouse | Currículo em inglês de duas páginas enviado; About you alinhado ao novo resumo; verbos de autoria no Banco Mercantil e no Itaú; descrição da AHMG. [Detalhes](social-history/mygreenhouse.md) |
| 2026-12-17 | LinkedIn | Abertura do Sobre (PT e EN); verbos de autoria no Itaú (PT e EN), no Banco Mercantil (EN) e no Olé Consignado (PT); nome da CONAB corrigido; descrição da AHMG (PT e EN). [Detalhes](social-history/linkedin.md) |
| 2026-12-17 | Glassdoor e Indeed | Resumo alinhado ao do currículo; verbos no Itaú e no Olé Consignado; descrição da AHMG. [Detalhes](social-history/glassdoor-indeed.md) |
| 2026-12-17 | Escavador | Verbos no Itaú e no Olé Consignado; descrição da AHMG no lugar da frase curta. [Detalhes](social-history/escavador.md) |
| 2026-12-17 | LinkedIn | Título da versão em inglês, que estava em português, devolvido para "Software Engineering and Architecture Specialist". [Detalhes](social-history/linkedin.md) |
| 2026-12-17 | MyGreenhouse | Sobrenome mantido como "Neder", por decisão do titular |
| 2026-12-17 | Todos, menos o SoundCloud | Conferência cruzada de cargos, empresas, períodos e verbos entre o site, os currículos e os portais, que fecha o [plano de ajustes do currículo](https://github.com/matheusneder/matheusneder.github.io/blob/186f2a47fe9f19cf2e7152c7a4dcb3bcdd5f2cdf/docs/plano-ajustes-curriculo.md). Os textos dos cinco cargos principais estão iguais aos do site; o que ainda difere está nas divergências conhecidas de cada portal |
| 2026-12-18 | LinkedIn, MyGreenhouse, Glassdoor e Indeed | Link para este site retirado dos perfis e dos currículos; no MyGreenhouse, também foi enviado o PDF em inglês sem o link. Mantido no SoundCloud e no GitHub, por decisão do titular (no GitHub, o campo URL chegou a ser apagado e foi devolvido em seguida). Detalhes: [LinkedIn](social-history/linkedin.md), [MyGreenhouse](social-history/mygreenhouse.md), [Glassdoor e Indeed](social-history/glassdoor-indeed.md) |
| 2026-12-18 | LinkedIn, MyGreenhouse, Glassdoor e Indeed | "Mais de 20 anos" virou "desde 2003" nos resumos, como no site e nos currículos; no MyGreenhouse, também foi enviado o novo PDF em inglês. O Escavador não citava o tempo no que é editado à mão. Detalhes: [LinkedIn](social-history/linkedin.md), [MyGreenhouse](social-history/mygreenhouse.md), [Glassdoor e Indeed](social-history/glassdoor-indeed.md) |
| 2026-12-18 | LinkedIn, MyGreenhouse, Glassdoor e Indeed | "Boa parte desse tempo em grandes bancos" virou "sete anos de experiência no setor bancário, entre 2017 e 2024" nos resumos e nos currículos, com texto do titular; novo PDF em inglês no MyGreenhouse. Detalhes: [LinkedIn](social-history/linkedin.md), [MyGreenhouse](social-history/mygreenhouse.md), [Glassdoor e Indeed](social-history/glassdoor-indeed.md) |
| 2026-12-24 | LinkedIn, MyGreenhouse, Glassdoor, Indeed e Escavador | No Olé Consignado, as arquiteturas de referência e o processo de revisão de código, com o resultado, viraram o primeiro tópico do cargo, como no site e nos currículos; também citados no Sobre do LinkedIn (PT e EN). Novo PDF em inglês no MyGreenhouse. Detalhes: [LinkedIn](social-history/linkedin.md), [MyGreenhouse](social-history/mygreenhouse.md), [Glassdoor e Indeed](social-history/glassdoor-indeed.md), [Escavador](social-history/escavador.md) |
