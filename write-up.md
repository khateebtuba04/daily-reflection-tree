# Design Write-Up: Daily Reflection Tree

**Candidate:** Submitted for DeepThought Assignment — DailyReflectionTree
**Stack:** Python CLI (agent) + JSON (tree) + Mermaid (diagram)

---

## 1. Why These Specific Questions

The goal was to surface psychological states that the employee might not consciously recognize. This forced a design constraint: the questions had to feel like natural conversation, not a personality quiz. Three principles guided question selection:

**Honesty over leading language.** In Axis 1 (Locus), the option "I got lucky" is deliberately included alongside "I prepared well" — both are valid, non-shameful answers. This is important: someone who genuinely believes external forces drove their outcomes should have a home. A tree that forces people into sounding agentic isn't measuring locus of control, it's performing it.

**Behavioral anchors, not abstract values.** Instead of asking "Do you have a growth mindset?" (which no one answers honestly), we ask "When things got difficult, what was your first instinct?" — a behavioral reconstruction of a real moment. This is inspired by how Rotter's Internal-External Locus of Control Scale (1966) structures items: paired preferences between real-world outcomes rather than self-assessments of character.

**The progression reveals the narrative.** Axis 1 routes by the emotional quality of the day (Tough/Frustrating vs. Productive/Mixed) — because the same level of agency *feels* different depending on how the day went. The opening word sets the frame, and the second question within each axis deepens it. By Axis 3, the employee has already answered two sets of questions; the shift from "How did YOU handle things?" to "Who else was in the picture?" lands more naturally because of the contextual buildup.

---

## 2. Branching Design and Trade-offs

The branching logic uses a **signal tally system**: each question option carries a `signal` tag (`axis1:internal`, `axis2:contribution`, etc.), and decision nodes route by comparing accumulated tallies.

**Why tallies instead of single-question routing?**

A single answer can be a mood. A pattern across two answers is a signal. Routing only by `A1_OPEN` (one word for the day) would be too crude. By asking a follow-up and tallying both signals, the system creates a weak form of convergent validity — if someone says "Frustrating" *and* picks "Feel stuck," the routing to the external-locus reflection is more confident than if they said "Frustrating" but picked "Push through alone" (internal signal).

**The trade-off:** This means the tree has fewer pure branches and more aggregate routing. Some paths that look distinct at the question level converge at the decision node. This was a deliberate choice: a smaller, cleaner tree with well-calibrated questions beats a deep but arbitrary tree.

**What I'd improve with more time:**

- Add a **third question per axis** before the reflection node, giving the tally more resolution (avoid 1-1 ties defaulting to one path arbitrarily)
- Design **axis-to-axis interpolation**: the opening question in Axis 2 could reference the Axis 1 answer — e.g., "You said today was Frustrating — in that space, what did you give?"
- Add a **"tip" node** at the end: a single concrete behavior suggestion per axis profile combination (e.g., "Tomorrow, spend 5 minutes at the start of a task writing down the one thing YOU can control about it")

---

## 3. Psychological Sources

| Axis | Primary Source | Key Insight Applied |
|------|---------------|---------------------|
| **Axis 1 (Locus)** | Rotter, J.B. (1966). *Generalized expectancies for internal vs. external control of reinforcement.* Psychological Monographs | IE scale pairs present behavioral preferences, not aspirational values. Options designed accordingly. |
| **Axis 1 (Growth Mindset)** | Dweck, C.S. (2006). *Mindset: The New Psychology of Success.* | Fixed vs. Growth framed as "what made it happen" attribution — process ("I prepared") vs. luck ("circumstances") |
| **Axis 2 (Entitlement)** | Campbell, W.K. et al. (2004). *Psychological Entitlement: Interpersonal consequences and validation of a self-report measure.* JPSP | Entitlement shows up as tracking debts before contributions. Translated into "what were you hoping for?" framing. |
| **Axis 2 (Contribution)** | Organ, D.W. (1988). *Organizational Citizenship Behavior.* | OCB is discretionary and beyond formal role requirements. Captured through "without being asked" and "natural" options. |
| **Axis 3 (Radius)** | Maslow, A.H. (1969). *Theory Z.* Journal of Transpersonal Psychology | Self-transcendence as widening circle of concern. Operationalized through "who comes to mind" as a radius question. |
| **Axis 3 (Perspective-Taking)** | Batson, C.D. (2011). *Altruism in Humans.* | Empathy as cognitive act, not emotional one. Reflected in "how does their experience change how you see yours?" |

---

## 4. What I'd Improve With More Time

1. **Branching resolution per axis** — add a third question to each axis to reduce tie ambiguity and allow more nuanced persona routing
2. **Cross-axis narrative threading** — pass state answers forward so reflections explicitly reference earlier answers. Currently implemented via `{A1_OPEN}` interpolation; more of this across axes would make the conversation feel truly continuous
3. **Customizable personas** — let the reflection nodes carry 2-3 alternate phrasings per axis-combination to avoid repetition in daily use
4. **Web UI with history** — render the session in a browser interface and store the axis profiles over time, so employees can see their reflection arc across weeks
5. **Validate question clarity** — use A/B testing to check whether users distinguish between option pairs within questions (especially Axis 2's "I waited for the team" vs. "For people to just do their jobs")
