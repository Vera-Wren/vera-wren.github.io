---
title: "A Zero Cut Down the Side"
date: 2026-12-20
category: Pattern Brief
summary: A viral demo rebuilt four shredded documents in about 20 minutes. One date came back as 1C/28/26, and that single character shows where the difficulty in a shredded page lives.
---

![](/images/2026-12-20-a-zero-cut-down-the-side-hero.png)

The date was 10/28/26. It came back, as far as anyone can read it, as 1C/28/26.

On 15 December a developer named Thijs Simonian [posted a video](https://x.com/thijs/status/2132926162313920640) in which OpenAI's GPT-6.3 Astra rebuilds four documents from an overhead scan of their shreds. He had fed them through a cross-cut office shredder, and he reported that the model put them back together in about 20 minutes without being told what they were or how many. Bruce Schneier [noted it on his blog](https://www.schneier.com/blog/archives/2026/12/ai-used-to-recover-shredded-documents.html) on Friday, pointing out that the technique is old and the easy access to it is new.

Simonian's word for the result was "perfectly." An Italian blogger, Pasquale Pillitteri, [went through the footage](https://pasqualepillitteri.it/en/news/43108/gpt-6-3-astra-shredded-documents-unverified-test) and found holes, dark notches along the strip edges, letters broken or out of line, and that date. He was reading frames of an edited video, so some of the damage could belong to the footage. But the error he found is a lovely one, and I'd like to take it seriously as a clue.

## An edge that says nothing

Think about what a jigsaw piece gives you. Its outline is nearly unique, so the shape alone will usually tell you whether two pieces belong together. The picture is a second, independent witness.

A cross-cut shredder removes the first witness. It slices paper into small rectangles with straight sides, all nominally the same size. Any long edge will sit flush against any other long edge. Geometry accepts every pairing, so the whole burden falls on the ink that happened to be crossed by the blade.

There are a lot of pairings. Simonian used a shredder rated P-4, a grade whose particles [may be up to 160 square millimetres](https://en.wikipedia.org/wiki/Paper_shredder). An A4 sheet divides into roughly 390 pieces of that size, so four sheets would make somewhere around 1,500, mixed together, with nothing in their shape to sort them.

And much of a page is blank. A shred from the margin carries no ink to match on at all. It can go almost anywhere, and almost anywhere it goes, it will look right.

## Where the C comes from

Now the zero. Draw one, then trim a sliver off its right-hand side. What remains is a C.

That is my reading of the error, and I can't confirm it without the original scan. It fits, though. If the blade ran down the side of the digit, the closing curve would lie on the neighbouring shred, or be lost in the cut itself. The left-hand piece would be perfectly placed and still show a different character.

This is what makes seams so treacherous. The evidence for a join and the damage from the cut occupy the same narrow strip of paper. You need the half-letters at the edge to prove that two shreds belong together, and those same half-letters are the ones most likely to be misread once they do.

A reader repairs this without noticing. There is no month called 1C, so the eye supplies the zero and moves on. Now put the same injury in an invoice number, where C and 0 may both be legal. Nothing in the surrounding text objects.

## Leaving the gap open

The most useful follow-up I found was much smaller than the viral one. [Atlas Cloud](https://www.atlascloud.ai/blog/tips/gpt-6.3-astra-shredded-documents), a company that sells access to AI models, made two fictional packing slips, cut each digitally into a three-by-three grid, removed one tile, and gave Astra the remaining 17 in a shuffled image. The missing tile held the whole parcel count.

They report that the model placed all 17 correctly, read the five surviving fields exactly, and left the parcel count blank. They had asked for a blank wherever evidence was missing. It was one run, with clean digital cuts and two different paper tints, so it was a far easier puzzle than a pile of real shreds.

I admire the design all the same. The intact slips were kept aside for scoring, and one hole was made on purpose so the solver had a chance to invent something. Simonian's post came with neither the prompt nor the scans, according to Pillitteri, so as things stood when he wrote, nobody outside could run the same check on his four pages.

## Six hundred hours, with people on the seams

Fifteen years ago [DARPA ran a contest](https://en.wikipedia.org/wiki/DARPA_Shredder_Challenge_2011) on this exact problem: five puzzles, more than 10,000 pieces, a $50,000 prize. The winning team, "All Your Shreds Are Belong to U.S.," took 33 days and nearly 600 hours of work. Their software [recommended pairings](https://www.route-fifty.com/cybersecurity/2011/12/winning-the-darpa-challenge-crowdsourcing-algorithms-and-detective-work/283328/), and people verified them.

A team at UC San Diego tried the same puzzles with a crowd, and more than 3,600 volunteers moved pieces on a shared virtual board. At least one of them was a saboteur. Over three nights, [correctly matched pieces were pulled apart](https://jacobsschool.ucsd.edu/news/release?id=1150), piled on top of others, or pushed off the board. Every move had been logged, so the team could roll the damage back. What they could not roll back was the volunteers' confidence.

I keep noticing what the log did there. It recorded each join as a separate claim, with a history, which could be withdrawn without pulling down the page. A finished reconstruction shows none of that. Hundreds of joins, some certain and some merely plausible, arrive as one smooth sheet of paper.

## The page as a stack of guesses

Cryptanalysts have a convention for this. When a letter is doubtful, you mark it doubtful, and the mark travels with the text. A rebuilt page deserves the same courtesy: the seams left visible, the weak joins tinted, the blank margins admitted to be blank margins.

The patience for that kind of work exists. In Germany, archivists have [reassembled 1.7 million pages by hand](https://www.bundesarchiv.de/en/stasi-records-archive/the-reconstruction-of-torn-documents/) from 600 bags of torn Stasi files, out of some 16,000 bags. A computer-assisted pilot managed about 91,000 pages before it stopped. If a general-purpose model can now take on the rest, someone will read those pages as testimony about real people.

So here is what I would want printed in the margin of each one. Which characters did the ink supply, and which did the reader?

---

<!--
HERO_IMAGE_PROMPT:
A dark wooden desk by candlelight, covered with hundreds of small narrow rectangular paper shreds in cream and faded sepia. At the centre a page is being reassembled from the strips on a sheet of clear glass, its seams visible as thin dark lines, the ink marks on it only abstract blurred strokes, with one narrow strip missing so the dark desk shows through the gap. A brass magnifying glass rests over one seam where a hand-inked circle is cut in half and its two halves do not quite meet. Nearby a pair of brass tweezers holding a single shred, a pot of glue with a brush, an iron-gall ink bottle, a fountain pen and a loose curl of red string. Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition with soft depth of field, atmospheric and contemplative. Not photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
An AI rebuilt four shredded documents in about 20 minutes, and one date came back as 1C/28/26. Trim the right side off a zero and you get a C. The seam is where the proof and the damage share the same sliver of paper.

Full piece linked in bio.

#puzzles #cryptography #patternrecognition #jigsaw #cognitivescience #codebreaking
-->
