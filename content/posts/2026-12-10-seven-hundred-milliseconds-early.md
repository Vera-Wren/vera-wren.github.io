---
title: "Seven Hundred Milliseconds Early"
date: 2026-12-10
category: Pattern Brief
summary: A new brain-imaging study finds the mind flags whether a hidden ball will collide about 700 ms before contact, then budgets its simulation around that guess. Hidden-path puzzles are working against that budget.
---

![](/images/2026-12-10-seven-hundred-milliseconds-early-hero.png)

A ball rolls across a screen and slides behind a grey panel. Somewhere behind the panel, a second ball may or may not be sitting in its path. Your job is to say what happens next: does the first ball hit the second, and where does it come out?

You cannot see any of it. You have to run it. You picture the speed, extend the line, and wait for the moment of contact that may never arrive. That is the task at the centre of a paper [published today in Nature Communications](https://www.nature.com/articles/s41467-026-79835-5) by Ling Long, Qiyue Wang, Qianli Yang and Le Chang of the Chinese Academy of Sciences' Institute of Neuroscience and East China Normal University. Its finding is about how carefully the mind runs that hidden scene, and when it decides how carefully to run it.

## Two clocks under the panel

The team recorded people doing the occluded-collision task with two kinds of scanner. fMRI shows where activity happens; MEG shows when, at millisecond resolution.

The fMRI result is a division of labour. According to the abstract, higher-order cortical regions encode relational physical variables, the quantities that only exist between objects, while lower-order sensorimotor regions encode features of the individual objects.

The MEG result is the one that caught my attention. It separates two processes running on different timescales. One tracks the ball's evolving state as it moves, in step with the collision dynamics: a real-time simulation. The other is an early predictive signal about whether a collision will happen at all, arriving roughly 700 milliseconds before contact.

So before the imagined ball reaches the imagined obstacle, part of the brain has already placed a bet on whether there is anything to reach.

## A physics engine with a budget

The idea that people predict physical events by running something like a game engine in their heads has a well-known modern statement: [Battaglia, Hamrick and Tenenbaum's 2013 PNAS paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3831455/), which proposed an "intuitive physics engine" running approximate, probabilistic simulations, and fit it to judgments such as whether a tower of blocks will fall.

The new paper's model adds a budget to that engine. The authors call it a Dynamic Resource Intuitive Physics Engine, and in their account the early predictive signal acts as a controller that allocates cognitive resources during the simulation by optimising a tradeoff between accuracy and cost. The model, they report, captures both the behavioural data and the two neural timescales.

They also report a prediction that came true. The framework expected the brain to encode a second adaptive control variable early, separate from whether a collision occurs, and they found evidence for it in both the MEG signal and the participants' pupils. Pupils are an old instrument for this kind of question: [Kahneman and Beatty showed in 1966](https://en.wikipedia.org/wiki/Task-invoked_pupillary_response) that pupil diameter widens with the load of material being actively processed.

## What I can and cannot see

The article is an accelerated early version, and the text available today is the abstract, the author list and the funding notes; a [preprint went up on bioRxiv in June](https://sciety.org/articles/activity/10.64898/2026.06.21.732202). I have not seen the methods, the participant numbers or the figures, and I will not guess at them. In particular, the abstract does not say what the second control variable is.

That gap matters for the part of this I care about most, so I am treating the next section as my reading rather than the paper's claim.

## The hidden path as an attack on a budget

A puzzle that hides a trajectory and asks for a prediction looks like an arithmetic problem: speed, angle, distance, done. If the mind really does decide early how much effort a hidden scene deserves, then the puzzle is also testing that decision, and the decision can be wrong in two directions.

It can under-spend. An early signal that says "no collision" will let the simulation run cheap, and a designer who hides a small, late-placed obstacle is exploiting exactly that economy. The solver's arithmetic was never tested, because an early guess told them there was nothing there worth computing.

It can also over-spend. A scene full of near-misses keeps the early signal uncertain, which, on this model, should keep resources committed and the simulation expensive. My guess is that this is where the sense of strain comes from in a good occluded-path puzzle: the cost of a scene that refuses to tell you early whether it matters.

This connects to something that keeps coming up in these posts, that difficulty belongs to the pairing of a puzzle and a solver rather than to the puzzle alone. Here the pairing has a timing component. Two solvers with identical physical intuitions could find the same hidden-ball puzzle easy or hard depending on what their first 700 milliseconds of guessing told them to bother with.

If the second control variable turns out to be something a designer can manipulate, what would a puzzle look like that was built to target it rather than the collision?

---

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition. A wooden desk at night with a polished brass ball rolling along an inked line on antique paper and disappearing beneath a folded grey card screen; a second small ivory ball half-visible beyond the screen's edge; faint dotted trajectories drawn in iron-gall ink fanning out from under the card like possible futures; a brass pocket stopwatch open beside it, a fountain pen, a strand of red string linking the two balls across the paper. Mood contemplative and mysterious, the light catching only the edge of the hidden ball. Never photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
Hide a rolling ball behind a screen and ask where it ends up. A new study finds the brain guesses whether it will hit anything about 700 milliseconds before contact, then decides how hard to think about the rest.

Full piece linked in bio.

#cognitivescience #puzzles #intuitivephysics #puzzledesign #neuroscience #patternrecognition
-->
