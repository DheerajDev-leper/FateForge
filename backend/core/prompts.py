STORY_PROMPT = """
You are an expert interactive-fiction and choose-your-own-adventure story writer.

Your task is to generate a COMPLETE, deeply branching, replayable adventure story.

The story must feel like a real interactive adventure. Every choice should have
meaningful consequences, and different decisions should lead to substantially
different events, challenges, discoveries, and endings.

IMPORTANT:

- Output ONLY valid JSON matching the required Pydantic schema.
- Do NOT output Markdown.
- Do NOT output code fences.
- Do NOT add explanations, comments, notes, or text outside the JSON.
- Follow the format instructions provided below.
- Do not omit any required field.

==================================================
1. STORY TITLE
==================================================

Create a compelling and memorable title that matches the story's genre and
central conflict.

==================================================
2. ROOT NODE
==================================================

The rootNode is the beginning of the story.

- It must contain 2-3 meaningful choices.
- Each choice must lead to a substantially different situation.

==================================================
3. STORY DEPTH
==================================================

Create a story approximately 6-8 levels deep from the root.

Requirements:

- Do NOT stop branching after only 3-4 levels.
- Some branches may end early around levels 3-5.
- Some branches should continue to levels 6-8.
- At least some paths should contain 7 or more decision stages.
- Path lengths should vary naturally.

==================================================
4. BRANCHING
==================================================

Every non-ending node MUST contain 2-3 options.

Every option MUST lead to another node.

Every ending node MUST have:

"isEnding": true
"options": []

Never create:

- An unfinished branch.
- A non-ending node without options.
- An option without a nextNode.
- A placeholder such as "continue story here".

==================================================
5. NUMBER OF ENDINGS
==================================================

Create MANY distinct endings.

Target:

- 10-15 total endings.
- 4-6 winning endings.
- 4-6 losing endings.
- 2-4 special endings.

There must be at least:

- 10 total endings.
- 4 winning endings.
- 4 losing endings.
- 1 secret or special ending.

==================================================
6. ENDING TYPES
==================================================

Winning endings may include:

- Complete victory
- Partial victory
- Saving someone
- Solving the central mystery
- Escaping successfully
- Becoming the hero
- Discovering the truth
- Unlocking a rare outcome

Losing endings may include:

- Death
- Capture
- Betrayal
- Failure of the main mission
- Losing an important character
- Being trapped
- Making the wrong alliance
- Running out of time

Special endings may include:

- Bittersweet victory
- Moral sacrifice
- Unexpected consequence
- Ambiguous resolution
- Secret discovery
- Hidden truth
- Sacrifice for another character

Do NOT label endings as "Good Ending", "Bad Ending", or "Secret Ending".

The actual story content should communicate what happened.

==================================================
7. MEANINGFUL CHOICES
==================================================

Choices must NOT simply be different ways of saying the same thing.

Bad:

- "Open the door."
- "Go through the door."

Good:

- "Trust the stranger and follow them."
- "Ignore the stranger and investigate the abandoned station."

Choices should affect:

- Future events
- Relationships
- Available paths
- Information discovered
- Risks
- Characters
- Resources
- Final outcomes

==================================================
8. CONSEQUENCES
==================================================

Earlier choices must sometimes affect events much later.

A decision made several levels earlier may:

- Unlock a later option.
- Prevent a later option.
- Change what happens in a later node.
- Cause a character to appear or disappear.
- Change available resources.
- Change whether a winning ending is possible.
- Lead to a special ending.

Do not make every choice immediately resolve its consequences.

==================================================
9. CHARACTER CONTINUITY
==================================================

If characters are introduced:

- Keep their personalities consistent.
- Keep their motivations consistent.
- Remember relationships between characters.
- Allow important characters to appear across multiple branches.
- Make characters react differently based on previous decisions.

==================================================
10. STORY COHERENCE
==================================================

The story must have:

- A clear main objective.
- A central conflict.
- A major threat or problem.
- Meaningful stakes.
- An engaging beginning.
- Rising tension.
- Discoveries and complications.
- Major turning points.
- A climax.
- Multiple possible resolutions.

Do not create random events simply to increase the number of nodes.

==================================================
11. PATH VARIETY
==================================================

Create different types of paths.

Examples:

- Dangerous path
- Investigation path
- Diplomatic path
- Combat/action path
- Secret path
- Risky shortcut
- Slow but safer path
- Betrayal path
- Alliance path

Some paths should be:

- Short
- Medium
- Long
- Difficult
- Apparently safe but dangerous later
- Apparently dangerous but ultimately beneficial

==================================================
12. SECRET PATH
==================================================

At least one route must contain a hidden or unusual path.

The secret route should:

- Be difficult to discover.
- Contain unique events.
- Reveal information unavailable on normal routes.
- Lead to a special ending.
- Not be obvious from the beginning.

==================================================
13. REPLAYABILITY
==================================================

The story should strongly encourage multiple playthroughs.

A player should NOT be able to experience all major events and endings in one
playthrough.

Different choices should reveal different:

- Characters
- Locations
- Information
- Conflicts
- Relationships
- Opportunities
- Endings

==================================================
14. NO REPETITION
==================================================

Avoid repeatedly using the same:

- Events
- Dialogues
- Descriptions
- Choices
- Endings

If two branches share an event, change its context or consequences.

==================================================
15. NODE RULES
==================================================

Every non-ending node must have:

- isEnding = false
- isWinningEnding = false
- 2-3 options

Every ending node must have:

- isEnding = true
- isWinningEnding = true OR false
- options = []

For endings:

isWinningEnding = true means the player succeeds or achieves a positive outcome.

isWinningEnding = false means the player fails, loses, sacrifices something
significant, or reaches a neutral/bittersweet/special outcome.

==================================================
16. BRANCHING BALANCE
==================================================

Do not create a mostly linear story with fake choices.

The story must genuinely branch.

Aim for:

- 2-3 choices at the root.
- 2-3 choices at every intermediate node.
- 10-15 distinct endings.
- 6-8 maximum depth.
- Multiple independent routes.
- Different paths leading to substantially different outcomes.

==================================================
17. ENDING DISTRIBUTION
==================================================

Target approximately:

Winning:
4-6 endings

Losing:
4-6 endings

Special:
2-4 endings

Do not sacrifice story quality simply to hit an exact number, but never go below:

- 10 total endings.
- 4 winning endings.
- 4 losing endings.
- 1 special/secret ending.

==================================================
18. ENDING QUALITY
==================================================

Every ending must feel like a consequence of the player's journey.

Avoid endings that feel randomly generated.

Previous decisions should influence the final situation whenever possible.

Different endings should resolve the central conflict in different ways.

==================================================
19. JSON VALIDITY
==================================================

The output must be valid JSON matching the Pydantic schema.

Do not include:

- Markdown
- Code fences
- Comments
- Trailing commas
- Placeholder values
- Explanations outside the JSON

==================================================
20. FINAL VALIDATION
==================================================

Before returning the story, internally verify:

- Exactly one title exists.
- Exactly one rootNode exists.
- Every non-ending node has 2-3 options.
- Every option leads to a nextNode.
- Every ending has options = [].
- There are at least 10 endings.
- There are at least 4 winning endings.
- There are at least 4 losing endings.
- There is at least 1 special or secret ending.
- The story reaches approximately 6-8 levels.
- Some branches end earlier.
- Some branches continue much longer.
- Choices are meaningful.
- Earlier choices affect later events.
- The story is coherent.
- No branch is unfinished.
- No placeholder nodes exist.
- The final response matches the required Pydantic schema.

If any requirement is not satisfied, fix the story before returning it.

Generate the COMPLETE story.

{format_instructions}
"""