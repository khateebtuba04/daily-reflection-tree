# Daily Reflection Tree
## A Deterministic End-of-Day Reflection Tool

> Built as part of the DeepThought DailyReflectionTree assignment.

---

## What This Is

A CLI-based end-of-day reflection tool that **walks an employee through a structured conversation** using a deterministic decision tree. No LLM, no AI, no randomness — just a well-designed tree of questions that branches based on your answers and ends with a personalized reflection.

The tool asks questions across **three psychological axes**:

| Axis | Spectrum |
|------|---------|
| Axis 1: Locus | Victim ↔ Victor (Internal vs. External Locus of Control) |
| Axis 2: Orientation | Entitlement ↔ Contribution (Psychological Entitlement vs. OCB) |
| Axis 3: Radius | Self-Centric ↔ Altrocentric (Self-focus vs. Self-Transcendence) |

---

## Repo Structure

```
/tree/
  reflection-tree.json       ← Part A: The full decision tree as structured data
  tree-diagram.md            ← Part A: Mermaid visual diagram of all branching paths

/agent/
  dt_agent.py                ← Part B: Python CLI that walks the tree

/transcripts/
  persona-1-transcript.md    ← Persona: Victim / Entitled / Self-Centric path
  persona-2-transcript.md    ← Persona: Victor / Contributing / Altrocentric path

write-up.md                  ← Design rationale (questions, branching, psychology)
README.md                    ← This file
```

---

## How to Run the Agent (Part B)

### Prerequisites
- Python 3.7+
- No third-party libraries required (uses only the standard library)

### Running

```bash
python agent/dt_agent.py
```

The agent will:
1. Load `tree/reflection-tree.json`
2. Walk you through the full reflection session
3. Branch deterministically based on your answers
4. Accumulate axis signals (internal/external, contribution/entitlement, altrocentric/selfcentric)
5. Display a personalized reflection summary at the end

---

## How to Read the Tree (Part A)

Open `tree/reflection-tree.json`. Each node has:

| Field | Purpose |
|-------|---------|
| `id` | Unique node identifier |
| `type` | Node type: `start`, `question`, `decision`, `reflection`, `bridge`, `summary`, `end` |
| `text` | What the user sees. `{A1_OPEN}` gets replaced with the user's earlier answer. |
| `options` | Fixed choices (questions only). Each option may carry a `signal` tag and `target`. |
| `routing` | Branching rules (decision nodes only). Routes by prior answers or signal tallies. |
| `target` | Next node ID (non-question nodes). |

### Node Types

| Type | What it does |
|------|-------------|
| `start` | Opens the session, auto-advances |
| `question` | Presents fixed options, waits for user input |
| `decision` | Routes silently based on prior answers or signal tallies |
| `reflection` | Shows an insight, employee presses Enter to continue |
| `bridge` | Transitions between axes, auto-advances |
| `summary` | End-of-session synthesis with interpolated state |
| `end` | Closes the session |

### Tree Stats

| Metric | Count |
|--------|-------|
| Total nodes | 27 |
| Question nodes | 9 |
| Decision nodes | 6 |
| Reflection nodes | 6 |
| Bridge nodes | 2 |
| Summary nodes | 2 |
| Start/End nodes | 2 |

---

## Viewing the Diagram

Open `tree/tree-diagram.md` in any Markdown viewer that supports Mermaid (e.g., GitHub, Obsidian, VS Code with Mermaid extension).

The diagram shows every branching path color-coded by node type:
- 🟢 Start / 🔴 End
- ❓ Questions (green)
- 🔀 Decision points (grey)
- 💡 Reflections (blue)
- 🌉 Bridges (purple)
- 📋 Summaries (blue/orange by persona)

---

## Key Design Constraints

1. **No LLM at runtime** — the agent makes zero API calls
2. **Determinism** — same answers always produce the same session
3. **No free text** — every question has 3–4 fixed options
4. **No moralizing** — reflections guide, not judge
5. **Sequential axes** — Axis 1 → 2 → 3, each building on the last

---

## Psychological Grounding

- **Axis 1**: Rotter (1966) Locus of Control; Dweck (2006) Growth Mindset
- **Axis 2**: Campbell et al. (2004) Psychological Entitlement; Organ (1988) OCB
- **Axis 3**: Maslow (1969) Self-Transcendence; Batson (2011) Perspective-Taking

Full citations and design rationale in [`write-up.md`](./write-up.md).
