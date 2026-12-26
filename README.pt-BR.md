# lean-agents

Um `AGENTS.md` enxuto mais skills modulares para agentes de código que leem arquivos e rodam comandos: Antigravity, Claude Code, Codex, Cline, Cursor e similares.

A ideia é simples. Um arquivo curto com as regras que sempre valem, e skills pequenas que o agente carrega só quando a tarefa pede. Sem prompt gigante, sem saída genérica.

## Por que

A maioria dos setups de agente falha de dois jeitos: um arquivo de instruções enorme que o agente ignora, ou nenhuma instrução, e cada sessão começa do zero preenchendo lacuna com chute.

O lean-agents fica no meio: núcleo com menos de 100 linhas e skills focadas com gatilho claro, passos concretos, armadilhas e critério de pronto.

## O que tem dentro

- `templates/AGENTS.md`: modelo do núcleo enxuto.
- `templates/SPEC.md`: objetivo, usuários, escopo, marcos e critério de pronto.
- `skills/`: spec-first, triage, code-review, research-brief, debugging, testing, delegation e godot-asset-check.
- `tools/validate.py`: valida o tamanho do núcleo e a estrutura das skills. Sem dependências, com testes unitários e CI.
- `docs/quality-gate.md`: a regra central do projeto e por que ela existe.
- `examples/`: AGENTS.md, SPEC.md e um exemplo de triage preenchidos a partir de fluxos reais.

## Começo rápido

```bash
git clone https://github.com/RafaelPernomian/lean-agents.git
cp lean-agents/templates/AGENTS.md seu-projeto/AGENTS.md
cp -r lean-agents/skills seu-projeto/skills
python3 lean-agents/tools/validate.py seu-projeto
```

## O quality gate

Se falta de contexto ou método fraco provavelmente gera resultado mediano ou genérico, pare. Diga o que falta ou qual é o risco, proponha o caminho melhor ou pergunte antes. Preparação útil que não trava premissa fraca está sempre liberada. Atividade sozinha não é progresso.

## Licença

MIT. Use, faça fork, publique.
