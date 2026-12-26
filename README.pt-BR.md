# lean-agents

Um `AGENTS.md` enxuto mais skills modulares para agentes de codigo que leem arquivos e rodam comandos: Antigravity, Claude Code, Codex, Cline, Cursor e similares.

A ideia e simples. Um arquivo curto com as regras que sempre valem, e skills pequenas que o agente carrega so quando a tarefa pede. Sem prompt gigante, sem saida generica.

## Por que

A maioria dos setups de agente falha de dois jeitos: um arquivo de instrucoes enorme que o agente ignora, ou nenhuma instrucao, e cada sessao comeca do zero preenchendo lacuna com chute.

O lean-agents fica no meio: nucleo com menos de 100 linhas e skills focadas com gatilho claro, passos concretos e criterio de pronto.

## O que tem dentro

- `templates/AGENTS.md`: modelo do nucleo enxuto.
- `templates/SPEC.md`: objetivo, usuarios, escopo, marcos e criterio de pronto.
- `skills/`: spec-first, triage, code-review, research-brief e godot-asset-check.
- `tools/validate.py`: valida o tamanho do nucleo e o formato das skills. Sem dependencias.
- `docs/quality-gate.md`: a regra central do projeto e por que ela existe.
- `examples/`: AGENTS.md preenchido de um jogo indie pixel art real.

## Comeco rapido

```bash
git clone https://github.com/RafaelPernomian/lean-agents.git
cp lean-agents/templates/AGENTS.md seu-projeto/AGENTS.md
cp -r lean-agents/skills seu-projeto/skills
python3 lean-agents/tools/validate.py seu-projeto
```

## O quality gate

Se falta de contexto ou metodo fraco provavelmente gera resultado mediano ou generico, pare. Diga o que falta ou qual e o risco, proponha o caminho melhor ou pergunte antes. Preparacao util que nao trava premissa fraca esta sempre liberada. Atividade sozinha nao e progresso.

## Licenca

MIT. Use, faca fork, publique.
