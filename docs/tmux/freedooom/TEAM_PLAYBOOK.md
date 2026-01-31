# TEAM PLAYBOOK - Self-Evolving Lessons

**Purpose:** Structured knowledge base that evolves through sprint retrospectives. Based on ACE (Agentic Context Engineering) framework.

**Format:** Each bullet has `[ID] helpful=N harmful=N :: content`
- **ID**: Unique identifier (category-NNNNN)
- **helpful**: Count of times this lesson led to success
- **harmful**: Count of times following this lesson caused problems
- **content**: The specific, actionable lesson

**Categories:**
- `comm-NNNNN`: Communication patterns
- `sprint-NNNNN`: Sprint execution patterns
- `code-NNNNN`: Code quality patterns
- `infra-NNNNN`: Infrastructure patterns
- `role-NNNNN`: Role boundary patterns

**Maintenance:** SM updates after each sprint retrospective (Reflector → Curator flow)

---

## Communication Patterns

[comm-00001] helpful=1 harmful=0 :: Always use `tm-send` for cross-role communication. Raw `tmux send-keys` causes silent failures.

---

## Sprint Execution Patterns

[sprint-00001] helpful=1 harmful=0 :: TL must complete technical design BEFORE FE/BE implementation starts.

---

## Code Quality Patterns

*(Add lessons as they emerge from sprints)*

---

## Infrastructure Patterns

*(Add lessons as they emerge from sprints)*

---

## Role Boundary Patterns

[role-00001] helpful=1 harmful=0 :: FE owns frontend ONLY. BE owns backend ONLY. Cross-service actions require SM coordination.

---

## Bullet Management

**Last Updated:** *(date of last retro)*

**Next Bullet IDs:**
- comm-00002
- sprint-00002
- code-00001
- infra-00001
- role-00002

**Promotion Threshold:** Bullets with helpful >= 10 and harmful = 0 should be considered for permanent inclusion in role prompts.

**High Harmful = Valuable Warning:** Do NOT delete bullets just because harmful is high. High harmful means "we tried this, it hurt us" - that's critical preventative knowledge. Instead: refine with context ("Exception: ...") or split into conditional bullets. Only delete when technology/process no longer exists.

---

## How to Update (SM Workflow)

### After Each Sprint Retrospective:

1. **Reflector Step**: Identify lessons from sprint
   - What succeeded that we should repeat?
   - What failed that we should avoid?

2. **Curator Step**: Update playbook (LLM-based, no vector search needed)
   - Read playbook, THINK about duplicates
   - If lesson exists: increment counter
   - If new (verified not duplicate): add bullet
   - If lesson proved context-dependent: increment harmful AND refine

3. **Grow-and-Refine**:
   - Append new bullets with fresh IDs
   - High harmful? Refine with context or split - do NOT delete
   - Merge similar bullets when you notice redundancy

4. **Promote High-Value Bullets**:
   - Bullets with helpful >= 10, harmful = 0 → add to role prompts
