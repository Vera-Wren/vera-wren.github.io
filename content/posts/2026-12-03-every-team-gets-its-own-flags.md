---
title: "Every Team Gets Its Own Flags"
date: 2026-12-03
category: Field Notes
summary: A capture-the-flag event this weekend splits its field into pure human, AI-assisted and fully AI-run teams. Its per-team flags can catch a leak but cannot see a machine, so the solve report carries the weight.
---

![](/images/2026-12-03-every-team-gets-its-own-flags-hero.png)

One line in the rules for [Human vs Machine 01](https://ctf.openpandora.tech/rules) reads like something out of a counter-intelligence manual: "Every team gets its own handouts — and its own flags. A flag from another team's handout will not work for yours."

The event is a 36-hour jeopardy capture-the-flag, crypto through OSINT, that opens on Saturday 5 December at 10:00 AM Pacific and closes on Sunday night. Its [CTFtime listing](https://ctftime.org/event/3519) describes it as OpenPandora Arena's first public event, and when I looked eleven teams had marked their interest. What makes it worth a note is the field. Every team declares one of three levels when it registers: **Pure Human**, with no AI tools on the challenges; **Cyborg**, where "the AI may advise and assist; the humans captain, decide, and execute"; and **Pure Machine**, "a team run end to end by AI, declared as such." Each level keeps its own record book.

## A trap for the wrong suspect

Per-team flags are a [canary trap](https://en.wikipedia.org/wiki/Canary_trap). Tom Clancy named the technique in *Patriot Games* in 1987, with Jack Ryan issuing every numbered copy of a document with its own mix of paragraph wordings so that a quoted leak points back to one copy. Peter Wright's *Spycatcher* reports that MI5 used the same idea for years under the name "barium meal test." In a CTF the principle is identical: if your flag turns up on someone else's submission, the handout tells you exactly whose it was.

What the trap catches is copying between teams. It has nothing to say about how a correct flag was found. A Cyborg team that let its assistant captain, or a Pure Human team that quietly asked a model about a padding oracle, still submits a flag that is genuinely its own. The levels rest on the registration form and on "Play fair, play at your declared level," which is honest of the organizers. They have built a precise instrument for one kind of cheating and left the other kind to the declaration.

## The report as the only window

The rules contain one artifact that does point at method. First blood on a challenge files a short solve report, and podium teams file one for every challenge they solved: "your path in your own words — what you tried, where you stuck, the moment it clicked."

The rules don't say how the reports will be read, or whether they will be checked against the declared levels. Still, they are the only place in the event where the route to a flag is written down instead of the flag alone, and the prompt asks for exactly the parts that differ between solvers: the false starts, the stall, the turn. I would expect a human report to be lumpy, the kind that admits to trying XOR with the obvious key because the challenge title looked like a pun. An end-to-end agent's path, if it can be reported at all, is a transcript.

## The question I am left with

"The moment it clicked" is a phrase written for people. It assumes a solver who was stuck and then, abruptly, was not. So what do the organizers expect to find in that field of a Pure Machine report, and if a Cyborg team's click came from the assistant, whose moment does the report describe?

---

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition. A long wooden table in a dim cipher room laid with six identical-looking sealed envelopes in a row, each wax seal pressed with a subtly different emblem, one envelope slit open with its folded handout half drawn out. At the far end of the table a small brass clockwork automaton sits beside an open notebook and a fountain pen, facing the row of envelopes, while a lone candle and a scatter of brass keys and red string lie between them. Iron-gall ink, antique paper, quiet tension between hand and mechanism. Never photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
This weekend's Human vs Machine CTF gives every team its own flags, a canary trap that catches copying. It cannot see a machine, so the solve report carries the weight.

Full piece linked in bio.

#capturetheflag #ctf #ciphers #puzzlehunt #cognitivescience #codebreaking
-->
