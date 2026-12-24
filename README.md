<meta name="robots" content="noindex">

# matheusneder.com

Site pessoal e profissional de **Matheus Neder** (Matheus Villela Neder Issa): portfólio e extensão do currículo, em português do Brasil e inglês.

O site é **100% estático**: HTML5 semântico, CSS e JavaScript puro. Não há framework, dependências, backend, banco de dados, cookies nem rastreamento. A única etapa de build gera os PDFs do currículo no deploy (veja [Currículo](#currículo-cv)).

## Estrutura

```
/
├── index.html            Página principal: escolhe o idioma (com links de fallback sem JS)
├── pt-br/index.html      Versão completa em português (pt-BR)
├── en/index.html         Versão completa em inglês (en)
├── 404.html              Página de erro bilíngue (usa caminhos absolutos)
├── favicon.svg
├── robots.txt
├── sitemap.xml           Com alternates hreflang
├── llms.txt              Resumo do site e mapa de links para LLMs (padrão llmstxt.org), inclui os currículos
├── 98883a62….txt         Chave do IndexNow (veja IndexNow)
├── docs/perfis.md        Perfis mantidos em outros portais (não publicado no site)
├── docs/social-history/  Antes e depois de cada edição nesses perfis, um arquivo por portal
├── cv/                   Currículos em Markdown (pt e en), publicados com os PDFs em /cv/
├── scripts/              check_site.py (validação), build_cv.py (PDFs e listagem de /cv/) e indexnow.py (aviso aos buscadores)
└── assets/
    ├── css/main.css      Todo o estilo; tokens de design no topo (variáveis CSS)
    ├── css/psychedelic.css  Camada opcional de efeitos psicodélicos leves (cores e rolagem)
    ├── js/main.js        Melhorias progressivas (tema, idioma, navegação, vídeo)
    ├── fonts/            Inter e Manrope (woff2, subset latin) + licenças OFL
    ├── icons/            icons.svg (sprite) e apple-touch-icon.png
    └── images/           Retrato, imagens da seção de música e imagem Open Graph
```

## Executar localmente

As páginas usam um sprite SVG externo e caminhos que pressupõem um servidor HTTP; abrir os arquivos com `file://` não exibe os ícones. Use qualquer servidor estático na raiz do projeto:

```powershell
python -m http.server 8080
```

Depois, acesse `http://localhost:8080/` (a raiz redireciona para `/pt-br/` ou `/en/`), ou diretamente `http://localhost:8080/pt-br/` e `http://localhost:8080/en/`.

## Publicação

Basta publicar a pasta inteira como site estático, na raiz do domínio. A única etapa de build gera a pasta `/cv/` (veja [Currículo](#currículo-cv)); sem ela, `/cv/` publica só os arquivos Markdown, sem PDFs nem listagem.

- **GitHub Pages (configuração atual):** o workflow `.github/workflows/pages.yml` valida o site (`scripts/check_site.py`) e gera a pasta `/cv/` em todo push e pull request e, em push na `master`, publica no GitHub Pages e avisa o IndexNow das páginas alteradas. Veja as seções abaixo.
- **Cloudflare Pages / Netlify:** crie o projeto apontando para o repositório, sem comando de build e com diretório de saída `/` (raiz). O `404.html` também é reconhecido automaticamente.
- **Servidor web convencional (Nginx, Apache etc.):** copie os arquivos para o *document root* e configure `404.html` como página de erro (`error_page 404 /404.html;` no Nginx, `ErrorDocument 404 /404.html` no Apache).

O site pressupõe ser servido **na raiz do domínio** (a página 404 usa caminhos absolutos como `/assets/...`). As demais páginas usam caminhos relativos.

### GitHub Pages e domínio próprio (GoDaddy)

**1. Repositório.** Para o endereço `https://matheusneder.github.io` (site de usuário), o repositório precisa se chamar exatamente `matheusneder.github.io` (*Settings → General → Rename*). O remote local precisa ser atualizado depois: `git remote set-url origin https://github.com/matheusneder/matheusneder.github.io.git`.

**2. Fonte de publicação.** Em *Settings → Pages → Build and deployment → Source*, escolha **GitHub Actions**. O primeiro push na `master` (ou *Run workflow*) publica o site.

**3. DNS na GoDaddy** (*Meus produtos → DNS do matheusneder.com*). Remova os registros `A` e `CNAME` de `www` padrões de estacionamento da GoDaddy e crie:

| Tipo | Nome | Valor |
| --- | --- | --- |
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |
| CNAME | `www` | `matheusneder.github.io` |

Confira os IPs na [documentação do GitHub](https://docs.github.com/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site) antes de criar. Opcional e recomendado: verifique o domínio em *Settings (da conta) → Pages → Add a domain* (registro TXT) para evitar sequestro de domínio.

**4. Domínio no GitHub.** O arquivo `CNAME` (com `matheusneder.com`) já vai no deploy. Em *Settings → Pages → Custom domain* confirme `matheusneder.com`, aguarde a verificação do DNS e marque **Enforce HTTPS** (o certificado leva alguns minutos). Com o domínio próprio ativo, `matheusneder.github.io` e `www.matheusneder.com` redirecionam para `https://matheusneder.com`.

### IndexNow (Bing e outros buscadores)

O [IndexNow](https://www.indexnow.org/) avisa os buscadores que o suportam (Bing, Yandex, Seznam, Naver e outros) que uma URL mudou, para que a rastreiem logo, sem esperar a próxima visita. Uma única requisição a `api.indexnow.org` chega a todos. O Google não participa: para ele vale o Search Console. O motivo principal é o Bing, cujo índice alimenta a busca do ChatGPT e o Copilot. Em dezembro de 2026, o Bing ainda não tinha nenhuma página do site indexada.

- **Chave:** o arquivo `98883a62cc8c9175ab8a34e7708ed33a.txt`, na raiz, contém o próprio nome (sem `.txt`) e é publicado em `https://matheusneder.com/98883a62cc8c9175ab8a34e7708ed33a.txt`, onde os buscadores o leem para confirmar que o aviso vem do site. A chave é pública por natureza; não é segredo.
- **Envio:** o job `indexnow` do workflow roda depois do deploy, em push na `master`, e executa `scripts/indexnow.py --since <commit anterior>`. O script pega as URLs do `sitemap.xml`, associa cada uma ao seu arquivo (`/en/` → `en/index.html`) e envia só as que mudaram no push. Quando nenhuma página mudou (por exemplo, um push só no README ou em `docs/`), nada é enviado. Envia todas na execução manual (*Run workflow*), quando o commit anterior não está no histórico e quando a chave é nova (por isso o primeiro deploy com o IndexNow já envia as duas páginas).
- **Fora do envio:** o `llms.txt` e os currículos de `/cv/` não estão no `sitemap.xml`, então não são enviados: o objetivo é indexar as páginas, não esses arquivos.
- **Testar sem enviar:** `python scripts/indexnow.py --dry-run` mostra o corpo da requisição; com `--since <commit>`, só as páginas alteradas desde aquele commit.
- **Trocar a chave:** gere 32 dígitos hexadecimais (por exemplo, `python -c "import secrets; print(secrets.token_hex(16))"`), crie `<chave>.txt` com a chave como conteúdo, apague o arquivo antigo e troque o nome dele no passo *Assemble publishable files* do workflow. O `scripts/check_site.py` falha se houver mais de uma chave, se o conteúdo não bater com o nome ou se o workflow não publicar o arquivo.
- **Acompanhar:** os envios aparecem no [Bing Webmaster Tools](https://www.bing.com/webmasters), em *IndexNow*, depois que o site for cadastrado lá (dá para importar do Google Search Console).

## Domínio definitivo

O domínio assumido é **`https://matheusneder.com/`** (nome do repositório). Se for outro, substitua `https://matheusneder.com` em todos os arquivos abaixo:

| Arquivo | O que depende do domínio |
| --- | --- |
| `index.html`, `pt-br/index.html`, `en/index.html` | `canonical`, `hreflang`, `og:url`, `og:image` e URLs do JSON-LD |
| `sitemap.xml` | URLs de `/pt-br/` e `/en/` (a raiz só aparece como `x-default`, pois redireciona para o idioma) |
| `robots.txt` | Endereço do sitemap |
| `llms.txt` | URLs das páginas, das seções (âncoras) e dos currículos |
| `scripts/check_site.py`, `scripts/indexnow.py` | Constante `DOMAIN` (sem `https://`, fora do alcance do comando abaixo) |
| `assets/images/og-image.jpg` | O texto "matheusneder.com" está na imagem (regerar se o domínio mudar) |

Um comando que faz a substituição em todos os arquivos de texto (PowerShell):

```powershell
Get-ChildItem -Recurse -Include *.html,*.xml,*.txt | ForEach-Object { (Get-Content $_ -Raw) -replace 'https://matheusneder\.com', 'https://NOVO-DOMINIO' | Set-Content $_ -NoNewline -Encoding utf8 }
```

## Atualizar o conteúdo

Cada idioma tem seu próprio documento HTML com todo o conteúdo, para que ambos sejam indexados de forma independente. **Toda alteração de conteúdo deve ser feita nos dois arquivos**, `pt-br/index.html` e `en/index.html`, que têm a mesma estrutura e a mesma ordem de seções:

1. Apresentação (hero): nome, perfil profissional, resumo, links para LinkedIn, GitHub, Escavador e e-mail, e três fatos-chave
2. Sobre / About: inclui o nome completo (Matheus Villela Neder Issa), que também aparece na `meta description`, no rodapé e no JSON-LD (`alternateName`), para associar as buscas pelos dois nomes
3. Experiência / Experience: `<ol class="timeline">`, um `<li class="job">` por cargo; cargos antigos em `.early-career`
4. Competências / Expertise: um `<li class="card">` por área
5. Projetos / Projects: contribuições open source, repositórios, pesquisa e palestras
6. Formação / Education: graduação, prêmios, cursos e idiomas
7. Fora do trabalho / Outside work: música e voluntariado (`.music` e `.volunteer`); seção pessoal, propositalmente discreta

Por decisão editorial, os textos não usam o travessão (—); prefira vírgula, dois-pontos ou parênteses.

Ao alterar conteúdo, revise também:

- `<title>`, `meta description` e `og:*` no `<head>` de cada idioma;
- o bloco JSON-LD (`jobTitle`, `worksFor`, `knowsAbout`, `award`, `sameAs`, `dateModified` — data e hora com fuso, ex. `2026-12-04T23:00:00-03:00`, exigido pelo Google);
- `lastmod` em `sitemap.xml`;
- o `llms.txt` (veja [llms.txt](#llmstxt));
- o ano no rodapé;
- os currículos em `cv/`, nos dois idiomas (veja [Currículo](#currículo-cv)).

### Perfis em outros portais

Os perfis mantidos em outros portais (LinkedIn, MyGreenhouse, Glassdoor, Indeed e Escavador) seguem o conteúdo do site. O registro do que cada um contém e de como atualizá-lo fica em [`docs/perfis.md`](docs/perfis.md); ao mudar o conteúdo do site, revise esses perfis e atualize o registro. O texto de antes e o de depois de cada edição fica em [`docs/social-history/`](docs/social-history/), um arquivo por portal, para que qualquer mudança possa ser desfeita.

### Currículo (`/cv/`)

Os currículos ficam em [`cv/`](cv/), em Markdown, um por idioma: `matheusneder-cv-pt.md` e `matheusneder-cv-en.md`. Eles são a fonte única; os PDFs não ficam no repositório, são gerados no deploy.

Como o repositório e a pasta `/cv/` são públicos, os currículos não trazem estado civil nem idade (o telefone está incluído). Ao atualizá-los a partir de outra versão, mantenha esses dados de fora.

Cada currículo cabe em **duas páginas A4**: resumo, competências (com os idiomas), os cinco cargos mais recentes em tópicos que começam pelo verbo (primeira pessoa implícita, sem "eu" nem "I"), o início de carreira com uma linha por cargo, formação e prêmios, e código aberto e palestras. Ao acrescentar conteúdo, gere os PDFs e confira que continuam com duas páginas.

No workflow, `scripts/build_cv.py` monta a pasta `_site/cv/` com:

- uma cópia de cada `.md`;
- um PDF de cada um (mesmo nome, extensão `.pdf`), em A4, impresso pelo Chrome headless (já instalado no runner do GitHub) com as fontes e a cor de destaque do site. As fontes variáveis são convertidas em pesos estáticos antes da impressão: o Chrome embute fontes variáveis como contornos (Type3), o que atrapalha a extração de texto pelos sistemas de recrutamento (ATS);
- um `index.html` com a listagem da pasta, porque o GitHub Pages não lista diretórios.

O resultado fica em `https://matheusneder.com/cv/`. **As páginas do site não têm links para essa pasta**, que também não está no `sitemap.xml`: o endereço é para ser enviado diretamente. A exceção é o [`llms.txt`](#llmstxt), que aponta para os dois arquivos Markdown para que LLMs e agentes os encontrem (e, com eles, o telefone). Em pull requests, os arquivos gerados podem ser baixados no artefato `cv` da execução do workflow.

O estilo do PDF pressupõe a estrutura atual dos arquivos: `#` com o nome, seguido de dois parágrafos (o nome completo e a linha com cargo e cidade) e da lista de contatos; `##` para as seções; `###` para cada cargo, seguido de uma linha em negrito com empresa e período.

Para gerar localmente (Python 3 e Chrome, Chromium ou Edge; a variável de ambiente `CHROME` aponta outro executável):

```powershell
python -m pip install -r scripts/requirements-cv.txt
```

```powershell
python scripts/build_cv.py
```

A saída vai para `_site/cv/` (ignorada pelo git); outro destino pode ser passado como argumento.

### `llms.txt`

O arquivo [`llms.txt`](llms.txt), na raiz, segue a proposta [llms.txt](https://llmstxt.org/) (versão 2.1, novembro de 2026) e serve para LLMs e agentes lerem o site sem precisar interpretar o HTML: título (H1), resumo (citação), orientações e fatos principais, e seções H2 com listas de links comentados (páginas, currículos, seções, perfis, contribuições, repositórios e música). Está em inglês, com links para as duas versões do site.

- Os fatos resumem `en/index.html`; ao mudar o conteúdo do site, atualize também o `llms.txt`. Mantenha o padrão de texto do site (terceira pessoa, sem travessão) e nenhum dado que as páginas não publiquem: o telefone, por exemplo, só aparece nos currículos para os quais o arquivo aponta.
- As páginas apontam para ele com `<link rel="describedby">`, a forma de descoberta da proposta.
- O `scripts/check_site.py` confere o H1 e se cada link para o próprio site leva a uma página e âncora existentes.
- Não há versões Markdown das páginas (`index.md`), que a proposta recomenda mas não exige. No lugar delas, o arquivo aponta para os currículos em Markdown de `/cv/` (veja [Currículo](#currículo-cv)), que resumem a carreira em duas páginas; se os nomes dos arquivos mudarem, atualize os links.

## Identidade visual

Todos os tokens ficam no início de `assets/css/main.css`, em `:root`:

- **Cores:** `--c-bg`, `--c-surface`, `--c-text`, `--c-muted`, `--c-line`, `--c-accent`, `--c-accent-bg`, `--c-focus`. Cada uma usa `light-dark(claro, escuro)`, então os dois temas ficam lado a lado. A cor de destaque é um verde-petróleo sóbrio (`#1f5f5b` no claro, `#7fc4ba` no escuro). Ao trocar cores, mantenha contraste mínimo de 4,5:1 para texto (WCAG AA).
- **Tipografia:** `--font-sans` (Inter, texto) e `--font-display` (Manrope, nome e títulos); escala em `--fs-*`.
- **Espaçamento e forma:** `--space-*`, `--radius`, `--measure` (largura de leitura), `--container`.

O favicon (`favicon.svg`) e o `apple-touch-icon.png` usam a mesma cor de destaque; a imagem `og-image.jpg` (1200×630) foi gerada a partir do retrato, com o nome em Manrope e o restante do texto em Inter.

### Camada psicodélica (`assets/css/psychedelic.css`)

Um arquivo separado, carregado depois de `main.css` em todas as páginas, acrescenta um toque psicodélico leve, só em CSS (sem JavaScript):

- manchas de cor suaves no fundo, que giram e mudam de tom conforme a rolagem;
- barra de progresso de rolagem com gradiente de arco-íris no topo;
- gradiente iridescente no nome e nos títulos de seção, que desliza com a rolagem;
- anel colorido em volta do retrato, que gira na primeira tela;
- cartões que sobem de leve ao entrar na tela e ganham uma borda iridescente quando estão no meio dela;
- uma leve lavagem de cor na seção de música e sublinhado ondulado nos links ao passar o mouse.

Os efeitos de rolagem usam `animation-timeline: scroll()` / `view()` dentro de `@supports`; navegadores sem suporte ficam com o visual estático. Os tokens `--psy-*` no início do arquivo definem as cores (com `light-dark()`, para os dois temas); as cores de texto do gradiente mantêm contraste mínimo de 4,5:1. Para suavizar, reduza a opacidade das cores `--psy-blob*` ou os ângulos dos `@keyframes`; para desligar tudo, basta remover a linha `<link rel="stylesheet" href="…/psychedelic.css">` das quatro páginas.

Com `prefers-reduced-motion: reduce`, nenhum movimento é aplicado (a barra de progresso some e o resto fica estático, só com as cores). Na impressão o arquivo não tem efeito (tudo fica dentro de `@media screen`), e no modo de alto contraste do Windows (`forced-colors`) as camadas decorativas são removidas.

### Tema claro/escuro

Por padrão o site segue o tema do sistema operacional (`prefers-color-scheme`). O botão no cabeçalho permite escolher manualmente; a escolha é salva em `localStorage` (`theme`) e aplicada antes da renderização por um pequeno script inline no `<head>`, evitando o "piscar" de tema. Sem JavaScript, o botão fica oculto e o tema do sistema é usado.

## Idiomas

- URLs independentes: `/pt-br/` e `/en/`, cada uma com `lang`, `canonical` próprio e `hreflang` recíproco (`pt-BR`, `en` e `x-default` → `/`).
- **Raiz (`/`)**: usa a preferência salva (`localStorage` `lang`); se não houver, a primeira entrada portuguesa ou inglesa de `navigator.languages`; caso contrário, inglês. Sem JavaScript, mostra links para as duas versões.
- **Seletor de idioma** (PT/EN no cabeçalho): são links comuns entre as versões; ao clicar, a escolha é salva e passa a valer na raiz.
- Acessar `/pt-br/` ou `/en/` diretamente **nunca** redireciona.
- **Search Console:** é esperado que `/en/` apareça como "Cópia, o Google e o usuário selecionaram uma página canônica diferente", com a raiz como canônica. O Googlebot executa o redirecionamento da raiz, chega a `/en/` e trata as duas URLs como a mesma página: indexa a raiz com o conteúdo em inglês, e `/pt-br/` continua indexada à parte. Isso não prejudica a busca, porque quem clica no resultado em inglês cai na raiz e é levado ao idioma do navegador. Só deixaria de acontecer se a raiz parasse de redirecionar na primeira visita. Também é esperado `http://matheusneder.com/` em "Página com redirecionamento" (vai para HTTPS).

## Dependências externas

O site renderiza sem nenhum serviço externo. As únicas requisições a terceiros acontecem **por ação do visitante**:

- **YouTube (`youtube-nocookie.com`)**: o vídeo da seção de música só é carregado ao clicar na miniatura (que é local). Sem JavaScript, o clique abre o vídeo no YouTube.
- Links externos (LinkedIn, GitHub, Escavador, Spotify, YouTube, Whiplash.Net) abrem em nova aba com `rel="noopener"`.

Não há analytics, cookies, fontes de CDN nem hotlinking.

## Origem e licença dos recursos

| Recurso | Origem | Licença / uso |
| --- | --- | --- |
| Retrato (`matheus-neder-portrait*.webp`, base do `og-image.jpg`) | Foto de perfil pública do GitHub de Matheus Neder | Imagem do próprio autor do site |
| `neder-and-gray.webp` | Imagem do canal do YouTube Neder & Gray | Material do próprio projeto musical do autor |
| `neder-and-gray-driving-all-through-the-night.webp` | Capa exibida no perfil de artista no Spotify | Arte do próprio projeto musical do autor; confirme os direitos de uso com o ilustrador, se aplicável |
| `video-theres-only-one-thing-on-my-mind.webp` | Miniatura do vídeo do autor no YouTube | Material do próprio projeto musical do autor |
| Inter | rsms/inter via Fontsource | SIL Open Font License 1.1 (`assets/fonts/OFL-inter.txt`) |
| Manrope | Mikhail Sharanda via Fontsource | SIL Open Font License 1.1 (`assets/fonts/OFL-manrope.txt`) |
| Ícones de marca (GitHub, YouTube, Spotify, LinkedIn) | Simple Icons | CC0 1.0; as marcas pertencem aos respectivos titulares |
| Ícone do Escavador | Símbolo do logotipo oficial em escavador.com, em uma só cor | Marca do Escavador, usada apenas para identificar o link do perfil |
| Ícones de interface (e-mail, sol, lua, seta) | Lucide | ISC |
| Favicon, `apple-touch-icon.png`, `og-image.jpg` | Criados para este site | Não se aplica |

## Fontes do conteúdo

- Currículo fornecido pelo autor (fonte principal de todas as informações profissionais).
- GitHub (`github.com/matheusneder`): repositórios e pull requests citados, todos verificados como incorporados aos projetos.
- Whiplash.Net (2013), canal do YouTube e perfil no Spotify: informações da seção de música.
- Perfil do LinkedIn (seção Voluntariado): informações do trabalho voluntário na PUC Minas.

Dados pessoais do currículo que não agregam à apresentação profissional (estado civil, idade) não foram publicados.

## Decisões técnicas

- **Uma página por idioma, sem i18n via JavaScript:** o conteúdo completo está no HTML, o que favorece indexação, compartilhamento e acessibilidade.
- **Single-page com âncoras:** navegação contínua; no celular, o menu vira uma faixa rolável horizontal (sem menu "hambúrguer", que dependeria de JS).
- **Sem JavaScript, nada se perde:** conteúdo, navegação, seletor de idioma e vídeo (como link) funcionam; o JS só adiciona alternância de tema, persistência de idioma, destaque da seção atual e carregamento do vídeo sob demanda.
- **Desempenho:** duas fontes variáveis (~73 KB no total) pré-carregadas, imagens em WebP com dimensões explícitas (sem *layout shift*), `loading="lazy"` fora da primeira dobra, `fetchpriority="high"` no retrato, um CSS e um JS pequenos.
- **Acessibilidade (WCAG 2.2 AA como referência):** HTML semântico, link "pular para o conteúdo", foco visível, rótulos em controles e links de ícone, texto alternativo descritivo em todas as imagens, contraste verificado nos dois temas, suporte a `prefers-reduced-motion`. Nenhuma imagem usa `alt=""`, nem a miniatura do vídeo: o Site Scan do Bing Webmaster Tools aponta `alt` vazio como ausente, e o `scripts/check_site.py` falha nesse caso.
- **SEO:** títulos e descrições por idioma, `canonical`, `hreflang` com `x-default`, Open Graph, `robots.txt`, `sitemap.xml` com alternates e JSON-LD (`WebSite`, `ProfilePage`, `Person`). O deploy avisa o IndexNow das páginas alteradas (veja [IndexNow](#indexnow-bing-e-outros-buscadores)).
- **LLMs:** `llms.txt` na raiz com o resumo do perfil e os links comentados (inclusive para os currículos em Markdown), descoberto pelas páginas via `rel="describedby"`.
- **Sem barras de proficiência:** competências agrupadas por área, com as tecnologias usadas na prática.
