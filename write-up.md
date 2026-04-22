# Design Rationale

## Why These Questions

I designed the tree to feel like a tired employee could still answer honestly at the end of a long day. That meant avoiding abstract psychology language in the user-facing prompts. Instead of asking directly about agency, entitlement, or self-transcendence, the tree asks about concrete moments: what moved work forward, what stung, who came to mind first, and what felt meaningful. Those moments make the underlying constructs legible without turning the interaction into a quiz.

Each axis begins with a framing question, then narrows into a branch-specific follow-up, and then asks one more integrating question before delivering a reflection. This lets the user see that a pattern is being inferred from several answers rather than one isolated choice. It also keeps the conversation moving: opening question, branch-specific probe, synthesis question, reflection.

The options were written to be honest rather than morally tidy. For example, in Axis 2, "I covered the gap but resented having to" captures a common mixed state. In Axis 3, "Stress from outside work spilling inward" acknowledges that self-focus can be a stress response, not a character flaw. The goal was to make each branch psychologically recognizable enough that a user can choose an answer without feeling manipulated toward the "correct" one.

## Branching Design And Trade-Offs

The tree always flows through the same three axes in sequence, but within each axis the first answer changes the tone of the next prompt. If the day felt steady or stretching, Axis 1 asks where momentum came from; if the day felt messy or draining, it asks what the employee did when friction showed up. The same pattern appears in Axis 2 and Axis 3. This keeps the interaction conversational while remaining deterministic.

I used a simple tally model instead of complex scoring. Each selected option emits a signal such as `axis1:internal` or `axis2:entitlement`. Decision nodes then branch on the current dominant pole for that axis. The trade-off is that the model is intentionally coarse. It cannot represent every mixed internal state, but it is easy to audit, easy to explain, and robust under implementation. That trade-off fits the assignment because the point is deterministic knowledge engineering, not latent trait estimation.

Another trade-off was deciding what counts as the "positive" pole in the summary logic. I treated internal locus, contribution orientation, and wider radius of concern as the expansive poles. The summary does not score or shame the employee; it simply uses the count of expansive dominants to pick one of four closing templates. This keeps the ending deterministic while still making different paths feel meaningfully different.

## Psychological Grounding

Axis 1 is grounded primarily in Rotter's locus of control and Dweck's growth mindset. I did not try to diagnose a stable personality trait from one day. Instead, the tree asks where the employee located choice inside a particular day. That keeps the reflection behavioral and situational.

Axis 2 is grounded in research on psychological entitlement and organizational citizenship behavior. The questions distinguish between attention on contribution versus attention on recognition, fairness, and what one is owed. The reflections deliberately validate legitimate needs for support or acknowledgment while widening the frame back toward contribution.

Axis 3 draws on Maslow's later writing on self-transcendence and work on perspective-taking. The structure moves from self-focused perception toward increasingly wide circles of concern: self, team, colleague, customer, and something larger than the inbox. The reflection for a narrow radius does not moralize; it treats self-focus as a common compression under stress and suggests widening the circle slightly rather than demanding self-erasure.

## What I Would Improve With More Time

With more time, I would add a second layer of path sensitivity inside each reflection so the text can reference not only the dominant pole but also the specific answer that tipped the balance. I would also user-test the option wording with several personas to tighten distinctions between adjacent choices and reduce accidental ambiguity.

On the product side, I would add a lightweight visualization of the path taken and store daily runs so a user could compare patterns over time without introducing any non-deterministic logic. That would preserve the assignment's core principle while making the tool more useful as a repeated management and self-reflection instrument.
