# Criteria of the final evaluation, fixed before running it

Variants: the graph at commit c52a28d and the user-level `refine-feature` skill, both on Sonnet.
Scenarios: simple, normal, complex, unseen, plus holdout1 and holdout2 (written by a model that
never saw the graph). 4 runs per cell.

Equal conditions: same product owner, up to 6 replies each, Spanish conversation, English story,
both get a "yes" when they ask to close, and both get one final "close now" when the replies run out.

A variant wins a dimension only if the 95 % paired bootstrap interval of the difference
(resampling scenarios, then runs) does not include zero. Otherwise it is a tie.

1. Fact coverage (Opus judge, one story at a time, blind).
2. Invented rules (same judge).
3. Story quality: clarity, testability, completeness (same judge).
4. Blind head-to-head preference (Opus, both orders).
5. Cost, total seconds, seconds per turn.
6. Burden on the user: replies and questions.
7. Runs closed as ready.
8. Behaviour rules: partial reply then stop, rejected proposal, contradiction.
9. Capabilities that no benchmark measures (tracker, resume, branches, publishing): listed by hand.

The holdout scenarios are also reported on their own.
