<meta name="robots" content="noindex">

# MyGreenhouse: histórico de edições

Perfil https://my.greenhouse.io/profile, em inglês. Estado atual, conteúdo mantido e cuidados de edição em [`perfis.md`](../perfis.md#mygreenhouse); formato das entradas e regras em [`README.md`](README.md).

Edições mais recentes no topo. As edições de 2026-11-25 e 2026-11-26 estão resumidas no histórico de `perfis.md`, sem o texto anterior.

<!-- Novas entradas logo abaixo desta linha. -->

## 2026-12-24: Arquiteturas de referência e revisão de código

- **Motivo:** o titular apontou como maior conquista no Olé Consignado as arquiteturas de referência e o processo de revisão de código; o texto novo foi escolhido por ele (regra em [`perfis.md`](../perfis.md#fonte-de-verdade-e-padrão-de-texto)).
- **Campos:** Employment (Banco Olé Consignado); Resume. Nenhum outro campo do perfil mudou com o envio do PDF.

### Employment: Solutions Architect, Banco Olé Consignado (Santander Brasil)

**Estado anterior**

```text
Matheus led the solutions architecture team at Olé Consignado, then a Santander subsidiary. The team worked on modernizing the bank's infrastructure and made technical decisions for its payroll-loan systems.

• Helped roll out one of the first on-premises Kubernetes clusters in Belo Horizonte to support microservices and DevOps practices.
• Redesigned the bank's commission services to communicate asynchronously through Apache Kafka, making them easier to scale and trace.
• Set up regular code reviews and automated tests with a minimum coverage requirement, reducing rework.
• Gave internal training sessions and talks on software engineering, architecture and DevOps.

Technologies and practices: Kubernetes, Apache Kafka, .NET, DevOps and microservices.
```

**O que mudou:** o tópico sobre revisão de código passou a ser o primeiro e ganhou as arquiteturas de referência, as revisões manuais e automatizadas e o resultado, no lugar de "reducing rework". O resto não mudou.

**Estado final**

```text
Matheus led the solutions architecture team at Olé Consignado, then a Santander subsidiary. The team worked on modernizing the bank's infrastructure and made technical decisions for its payroll-loan systems.

• Defined reference architectures and set up a code review process, with manual and automated reviews and minimum test coverage. The teams' deliveries became more reliable, and incidents, once a daily occurrence, became less and less frequent.
• Helped roll out one of the first on-premises Kubernetes clusters in Belo Horizonte to support microservices and DevOps practices.
• Redesigned the bank's commission services to communicate asynchronously through Apache Kafka, making them easier to scale and trace.
• Gave internal training sessions and talks on software engineering, architecture and DevOps.

Technologies and practices: Kubernetes, Apache Kafka, .NET, DevOps and microservices.
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Resume

**Estado anterior**

```text
matheusneder-cv-en.pdf, com este tópico no Olé Consignado:
Set up a development process with regular code reviews and minimum test coverage, reducing rework.
```

**O que mudou:** trocado pelo PDF gerado do currículo com o novo tópico, agora o primeiro do cargo. O resto do texto é o mesmo.

**Estado final**

```text
matheusneder-cv-en.pdf, com este tópico no Olé Consignado:
Defined reference architectures and set up a code review process, with manual and automated reviews and minimum test coverage. The teams' deliveries became more reliable, and incidents, once a daily occurrence, became less and less frequent.
```

**Para desfazer:** voltar o tópico anterior em `cv/matheusneder-cv-en.md`, gerar o PDF com `scripts/build_cv.py` e enviar de novo.

## 2026-12-18: Sete anos no setor bancário

- **Motivo:** texto definido pelo titular para dizer o período nos bancos, no lugar de "boa parte desse tempo" (regra em [`perfis.md`](../perfis.md#fonte-de-verdade-e-padrão-de-texto)).
- **Campos:** About you; Resume. Nenhum outro campo do perfil mudou com o envio do PDF.

### About you

**Estado anterior**

```text
Matheus Neder is a computer engineer working in software since 2003, from development to solutions architecture, much of that time at Brazilian banks: Itaú Unibanco, Santander (Olé Consignado) and Banco Mercantil. He designed architectures to move mainframe systems to the public cloud in stages, without interrupting services. He works with distributed and event-driven systems, Kubernetes, Kafka, AWS and GCP, and has led and mentored teams. Now at TOTVS, he applies AI to software engineering.
```

**O que mudou:** a mesma mudança do LinkedIn. Para caber nos 500 caracteres (ficou com 494), saiu "from development to solutions architecture".

**Estado final**

```text
Matheus Neder is a computer engineer. He has worked in technology since 2003, including seven years in the banking sector, from 2017 to 2024, at institutions such as Santander, Itaú Unibanco and Banco Mercantil. He designed architectures to move mainframe systems to the public cloud in stages, without interrupting services. He works with distributed and event-driven systems, Kubernetes, Kafka, AWS and GCP, and has led and mentored teams. Now at TOTVS, he applies AI to software engineering.
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Resume

**Estado anterior**

```text
matheusneder-cv-en.pdf, com o resumo começando por:
Computer engineer working in software since 2003, from development to solutions architecture, much of that time at Brazilian banks: Itaú Unibanco, Santander (Olé Consignado) and Banco Mercantil.
```

**O que mudou:** trocado pelo PDF gerado do currículo com a nova frase. O resto do texto é o mesmo.

**Estado final**

```text
matheusneder-cv-en.pdf, com o resumo começando por:
Computer engineer working in technology since 2003, including seven years in the banking sector, from 2017 to 2024, at institutions such as Santander, Itaú Unibanco and Banco Mercantil.
```

**Para desfazer:** voltar a frase anterior em `cv/matheusneder-cv-en.md`, gerar o PDF com `scripts/build_cv.py` e enviar de novo.

## 2026-12-18: Tempo de experiência em forma de data

- **Motivo:** a pedido do titular, trocar "mais de 20 anos" por uma forma mais discreta, como no site e nos currículos (regra em [`perfis.md`](../perfis.md#fonte-de-verdade-e-padrão-de-texto)).
- **Campos:** About you; Resume.

### About you

**Estado anterior**

```text
Matheus Neder is a computer engineer with 20+ years in software development and solutions architecture, much of it at Brazilian banks: Itaú Unibanco, Santander (Olé Consignado) and Banco Mercantil. He designed architectures to move mainframe systems to the public cloud in stages, without interrupting services. He works with distributed and event-driven systems, Kubernetes, Kafka, AWS and GCP, and has led and mentored teams. Now at TOTVS, he applies AI to software engineering.
```

**O que mudou:** na primeira frase, a contagem de anos virou "since 2003" (496 de 500 caracteres). O resto não mudou.

**Estado final**

```text
Matheus Neder is a computer engineer working in software since 2003, from development to solutions architecture, much of that time at Brazilian banks: Itaú Unibanco, Santander (Olé Consignado) and Banco Mercantil. He designed architectures to move mainframe systems to the public cloud in stages, without interrupting services. He works with distributed and event-driven systems, Kubernetes, Kafka, AWS and GCP, and has led and mentored teams. Now at TOTVS, he applies AI to software engineering.
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Resume

**Estado anterior**

```text
matheusneder-cv-en.pdf (duas páginas, com "20+ years" no resumo)
```

**O que mudou:** trocado pelo PDF gerado do currículo com a nova frase de abertura. O resto do texto é o mesmo.

**Estado final**

```text
matheusneder-cv-en.pdf (duas páginas, com "since 2003" no resumo)
```

**Para desfazer:** gerar o PDF a partir de `cv/matheusneder-cv-en.md` no commit 1f19f3a com `scripts/build_cv.py` e enviar de novo.

A janela fechou sozinha no fim do envio, sem clicar em "Save", e nenhum outro campo do perfil mudou.

## 2026-12-18: Link do site retirado

- **Motivo:** decisão do titular de não divulgar o link do site nos perfis de carreira e nos currículos (regra em [`perfis.md`](../perfis.md#fonte-de-verdade-e-padrão-de-texto)).
- **Campos:** Online profiles (Website); Resume.

### Online profiles: Website

**Estado anterior**

```text
https://matheusneder.com/
```

**O que mudou:** o campo foi esvaziado. LinkedIn e Github não mudaram.

**Estado final**

```text
(vazio)
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Resume

**Estado anterior**

```text
matheusneder-cv-en.pdf (duas páginas, com a linha "Website: matheusneder.com" nos contatos)
```

**O que mudou:** trocado pelo PDF gerado do currículo sem essa linha. O resto do texto é o mesmo.

**Estado final**

```text
matheusneder-cv-en.pdf (duas páginas, sem a linha "Website")
```

**Para desfazer:** gerar o PDF a partir de `cv/matheusneder-cv-en.md` no commit bd7932f com `scripts/build_cv.py` e enviar de novo.

Desta vez, o envio do PDF não alterou nenhum outro campo do perfil.

## 2026-12-17: Currículo novo, resumo e verbos de autoria

- **Motivo:** etapa 2 do plano de ajustes do currículo (alinhar o portal ao site e ao currículo de duas páginas).
- **Campos:** About you; Employment (Banco Mercantil, Itaú Unibanco e AHMG / Hospital Vila da Serra); Resume; Education (alterada pelo próprio portal).

### About you

**Estado anterior**

```text
Matheus Neder is a computer engineer with more than 20 years of experience building software and designing system architectures. His work ranges from modernizing legacy systems at major banks to developing solutions that apply artificial intelligence to software engineering. His main areas are solutions architecture, distributed and event-driven systems, cloud (AWS, GCP, Azure) and Kubernetes. He has led technical teams and mentored developers.
```

**O que mudou:** alinhado ao novo resumo do currículo, com os bancos e a migração de mainframe no começo (480 de 500 caracteres).

**Estado final**

```text
Matheus Neder is a computer engineer with 20+ years in software development and solutions architecture, much of it at Brazilian banks: Itaú Unibanco, Santander (Olé Consignado) and Banco Mercantil. He designed architectures to move mainframe systems to the public cloud in stages, without interrupting services. He works with distributed and event-driven systems, Kubernetes, Kafka, AWS and GCP, and has led and mentored teams. Now at TOTVS, he applies AI to software engineering.
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Employment: Senior Solutions Architect, Banco Mercantil

**Estado anterior**

```text
At Banco Mercantil, Matheus defined the architectures for moving the bank's mainframe systems to public cloud. The migration had to happen gradually, with old and new applications running side by side, while meeting banking regulations and keeping services available.

• Designed hybrid architectures so mainframe and cloud applications could coexist during the transition.
• Helped adopt open-source technologies to avoid dependence on a single vendor.
• Defined guidelines for cloud-native applications that could run on different providers. The bank adopted AWS and GCP during the transition.
• Worked on integration between legacy and new systems, with attention to failure handling and loose coupling.
• Advised business and development teams on architecture decisions to support the bank's goals.

Technologies and practices: infrastructure as code, Kubernetes, OpenTelemetry, CDC, Kafka, AWS and GCP.
```

**O que mudou:** "Helped adopt" virou "Adopted".

**Estado final**

```text
At Banco Mercantil, Matheus defined the architectures for moving the bank's mainframe systems to public cloud. The migration had to happen gradually, with old and new applications running side by side, while meeting banking regulations and keeping services available.

• Designed hybrid architectures so mainframe and cloud applications could coexist during the transition.
• Adopted open-source technologies to avoid dependence on a single vendor.
• Defined guidelines for cloud-native applications that could run on different providers. The bank adopted AWS and GCP during the transition.
• Worked on integration between legacy and new systems, with attention to failure handling and loose coupling.
• Advised business and development teams on architecture decisions to support the bank's goals.

Technologies and practices: infrastructure as code, Kubernetes, OpenTelemetry, CDC, Kafka, AWS and GCP.
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Employment: Senior Solutions Architect, Itaú Unibanco

**Estado anterior**

```text
At Itaú Unibanco, Matheus worked remotely on the Solutions Architecture team as the bank reorganized around business lines and gave teams more say in architecture decisions.

• Worked on redesigning the architecture of the credit offering process, as part of the bank's initiative to replace mainframe systems with microservices designed to scale on AWS.
• Worked with other teams to meet the bank's requirements for scalability, security and governance.

Technologies and topics: AWS, microservices, enterprise architecture and mainframe modernization.
```

**O que mudou:** "Worked on redesigning" virou "Redesigned".

**Estado final**

```text
At Itaú Unibanco, Matheus worked remotely on the Solutions Architecture team as the bank reorganized around business lines and gave teams more say in architecture decisions.

• Redesigned the architecture of the credit offering process, as part of the bank's initiative to replace mainframe systems with microservices designed to scale on AWS.
• Worked with other teams to meet the bank's requirements for scalability, security and governance.

Technologies and topics: AWS, microservices, enterprise architecture and mainframe modernization.
```

**Para desfazer:** colar o estado anterior no mesmo campo.

### Employment: Software Developer, AHMG / Hospital Vila da Serra

**Estado anterior**

```text
(sem descrição)
```

**O que mudou:** o cargo ganhou a descrição definida pelo titular.

**Estado final**

```text
Matheus worked on the design, architecture and development of a SaaS hospital management system built with web technologies, with built-in electronic data exchange with health insurers through web services (TISS, the data exchange standard set by ANS, Brazil's health insurance regulator).
```

**Para desfazer:** apagar o texto do campo Summary.

### Resume

**Estado anterior**

```text
matheusneder-cv-en.pdf (versão anterior ao currículo de duas páginas; conteúdo não conferido)
```

**O que mudou:** trocado pelo PDF de duas páginas, gerado do commit 3581ffd.

**Estado final**

```text
matheusneder-cv-en.pdf (duas páginas)
```

**Para desfazer:** gerar o PDF a partir de uma versão anterior de `cv/matheusneder-cv-en.md` (por exemplo, a do commit c2d2abb) com `scripts/build_cv.py` e enviar de novo, com o cuidado abaixo.

### Education

**Estado anterior**

```text
Other, Computer Engineering
PUC Minas, 2008 - 2020
```

**O que mudou:** o grau foi alterado pelo preenchimento automático do portal ao receber o PDF. Ficou assim porque é o grau correto.

**Estado final**

```text
Bachelor's Degree, Computer Engineering
PUC Minas, 2008 - 2020
```

**Para desfazer:** escolher "Other" no campo do grau.

### Efeito do envio do PDF

Ao receber um currículo, o portal aplica os dados lidos do arquivo sem esperar o botão "Save". Desta vez, além do grau da formação, trocou o sobrenome em Contact info por "Neder"; ele foi devolvido ao valor anterior ("Villela Neder Issa"). Mais tarde, no mesmo dia, o campo aparecia de novo como "Neder" (causa não verificada), e o titular decidiu manter assim, igual ao topo do currículo, ao LinkedIn, ao Glassdoor e ao Indeed (o Escavador usa o nome completo). Os cargos, o About you, as competências e as preferências não mudaram.
