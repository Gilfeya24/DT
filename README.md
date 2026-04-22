# DT Fellowship Assignment: Daily Reflection Tree

This repository contains a deterministic end-of-day reflection agent built for the DeepThought fellowship assignment.

The product itself does not call any LLM at runtime. The reflection experience is encoded as a static decision tree with fixed options, deterministic routing, explicit state tallies, and template-based reflections.

## Repository Layout

- `tree/reflection-tree.json`: Primary reflection tree data
- `tree/tree-diagram.md`: Mermaid diagram of the branching structure
- `agent/run_reflection.py`: Runnable CLI agent that loads the tree from disk
- `transcripts/persona-1-transcript.md`: Sample run for a victim / entitled / self-centric path
- `transcripts/persona-2-transcript.md`: Sample run for a victor / contributing / altrocentric path
- `write-up.md`: Design rationale and psychological grounding

## How To Run

Interactive session:

```powershell
python agent/run_reflection.py
```

Replay a deterministic scripted path:

```powershell
python agent/run_reflection.py --answers "Draining,Wait for direction,Mostly others determined the outcome,Felt overlooked,Getting the acknowledgment I earned,I was not asked before decisions,Me and my workload,Trying to get through my own list first,What I need first"
```

The scripted mode is what produced the sample transcripts in `transcripts/`.

## Notes

- The tree is data-first and readable without running the agent.
- Every question uses fixed choices only.
- Routing is deterministic and audit-friendly.
- The existing ML project files in `src/`, `models/`, and `data/` were left untouched.
