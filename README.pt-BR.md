# Dissect the Bull Skills

**Na era da IA, somar ficou de graça. Tirar continua caro.**

Dez skills que fazem o agente de código entender antes de cortar, ficar com 3 prioridades de 10, tirar em camadas, proteger o essencial e registrar cada corte.

[English](README.md)

## O problema

Peça um site a um agente e você recebe 30 botões, 3 menus e uma animação. Cada soma parece barata hoje e cobra depois em manutenção, confusão e lentidão para mudar. Tirar com segurança exige entender, e é isso que estas skills pedem primeiro ao agente.

As skills são escritas em inglês, com gatilhos em inglês e português. O agente conversa e escreve o `BULL.md` no seu idioma.

## Instalação

Clone o repositório e rode um comando. Leia as skills antes de instalar, como vale para qualquer skill de terceiro.

```bash
git clone https://github.com/thimatheus/dissect-the-bull-skills
```

Windows (PowerShell), dentro do seu projeto:

```powershell
powershell -ExecutionPolicy Bypass -File dissect-the-bull-skills\install\install.ps1 -Scope project -Dir .
```

macOS e Linux, dentro do seu projeto:

```bash
sh dissect-the-bull-skills/install/install.sh --scope project --dir .
```

- Para todos os seus projetos: `-Scope user` (`--scope user`).
- Só Claude Code: `-Agent claude`. Só os outros: `-Agent agents`. O padrão é os dois.
- Uma skill só: `-Skill bull-ux` (`--skill bull-ux`). Cada uma funciona sozinha.
- Atualizar: `git pull` e rodar o mesmo comando. Ele substitui as skills instaladas, inclusive edições locais nelas, e nunca mexe no seu `BULL.md`.
- Desinstalar: acrescente `-Uninstall` (`--uninstall`). Só saem as pastas que o instalador criou.

**Manual:** copie as pastas de dentro de `skills/` para `.claude/skills/` (Claude Code) ou `.agents/skills/` (Codex, Gemini CLI, Copilot, Cursor), no projeto ou na sua pasta de usuário.

## Primeiro uso

```text
Dissecar o touro: onde estamos no método e o que dá para tirar daqui?
```
```text
Este app está inchado. Simplifique, mas proponha antes de apagar qualquer coisa em uso.
```
```text
Tenho uma ideia de app. Me ajude a validar antes de codar.
```
```text
Dissect the bull: where are we and what is the next step?
```

Para forçar uma skill: `/dissect-the-bull` no Claude Code, `$dissect-the-bull` no Codex (não verificado), ou cite o nome no pedido.

## As dez skills

| Skill | Fase | Quando chamar |
|---|---|---|
| `dissect-the-bull` | Todas | Próximo passo ou revisão do produto inteiro |
| `bull-discovery` | Descoberta | Problema ou usuário ainda não comprovado |
| `bull-product` | Produto | Escopo, backlog ou pedido de feature nova |
| `bull-ux` | Experiência | Telas, toques, campos ou textos demais; design com cara de IA |
| `bull-architecture` | Arquitetura | Stack, serviços, dependências, abstração |
| `bull-data` | Dados | Tabelas, campos, contratos, integrações |
| `bull-build` | Construção | Implementar sem excesso |
| `bull-quality` | Qualidade | O que testar e o que parar de testar |
| `bull-release` | Entrega | Deploy, retorno, alertas, manual de operação |
| `bull-evolve` | Evolução | Produto no ar, com uso real |

## O protocolo em resumo

1. Entender antes de tirar.
2. Decompor até o elemento básico.
3. Listar até 10, ficar com 3, estacionar o resto com condição para voltar.
4. Tirar em camadas: pelo, gordura, músculo. O esqueleto fica.
5. Teste do touro: ainda é o touro?
6. Registrar o corte.

As prioridades giram. Cada uma tem um **pronto quando**. Cumpriu, sai da lista, e você escolhe o que entra na vaga. Nunca uma quarta.

Em produto que as pessoas já usam, o padrão é **congelar, não cortar**: o que está fora das prioridades continua funcionando e só recebe correção. Remover só quando você pedir.

Segurança, acessibilidade, privacidade, obrigação legal, integridade de dado e observabilidade mínima nunca são gordura. Corte destrutivo exige a sua aprovação. São instruções a um agente, não uma trava técnica: revise o que ele muda.

## BULL.md

Um arquivo na raiz do seu projeto guarda a essência, as 3 prioridades, o esqueleto protegido, cada corte com motivo e condição de retorno, e o que está estacionado. Versionado com o código, ele evita que a próxima sessão ou o próximo agente rediscuta o mesmo. Veja o [modelo](skills/dissect-the-bull/templates/BULL.md), um [exemplo preenchido](skills/dissect-the-bull/examples/BULL.example.md) e o [exemplo completo](examples/full-walkthrough/README.md). Projeto já em andamento? Veja o [guia de adoção](docs/adopting.md).

## Antes e depois

Antes: início, catálogo, produto, carrinho e checkout, 9 toques e 6 campos para reservar pão.
Depois: uma lista e uma barra de confirmação, 3 toques. Pagamento estacionado até as faltas passarem de 5%. Rótulos e confirmação de cancelamento mantidos.

(Exemplo fictício, não é resultado medido.)

## Compatibilidade

Descoberta de pastas conferida em 22/12/2026, rodando cada CLI com skills-sonda:

| Agente | `.claude/skills` | `.agents/skills` | Comportamento testado com estas skills |
|---|---|---|---|
| Claude Code 2.1.355 | sim | não | sim, veja os [resultados](evals/results/README.md) |
| Codex CLI 0.179.0 | não | sim | não |
| Gemini CLI 0.74.1 | não | sim | não |
| GitHub Copilot CLI 1.0.129 | sim (projeto) | sim | não |
| Cursor | documentado | documentado | não, e a descoberta não foi executada |

Limites conhecidos:
- A skill é acionada pela descrição. Pode falhar ou disparar demais; cite o nome quando importar.
- Na conferência sem login, o Codex CLI 0.179.0 listou todas as skills, inclusive as nativas, só com nome e caminho, sem descrição. No Codex, cite a skill que você quer.
- Instalar nas duas pastas pode mostrar duplicadas em agentes que leem ambas. Use `-Agent` para escolher uma.
- Codex, Gemini e Claude Code limitam o texto de descrições que carregam. Com muitas outras skills, algumas podem ser encurtadas ou omitidas.
- O Gemini CLI pede consentimento ao ativar uma skill.
- O `install.ps1` passa no CI em Windows, com PowerShell 7 e Windows PowerShell 5.1.
- O `install.sh` passa no CI em Linux e macOS.

Outros instaladores (`npx skills add`, `gh skill install`) leem este formato, mas o comportamento deles com este repositório não foi verificado a partir do GitHub.

## Inspiração e crédito

A ideia veio de [um vídeo de Flavia Tozzi](https://www.instagram.com/reel/DhOqI4jxFX8/) sobre simplificação por subtração, a partir dos estudos de touro de Picasso. Este projeto é independente, sem vínculo nem endosso da autora ou da empresa dela.

## Leitura relacionada

Subtração não é novidade. Vale ler: [frontend-design](https://github.com/anthropics/skills/blob/main/skills/frontend-design/SKILL.md) (design visual autoral), [uno-reverse](https://github.com/danicat/skills/blob/main/workflows/uno-reverse/SKILL.md) (revisão contrária de desenhos), [subtract-before-you-add](https://github.com/backnotprop/pstack/blob/main/skills/principle-subtract-before-you-add/SKILL.md) (princípio de sequência), [skills-for-humanity design simplicity](https://github.com/human-avatar/skills-for-humanity/blob/main/docs/design/simplicity.md) (teste de remoção por elemento), [simplicity-lens](https://github.com/xxuejie/simplicity-driven-design-skills) (revisão de desenho que registra decisões) e [Unhobble](https://gist.github.com/dolphin278/20efff99431833e8a3762b4252925c1d) (enxugar instruções de agente). O recorte aqui é outro: o ciclo inteiro do produto, uma memória de cortes compartilhada e proteções que não se negociam.

## Contribuição, licença, segurança

Toda proposta precisa dizer o que remove. Skill nova provavelmente exige fundir ou aposentar outra. Veja [CONTRIBUTING](CONTRIBUTING.md), [código de conduta](CODE_OF_CONDUCT.md), [segurança](SECURITY.md), [changelog](CHANGELOG.md). [MIT](LICENSE).
