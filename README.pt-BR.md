# Job Search Partner

[English](README.md) · [Español](README.es.md) · **Português (Brasil)**

> **Versão piloto.** Este kit está sendo testado com os primeiros usuários. Ele funciona, mas pode ter alguns defeitos. Seu feedback é bem-vindo na aba Issues.

O Job Search Partner transforma o Claude em um parceiro pessoal de busca de emprego. Ele entrevista você, melhora seu currículo, encontra vagas que combinam com o que você realmente quer, ordena essas vagas, envia as melhores por e-mail toda manhã e ajuda você a se candidatar e a se preparar para entrevistas.

Você não precisa entender de tecnologia. O Claude pergunta antes de enviar, se candidatar ou pagar qualquer coisa.

Ele funciona em inglês, espanhol e português do Brasil, com conhecimento pronto dos mercados de trabalho do **Reino Unido, Portugal, Espanha e Brasil**. Para qualquer outro país, ele pesquisa o mercado local durante a configuração.

## Como funciona

```mermaid
flowchart TD
    A[Você abre a pasta no Claude] --> B[Entrevista: o que você quer, onde, quanto]
    B --> C[Busca discreta ou aberta]
    C --> D[Revisão do currículo e currículo melhorado]
    D --> E{Ligar o Motor diário?}
    E -- Agora não --> F[Coach: busca quando você pedir]
    E -- Sim --> G[Alertas de vagas em uma etiqueta Job Alerts]
    G --> H[Toda manhã: alertas + busca na web + páginas das empresas]
    H --> I[Regras de pontuação fixas: lista de bloqueio, itens inegociáveis, o que você não gosta, suas prioridades]
    I --> J[Relatório por e-mail: melhores vagas, salário, link da jornada]
    J --> K[Você responde: investigate 3 7]
    K --> L[Olhada de perto: anúncio completo, checagem da empresa]
    F --> M[Ajuda para se candidatar: currículo ajustado, carta, formulário preenchido até o Enviar]
    L --> M
    M --> N[Acompanhamento e monitoramento da caixa de e-mail]
    N --> O[Preparação e simulação de entrevista]
    O --> P[Revisão semanal e ajustes]
    P --> Q[Vaga aceita: encerramento limpo]
```

## Duas formas de usar

| | **Coach** | **Motor** |
|---|---|---|
| Configuração | Nenhuma | Cerca de 15 minutos, depois que seu currículo estiver pronto |
| O que você recebe | Entrevista, revisão do currículo, buscas quando você pedir, ajuda para se candidatar, preparação para entrevistas | Tudo do Coach, mais uma busca toda manhã, ordenada e enviada por e-mail para o seu celular, e o acompanhamento dos e-mails das suas candidaturas |
| Precisa de | Claude | Claude, Python (o Claude pode instalar), Gmail ou Microsoft 365 conectado ao Claude |

Todo mundo começa pelo Coach. Você pode ligar o Motor a qualquer momento.

## O que você precisa

- Um **plano pago do Claude** (o Claude Code não faz parte do plano gratuito).
- O **aplicativo de computador do Claude** para Windows ou Mac.
- **Seu próprio computador.** Nunca use notebook, e-mail ou rede do trabalho para procurar emprego: as empresas normalmente conseguem ver o que acontece nos aparelhos delas.
- Para o Motor: um computador ligado na maioria das manhãs, com o aplicativo do Claude aberto. Se uma manhã falhar, a próxima execução recupera o atraso e avisa você.

As execuções diárias usam parte da cota do seu plano do Claude.

## Como começar

Siga o [START-HERE.md](START-HERE.md#comece-aqui). Em resumo: baixe esta pasta, abra na aba Code do aplicativo do Claude e digite **start**.

## O que ele nunca fará

- Se candidatar, enviar mensagem, publicar, se cadastrar ou pagar sem o seu sim claro. A única coisa que ele envia sozinho é o seu relatório diário, para o seu próprio e-mail.
- Clicar em Enviar em uma candidatura. Ele pode preencher um formulário para você e para, para que você confira e envie por conta própria.
- Pedir suas senhas, nem guardar números de documentos ou dados bancários.
- Abrir o LinkedIn em um navegador ou fazer varredura em qualquer site de vagas. As vagas do LinkedIn chegam pelos e-mails de alerta do próprio LinkedIn, então sua conta nunca corre risco.
- Inventar experiência ou números para o seu currículo.
- Mostrar vagas de empresas ou recrutadores que estejam na sua lista de bloqueio.

## Sua privacidade

Tudo sobre você (perfil, currículo, endereço, acompanhamento, relatórios) fica na pasta `my/` do seu computador. Essa pasta nunca é enviada para este projeto. O Claude processa suas informações para fazer o trabalho, sob a sua própria conta do Claude e os termos dela. Veja [docs/privacy.md](docs/privacy.md).

Quando a sua busca terminar, o kit orienta você a desligar tudo e apagar seus dados.

## O que tem nesta pasta

| Caminho | O que é |
|---|---|
| `START-HERE.md` | Como começar |
| `CLAUDE.md` | Instruções que o Claude segue nesta pasta |
| `AGENTS.md` | O mesmo, para outras ferramentas de IA para programar, como o Codex (somente modo Coach) |
| `phases/` | Roteiros passo a passo para cada etapa |
| `countries/` | Sites de vagas, convenções de currículo, contratos e salários de cada país |
| `template/` | Arquivos iniciais copiados para `my/` na configuração |
| `scripts/jobsearch.py` | O script de pontuação e de relatórios |
| `docs/` | Privacidade e notas para quem mantém o projeto |
| `my/` | Criada na configuração. Seus arquivos. Nunca compartilhados. |

## Usando com outras ferramentas de IA

Os roteiros são texto simples, então o modo Coach também funciona no OpenAI Codex e em outras ferramentas que leem o `AGENTS.md`. O Motor depende das tarefas agendadas e dos conectores de e-mail do Claude, então precisa do Claude.

## Como contribuir

Os arquivos de países são o lugar mais fácil para ajudar: se você conhece bem um mercado de trabalho, correções e novos países são muito bem-vindos. Por favor, nunca inclua dados pessoais de ninguém em uma issue ou pull request.

## Licença

MIT. Veja [LICENSE](LICENSE).
