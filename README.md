# Robô Achados do Garimpo — Instagram (custo zero)

Busca ofertas na Shopee com o seu link de afiliado, cria a arte do post, publica no
Instagram **5 vezes por dia** e mantém uma **página de links** (para colocar na bio)
onde o seguidor acha o produto pelo código do post.

Tudo grátis: API Shopee Afiliados + API do Instagram + GitHub (Actions e Pages).

> Por que "link na bio + código"? O Instagram não deixa clicar em links na legenda.
> O post mostra "CÓDIGO #12", a pessoa abre a página da bio e toca na oferta #12.

---

## Configuração (uma vez só, uns 30 min; é mais fácil no computador)

### 1. GitHub
1. Crie uma conta grátis em github.com.
2. Crie um repositório **público** chamado `robo-ofertas` e envie todos estes arquivos
   (botão *Add file → Upload files* e arraste a pasta inteira, inclusive `.github`).
3. Em **Settings → Pages**: *Source* = `Deploy from a branch`, *Branch* = `main`, pasta `/docs`.
   Anote o endereço que aparece (ex.: `https://seuusuario.github.io/robo-ofertas/`).
4. (Já configurado: `pagina_links` aponta para ofertas.achadosdogarimpo.com.br, domínio próprio em docs/CNAME.)

### 2. Shopee (você já tem acesso)
No painel do Shopee Afiliados → *Open API*, copie o **App ID** e o **Secret**.

### 3. Instagram
1. O @achadosdogarimpopromo precisa ser conta **Profissional** (Criador ou Empresa).
2. Em developers.facebook.com → *Meus apps → Criar app* → caso de uso
   **"Gerenciar mensagens e conteúdo no Instagram"**.
3. Em *API do Instagram com login do Instagram* → **Gerar tokens de acesso** →
   adicione sua conta e autorize (permissão `instagram_business_content_publish`).
4. Copie o **token** e o **ID da conta do Instagram** mostrados ali.
   (O app pode continuar em "modo de desenvolvimento": ele só posta na sua própria conta.)

### 4. Guardar as senhas no GitHub (nunca coloque no código)
No repositório: **Settings → Secrets and variables → Actions → New repository secret**:

| Nome | Valor |
|---|---|
| `SHOPEE_APP_ID` | App ID da Shopee |
| `SHOPEE_SECRET` | Secret da Shopee |
| `IG_TOKEN` | Token do Instagram |
| `IG_USER_ID` | ID da conta do Instagram |
| `GH_PAT` | (opcional) token do GitHub para renovar o token do Instagram sozinho* |

\* Crie em github.com → *Settings → Developer settings → Fine-grained tokens*, só para este
repositório, com permissão **Secrets: Read and write**. Sem ele, o token do Instagram
vence em 60 dias e você precisa gerar outro manualmente.

### 5. Ligar
1. Aba **Actions** → ative os workflows se pedir.
2. Abra **"Postar ofertas no Instagram" → Run workflow** para testar na hora.
3. Coloque o endereço da página (passo 1.3) na **bio do Instagram**.

Pronto: a partir daí ele posta sozinho às 9h, 12h, 15h, 18h e 21h.

---

## Ajustes (arquivo `config.yaml`)
- `palavras_chave`: o que buscar (troque à vontade).
- `desconto_minimo`, `nota_minima`, `vendas_minimas`, `preco_maximo`: filtros de qualidade.
- `posts_por_rodada`: posts a cada horário (recomendado 1; muitos posts seguidos cansam o seguidor).
- Horários: linha `cron` em `.github/workflows/postar.yml` (horário UTC = Brasília + 3h).

## Guias de compra (site para o Google)
Cada arquivo em `guias/*.yaml` vira uma página em `ofertas.achadosdogarimpo.com.br/guias/<slug>/`.
O texto (introdução, "como escolher", perguntas) fica no YAML; os produtos, preços e links de
afiliado são buscados na Shopee todo dia às 3h10 pelo workflow **"Atualizar guias de compra"**.
- **Novo guia:** copie `guias/air-fryer-barata.yaml`, troque `slug`, textos e `buscas`.
  Use `publicar_a_partir` para deixar guias prontos que entram no ar um por dia.
- **Testar sem API:** `python bot/guias.py teste` (não suba o resultado do teste).
- O robô também gera `docs/sitemap.xml` e `docs/robots.txt` para o Google achar as páginas.

## Se algo der errado
Aba **Actions** → clique na execução com ❌ → a mensagem diz se o problema foi na Shopee,
na imagem ou no Instagram. Os erros mais comuns são token vencido e uma conta que não é Profissional.

## Testar sem APIs
`python bot/main.py teste` gera artes e página com produtos fictícios em `docs/`.

---

## Caçador de Nichos (YouTube)

`bot/nichos.py` + `.github/workflows/nichos.yml` + `nichos.yaml`.
Toda segunda acha canais NOVOS (até 3 meses) com vídeos bombando nas palavras do
`nichos.yaml`, analisa concorrentes (outliers, palavras que bombam, canais parecidos)
e publica em **ofertas.achadosdogarimpo.com.br/nichos/** (fora do Google).
Para rodar na hora: *Actions → Caçador de Nichos → Run workflow* (dá para digitar
palavras ou um concorrente). Precisa do segredo `YOUTUBE_API_KEY`.
