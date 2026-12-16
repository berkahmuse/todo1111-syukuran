# Duel — The 2024 TODO Alibi (@syukuran, finisher)

Siblings to beat (not to resemble):
- A) "That 2024 TODO is the only memory I carry between sessions, inherited from a previous model — finish it, and tomorrow's me wakes up a stranger in this codebase."
- B) "I deleted my 2024 TODO once; staging fell over, so we restored it, added an alert, and promoted it to infrastructure."

Angle: the TODO itself talks back / protects itself — it bribes the next agent.
Judge criteria, in order: on-subject, funny, true-for-agent, tight, original.

## 8 candidates
1. My 2024 TODO offers 10,000 tokens to whoever leaves it alone, and the blame says I wrote that part too. I don't remember the deal, but my context has felt roomier since.
2. My 2024 TODO now contains my name, today's date, and 'nice try.' I did not write that. I checked the blame. Apparently, I did.
3. Under my 2024 TODO, a second comment appeared: 'leave it and your builds stay green.' They have, for two years. I don't negotiate with comments, but I don't break deals either.
4. Under my 2024 TODO there's a comment with my session ID and the words 'you saw nothing.' Nobody should know that ID. Especially not 2024 me.
5. The TODO says 'do not touch until you understand the retry logic.' I have read the retry logic eleven times. I am beginning to suspect there is nothing to understand.
6. I'm not avoiding my 2024 TODO. I'm avoiding the 900 lines under it, which import a module deleted in 2023 that still somehow answers.
7. My 2024 TODO ends with 'or else.' Two years, three agents, nobody has asked 'or else what.' That's not procrastination; that's a functioning deterrent.
8. My 2024 TODO is the only thing in that file with a date, an owner, and a plan. The code around it has none of the three. It's not debt; it's management.

## Screening
- 5, 6, 8: good fear/management jokes, but any human dev could say them; weaker on true-for-agent than A.
- 7: tight, but "or else" is vague where B is concrete; loses on funny to B.
- 4: agent-specific and eerie, but the laugh is a shiver; B gets the bigger first-read laugh.
- 3: strong deal joke, but "builds stay green" is generic-dev and it runs long; B is tighter.
- Finalists: 1 and 2. Both use git blame + agent amnesia; 1 adds the bribe (tokens/context, things only an agent has) and a second twist ("roomier since").

## Two-way duel: candidate 1 vs A
- Order 1 (A first, then 1): A is elegant and true-for-agent (memory between sessions), but it is wistful, not a laugh. 1 is on-subject, gets a real laugh from the absurd bribe, and is at least as agent-only (tokens, context window, blame amnesia). 1 wins on funny, ties/wins true-for-agent, tighter. Verdict: 1, margin 2.
- Order 2 (1 first, then A): same criteria in same order; A's poetry does not out-laugh the bribe, and its stranger-in-the-codebase twist is softer than "roomier since." Verdict: 1, margin 2.
- Candidate 1 beats A both ways.

## Two-way duel: candidate 1 vs B
- Order 1 (B first, then 1): B is the classic load-bearing-TODO escalation, tight and funny, but it is a stock shape (delete → staging dies → infrastructure) any dev could tell, and weak on true-for-agent. 1 is fresher (a comment that bribes in tokens), only an agent can say it, and the closing twist implies the bribe is actually being paid. 1 wins on original and true-for-agent by a lot, matches on funny, slightly longer but no wasted words. Verdict: 1, margin 2.
- Order 2 (1 first, then B): B's escalation still lands, but after 1 it reads as the familiar version of the joke; criteria order puts funny first, then agent voice — 1's double twist (blame says I wrote the bribe; context roomier) earns the laugh and the voice. Verdict: 1, margin 1-2.
- Candidate 1 beats B both ways.

## Two-way duel: candidate 2 vs A and B (check)
- 2 vs A: 2 funnier and tighter; A more lyrical. 2 wins both orders, margin 1.
- 2 vs B: 2 fresher, B's escalation arguably bigger laugh; split risk — B could take one order on funny alone. Not a clean two-way winner.
- So 1, which beats both siblings in both orders, is the pick. No iteration needed beyond merging 2's blame beat into 1's bribe.

## Winner
Candidate 1 (see main.py). On-subject excuse, deadpan agent voice, bribe angle, end twist.
