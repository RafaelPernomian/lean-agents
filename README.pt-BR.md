# lean-agents

[![validate](https://github.com/RafaelPernomian/lean-agents/actions/workflows/validate.yml/badge.svg)](https://github.com/RafaelPernomian/lean-agents/actions/workflows/validate.yml)
[![license: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[Read in English](README.md)

Um `AGENTS.md` enxuto mais skills modulares para agentes de código. Um
arquivo curto com as regras que sempre valem, e skills pequenas
escritas para carregar só quando a tarefa combina com o gatilho delas,
quando a ferramenta suporta isso.

Status: v0.1, início. Uso essa estrutura nos meus fluxos com agentes;
as [sessões de campo](docs/field-sessions.md) registram uso real com
datas e limites, começando pela construção deste repositório. Esta é a versão resumida; o
[README em inglês](README.md) é a referência completa.

## Veja funcionando

O validador rejeita template não editado, em vez de abençoar saída
genérica:

```text
$ python3 tools/validate.py seu-projeto
FAIL: AGENTS.md still has template placeholders: <command>, <languages, frameworks, runtime versions>, <main files or folders>, <one sentence, what this project is and for whom>. Edit them before validating.
```

O scorer de triage ranqueia com desconhecidos sinalizados e corte de
capacidade:

```text
$ python3 tools/triage.py examples/triage-input.csv --weights deadline=3,value=3,blocker=2,visibility=1 --capacity 3
#   total   item                                    unknown
1   94.4    Invoice consent client A                -
2   75.6    Funding proof of execution              -
3   57.8    Deal registration refused               -
            --- capacity cut: below this line waits ---
4   30.0    Certification campaign                  -
5   28.9    Partner event swag                      deadline
6   5.6     Dashboard polish                        visibility

Sensitivity: order is stable under 20 percent weight moves.
```

## Por que eu criei isso

Em dezembro de 2026 meu agente pessoal montou um pipeline completo de
produção para o meu jogo indie a partir de um resumo de perfil de duas
linhas, porque eu toquei numa opção sem querer e ele executou em vez de
perguntar. O kit era polido e inútil: sem documento de design, sem
tamanho de sprite, sem marco. Na mesma semana ele montou uma lista de
presente por preço e frete, incluindo uma série que a pessoa já tinha
completa. Nas duas vezes o agente tinha habilidade de sobra e contexto
de menos, e escolheu atividade em vez de perguntar. A correção que eu
dei virou o quality gate. A história completa está em
[docs/quality-gate.md](docs/quality-gate.md).

## O que tem dentro

- [AGENTS.md](AGENTS.md): o núcleo deste próprio repositório. Ele usa o próprio sistema.
- [templates/AGENTS.md](templates/AGENTS.md) e [templates/SPEC.md](templates/SPEC.md): modelos enxutos.
- [skills/](skills/README.md): dez skills com gatilho positivo e negativo, incluindo spreadsheet-data e executive-writing, do meu uso diário em operações, e godot-asset-check como exemplo de skill de domínio.
- [tools/validate.py](tools/validate.py), [tools/triage.py](tools/triage.py) e [tools/check_assets.py](tools/check_assets.py): ferramentas sem dependências, com testes e CI.
- [docs/](docs/README.md): o quality gate e como as três camadas funcionam.
- [examples/](examples/README.md): exemplos trabalhados a partir de fluxos reais, com dados sintéticos identificados.

## Começo rápido

Requer Python 3.9+ para as ferramentas. O Markdown funciona sem ele.

```bash
git clone https://github.com/RafaelPernomian/lean-agents.git
mkdir -p seu-projeto
cp lean-agents/templates/AGENTS.md seu-projeto/AGENTS.md
cp -r lean-agents/skills seu-projeto/skills
```

Windows PowerShell:

```powershell
git clone https://github.com/RafaelPernomian/lean-agents.git
New-Item -ItemType Directory -Force seu-projeto
Copy-Item lean-agents\templates\AGENTS.md seu-projeto\AGENTS.md
Copy-Item -Recurse lean-agents\skills seu-projeto\skills
```

Se `seu-projeto/skills` já existir, una as pastas com cuidado: copiar
por cima pode aninhar um segundo `skills/` dentro do primeiro.
Depois edite `seu-projeto/AGENTS.md`: objetivo, stack, comandos reais,
o que não fazer. Apague as skills que não vai usar e apague também as
linhas delas na seção `## Skills`. Só então valide,
porque o validador rejeita placeholder esquecido:

```bash
python3 lean-agents/tools/validate.py seu-projeto
```

## Compatibilidade, com honestidade

`AGENTS.md` é lido nativamente pelo Codex e por uma lista crescente de
ferramentas. As skills são Markdown com frontmatter; como cada
ferramenta as descobre varia, e eu não afirmo testado o que não testei.
A tabela completa, ferramenta por ferramenta, está no
[README em inglês](README.md#tool-compatibility-honestly).

## O quality gate

Se falta de contexto ou método fraco provavelmente gera resultado
mediano ou genérico, pare. Diga o que falta ou qual é o risco, proponha
o caminho melhor ou pergunte antes. Preparação que não trava premissa
fraca está sempre liberada.

## Limitações

- Skills são instruções, não garantias. O gatilho depende da ferramenta.
- O quality gate pode perguntar demais se mal calibrado.
- Uma sessão de campo documentada até aqui, a construção deste
  repositório; ainda sem avaliação independente. A v0.2 é sessões
  reais fora dele.

## Contribuindo

Issues e pull requests são bem-vindos. Relato de uso real, inclusive
quando uma skill gerou saída genérica, é a contribuição mais útil.
Veja [CONTRIBUTING.md](CONTRIBUTING.md).

## Licença

[MIT](LICENSE).
