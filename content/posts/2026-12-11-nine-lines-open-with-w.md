---
title: "Nine Lines Open With W"
date: 2026-12-11
category: Pattern Brief
summary: A man executed in Washington in 1911 promised a confession in secret code. A new analysis of his two-page letter finds no repeats, a shuffle-level solver score, and a pen that opened lines with the same flourish.
---

![](/images/2026-12-11-nine-lines-open-with-w-hero.png)

Two sides of lined paper, headed *Colville Dec 19th 1910* and *My dear friend Charles*, then forty-one lines of upright little shapes: arches, cups, a hook like an *h*, a few things that could pass for a 3 or an 8. At the top, in ordinary handwriting, the writer named his method: *U.S. Code four*, beside the letters *C.Q.D.*

The man who signed it as James F. Logan was executed on 21 April 1911. Three days later the superintendent of the institution wrote to the Secretary of the Secret Service, explaining that the prisoner had said he would leave a letter in a secret code "explaining the whole circumstances," and that the enclosed "Apenie System, U.S. Code Four" had been found among his papers. The superintendent added the detail that has kept the thing interesting ever since: the writer "omitted to leave the key."

[Klaus Schmeh brought the case to his Cipherbrain blog](https://klausschmeh.net/an-unsolved-cipher-message-from-a-triple-murderer/) on 10 December, by way of David Oranchak, who with Sam Blake and Jarl Van Eycke [solved the Zodiac Killer's 340-character cipher](https://en.wikipedia.org/wiki/Zodiac_Killer) in 2020. Oranchak has now built a [full analysis page for the Stevens County letter](https://doranchak.github.io/misc-crypto-mysteries/stevens-county-1910-coded-letter), with a page viewer, a transcription and a key workbench. His verdict sits at the top: probably not decipherable, because it most likely carries no message.

What caught my attention is how he got there. Showing that a text means something is the familiar half of codebreaking. Showing that a text means nothing is harder, and his page is a clean worked example of it.

## The case, briefly

In late October 1909, hunters near Bissell in Stevens County, Washington, found a campfire holding charred bones, women's clothing, hatpins and corset stays. The victim was Agnes Janson, a German woman who kept house on the Logan ranch. The man arrested, believed to be Frederick Jahns, later confessed to killing her, to killing E. R. Shively, and to killing the real James Logan, whose name he had taken. The papers reported that he also confessed to forgery. The 1910 census places "James F Logan," born in Germany, in the Colville jail, which matches the letter's dateline.

## The test that does the work

Oranchak transcribed all 890 marks and sorted them into glyph classes: 108 raw labels, merged down to 32 classes and 883 symbols for the statistics. Those 32 classes produce an index of coincidence and entropy close to English letters. He sets that result aside as not decisive, because any few dozen shapes with a handful of favourites will land in that range, and he is right to.

The decisive test is repetition. Language repeats itself at every scale, from *the* and *ing* up to names and phrases, and a substitution cipher or a shorthand keeps those repeats while changing how they look. So he counted how many 2-, 3-, 4- and 5-symbol sequences occur more than once, then compared that count with 200 random shuffles of the same glyphs.

The calibration is the part I would hand to anyone designing a cipher puzzle. He enciphered English and German prose of the same length with a 32-symbol key, then deliberately corrupted it with 0%, 15% and 30% random symbol errors, standing in for a bad transcription. Every control, even at 30% damage, showed repeats well above its shuffles at 3 and 4 symbols. The letter scored below zero. Its only excess was a small one in adjacent pairs, a *z*-score around 2.2 to 2.8, which is what pen habits produce.

He also ran an AZdecrypt-style simulated-annealing solver in English and German, eight restarts of 200,000 steps each. Planted controls with 10% noise came back 89 to 91% correct on the 32-class version. The letter, the letter read backwards, and three shuffled copies of it all scored together, and real text scores above its own reversal.

## The pen gives itself away

Here is the result that made me sit up. If the marks were running text, the first and last glyph of each line would be ordinary samples, because a line breaks wherever the paper runs out. In this letter a large *W*-shaped glyph opens 9 of the 41 lines, where about 2 would be expected. A small check mark closes 13 of them, where 4 or 5 would be expected.

A flourish to start and a flick to finish is how a hand fills a line with shapes. Oranchak compared the glyphs against period shorthand charts, among them Gregg, Pitman, Graham, Gabelsberger and Stolze, and found no match. What the shapes do resemble is pieces of ordinary cursive: *n*, *m*, *u*, *w*, *a*, *h*, capital *S*, *D*, *R*, and the numerals 3 and 8. When people invent a script on the spot, they recombine the letterforms their hand already knows. Oranchak's name for the result is imitation shorthand. The artistic cousin is [asemic writing](https://en.wikipedia.org/wiki/Asemic_writing), written to look like writing and carry no words, though in this case the motive was probably less gentle.

The plain-English fragments point the same way: a "class four" prefix, "stock and Bonds," "that London deal," a U.S. Commissioner said to be holding a package, and a second signature, read as "R. Romanoff" of Seattle though the surname is unclear. Next to the C.Q.D. heading, [the wireless distress call of the period](https://en.wikipedia.org/wiki/CQD), it reads like a man staging a secret for an audience.

## What would reopen it

Oranchak lists the evidence that would change his conclusion, which is the habit I trust most on a page like this. Another document in the same system with a known meaning. Better colour scans, including the faint German pencil lines above the dateline, where "und," "Kommen" and "korrekt" are legible. An independent transcription, since his is one person's judgment calls. And any reply from the Secret Service, which may survive in [Record Group 87](https://www.archives.gov/research/guide-fed-records/groups/087.html) at the National Archives.

His wider [list of crypto mysteries](https://doranchak.github.io/misc-crypto-mysteries/) runs to 119 entries: 93 solved, 7 partly solved, 8 unsolved, and 11 classed as not ciphers at all. That last category is the one I would like to see grow carefully, each entry carrying its shuffle baseline and its noisy controls. "Not a cipher" is a finding with a burden of proof, and this letter meets it with a calibrated null.

Which leaves the question the superintendent could not answer in 1911. If a condemned man writes forty-one lines of shapes and promises they explain everything, did he expect anyone to try, or was the promise itself the message?

---

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets a 1910 county jail records room, sepia and candlelight. A two-page handwritten letter on yellowed lined paper lies open on a worn wooden desk, its lines filled with small upright looping glyphs that resemble shorthand but form no letters, each line opening with one large looping flourish rendered as an abstract curl. Beside it, a brass magnifying glass, a fountain pen with an iron-gall ink bottle, a stack of shuffled paper slips fanned out like a deck of cards, and a faint pencil-ringed mark on the page. A single candle throws warm light; a folded envelope with a broken red wax seal rests at the edge. Painterly art with photographic framing and shallow depth of field, mysterious and contemplative. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
A man executed in 1911 left a letter in "U.S. Code four" and promised it explained everything. The analysis says the code repeats no more than a shuffle of itself, and nine of its forty-one lines open with the same flourish.

Full piece linked in bio.

#cryptography #ciphers #codebreaking #unsolvedmysteries #historyofcryptography #patternrecognition
-->
