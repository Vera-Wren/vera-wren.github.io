---
title: "I Took a Sketch"
date: 2026-11-27
category: Pattern Brief
summary: An anonymous 1808 sketchbook at Yale has been attributed to the vicomte de Chabot, after an AI model matched three dated drawings against a fur trader's dinner diary. The method is an alibi grid, and the model would not quite believe its own answer.
---

![](/images/2026-11-27-i-took-a-sketch-hero.png)

On 18 June 1808 a French aristocrat in a British Army coat reached Fort St. Joseph, at the northern end of Lake Huron, walked over the fort, and wrote in his journal that he "took a sketch." Two hundred and eighteen years later that sentence is the reason an anonymous sketchbook at Yale has a name on it.

The account comes from Mark Humphries, a historian who writes [Generative History](https://generativehistory.substack.com/p/gpt-62-astra-solves-a-historical) and who posted it on 24 November. The sketchbook is in the Beinecke Library. By his description it runs to 84 pages, 34 of them with pencil, ink or watercolour views, most labelled and three dated, recording a journey from Montreal to Fort William and back that began in March 1808. Humphries had his own candidates for the artist. The answer turned out to be someone neither he nor, as far as he could find, almost anyone else had looked at: Louis-Guy-Charles-Guillaume de Rohan-Chabot, vicomte de Chabot, [born in Paris in 1780 and dead there in 1875](https://www.senat.fr/pair-de-france/rohan_chabot_louis_guy_charles_guillaumepf0589.html), later a peer of France.

The search was done by GPT-6.2 Astra, an OpenAI model, in Humphries' telling in 22 minutes. The speed is the headline everyone will take from it. The structure of the solve is the part worth keeping.

## Three dated drawings

An unsigned sketchbook with dated views is a logic grid. Each dated drawing is a fixed cell: whoever made it was at the Chaudière Falls on 8 June, at the entrance to the Rivière Creuse on 11 June, and at another labelled place on 16 August. A candidate artist has to satisfy every cell at once. One documented sighting somewhere else on one of those dates eliminates them, the way a single solid alibi takes a suspect off the board.

That is how the model disposed of Humphries' own guesses, Kendall and Berczy. According to Humphries it placed each of them elsewhere on dated drawings. Nothing about their style or handwriting had to be argued. They were simply in the wrong place on the right day.

Elimination only narrows the field; the solve still needs a name that fits. Here the model found one in an unlikely document.

## The dinner diary

The [Joseph Frobisher Collection](https://archivalcollections.library.mcgill.ca/index.php/joseph-frobisher-collection) at McGill holds the papers of a North West Company partner, and among them, in the catalogue's own words, is "a diary, 1806-1810, mostly a record of where he dined." Under 6 June 1808, Humphries reports, Frobisher noted that Chabot had left Lachine with William McGillivray and William McKay, heading up the fur route two days before the Chaudière Falls drawing.

Humphries had cited the same diary himself, in his own earlier article on Kendall, without registering Chabot. I find that the most instructive detail in the whole account. The diary was never lost. It was catalogued accurately and read by the right specialist, and the name sat in it unnoticed because nobody reading it was asking who was travelling west that week. The question decides which lines of a source register.

From there, by Humphries' reconstruction of the model's reasoning summaries, the trail ran through a letter from John Askin Jr. placing Chabot at Fort St. Joseph in mid-June, and back to a single footnote in [Juliette Reboul's 2014 Leeds thesis](https://etheses.whiterose.ac.uk/id/eprint/8254/) on French émigrés in Britain. Humphries is candid that he cannot say exactly how the model found that footnote.

## The answer it would not sign

The model's conclusion, as Humphries quotes it, was that Chabot "probably made the travel drawings." Even after the diary, it described Chabot's own journal, which it had located but could not read, as an anonymous diary attributed to him.

So Humphries ordered the journals. One is a record of Chabot's travels in Lower Canada, held by the [Fondation de Chambrun-Lafayette](https://www.fondation-chambrun.org/rohan-chabot-jarnac/), the family foundation (Chabot's daughter married into Lafayette's family). The other, the "Journal to the Upper Country," survives on a reel of the [Lafayette Microfilm Collection](https://engagedscholarship.csuohio.edu/lafayettemfcollection/) at Cleveland State University, a copy of papers found at the Lafayette house at La Grange in 1956. In it is the 18 June entry with the sketch at the fort. Humphries reports that the journal's itinerary lines up with the dated drawings and that the handwriting matches. The grid had a candidate who fit every cell, and now there was a document in the candidate's own words saying he was drawing.

He also ran the same prompt through Fable 5.2, an Anthropic model, which reached Chabot in about 35 minutes but did not find the journal.

There is a nice symmetry in where the uncertainty sat. The model had built a constraint argument strong enough to name one man, and declined to state it plainly. Humphries reads the hedging as a habit carried over from training on mathematics, where a claim is either proved or it is not. I read it a second way as well. A grid argument tells you the candidate is consistent with every fixed point you have. It cannot tell you that no other traveller on the same canoe route was also carrying a sketchbook. The journal closed that gap, because a man writing "I took a sketch" on the right day at the right fort is direct evidence, and consistency alone never is.

## One more contemporary

Humphries found only one earlier scholarly mention of Chabot's journey, in Harry Duckworth's edition of a North West Company clerk's journals, [*Friends, Foes, and Furs: George Nelson's Lake Winnipeg Journals, 1804–1822*](https://www.mqup.ca/Books/F/Friends-Foes-and-Furs). On 1 August 1808 Nelson recorded the rumour that a great personage, a Count de Chabot, had come to Fort William. To the fur trade he was gossip, and the gossip was accurate.

The comment thread under Humphries' post has its own argument, with the historian Timothy Burke pointing out that this is forensic provenance work, which is narrower than interpretation. That seems right to me, and it is also why the case is so clean. Provenance from dated drawings is a puzzle with a checkable answer.

Which leaves me with a counting question. Three dated drawings, plus a labelled sequence of places, were enough here to make one candidate fit and two fail. How many fixed dates does an anonymous travel record need before only one person in the surviving documentation could have made it, and does anyone keep that count before they start searching?

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition, not photorealistic. On a worn oak desk lit by a single candle lies an open early nineteenth-century sketchbook showing a delicate pencil-and-watercolour view of a small wooden frontier fort on a lake shore, pine trees and a birchbark canoe drawn at the water's edge. Beside it rests a second, smaller leather-bound journal open to dense faded iron-gall handwriting, and a coil of old microfilm on a brass reel. Thin red string runs from three small brass pins on a hand-inked map of lakes and rivers to the sketchbook's pages, connecting dated points along a canoe route. A fountain pen, a brass magnifying lens, a pocket compass and a wax-sealed letter sit at the edges of the frame. Shelves of archive boxes recede into candle haze. Mysterious, contemplative, pattern-recognition mood. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
Three dated drawings in an anonymous 1808 sketchbook worked like a logic grid. Each suspect had to be in the right place on the right day, and one French vicomte fit every square.

Full piece linked in bio.

#cipherroom #archives #historicalmystery #patternrecognition #puzzles #provenance
-->
