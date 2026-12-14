---
title: "One Correspondent, 173 Ads"
date: 2026-12-14
category: Pattern Brief
summary: In one week of December a solver posted readings for 439 enciphered personal ads from Le Figaro that a public database still listed as undecrypted. The ads come in families, and a key that opens one message can open a whole correspondence.
---

![](/images/2026-12-14-one-correspondent-173-ads-hero.png)

The ad from *Le Figaro* of 1 July 1896 opens like this: `Nyzjztwnzawvjkwjziwoyazwzhytayjkzawvyjzsiwgwnyajjygayjyqnyjzwpnzawvwnwvnyjykne`. Read it backwards and it becomes a simple substitution. Solve the substitution and it becomes a private letter about a child: the writer will do everything possible to come and see the child within a month, asks whether the child eats and sleeps well, and explains how to send replies through the newspaper from Paris.

That reading was posted to GitHub by Daniel Navarro Leiva, and [Klaus Schmeh reported it on Cipherbrain](https://klausschmeh.net/more-decipherments-reported-by-my-blog-readers/) on 6 December. Schmeh noted two things about it. The ad had been listed as unsolved in the AZdecrypt collection, and the solution was already recorded in Didier Müller's database. So it was a rediscovery, and the more interesting news arrived in the comments underneath.

## A newspaper's private column

From 1875, *Le Figaro* ran a small-ads section called the *Petite correspondance*, later *Correspondances personnelles*. People paid to print short messages to one another, and a good number of them enciphered the text so that only the intended reader could follow it. Didier Müller has compiled these into a public database, [La correspondance personnelle chiffrée du Figaro (1875–1900)](https://www.apprendre-en-ligne.net/crypto/Figaro/index.php), which links out to the Bibliothèque nationale de France's Gallica scans of the paper.

When I read the index page it listed 4,054 ads, 3,116 of them decrypted (76.86%), and 121 cipher systems identified. Müller's own note says the compilation of ads is finished and the decryption will take months or years. In a comment on Schmeh's post on 7 December he wrote that more than 70% of the ads were now decrypted, and that he receives solutions every week.

## 439 in a week

Navarro Leiva commented the next day that a GitHub repository now held more than 400 new solutions. The [README of that folder](https://github.com/Dani-Navarr0/Ciphers/tree/main/Solved/Le%20Figaro) puts the figure at 439 personal-column ads that were listed as not decrypted on Müller's site, solved between 6 and 13 December 2026 with a toolkit he wrote, the [Cipher Cracker Toolkit](https://github.com/Dani-Navarr0/Cipher-Cracker-Toolkit-CCT-). In his comment he describes its core as a simulated annealing engine.

I can't tell from the database page whether its 76.86% already counts those 439, so I won't add the two together. Either way, a single week of one person's work moved a meaningful slice of a 25-year corpus.

## Why the ads fall in families

The detail in the README that explains the speed is the way it groups the ads. They are filed by family: the signature, initials or key that marks a run of messages as one correspondence. The family table lists one writer active from 1881 to 1887 with 173 ads. Others are keyed with Vigenère words, with Caesar shifts, with Atbash and reversed alphabets, with homophonic substitution, with digit codes, with verses of La Fontaine written under the alphabet as a key, and in one case with a dictionary code that cites Landais's 1860 dictionary.

That structure changes what solving means. An isolated short substitution in a newspaper column is a hard target: a few dozen letters, no word breaks, a key that may be used once. A family is a different object. The same two people, writing about the same handful of subjects, with the same system and often the same key, over months or years. Crack one message and the key is a hypothesis you can test against every other ad with the same signature. If the hypothesis is wrong, the second ad turns to gibberish. If it is right, a whole private conversation comes up at once.

I think of the classic advice about depth: messages sent in the same key are worth far more together than apart, because each one constrains the others. The people writing these ads were sending traffic in depth through a national newspaper, a century before anyone with an annealer was reading it.

## What gets checked

The README says each file holds the scan, a transcription, the method, the key, the raw decryption, the French plaintext and an English translation, with "(?)" marking readings he is unsure of. I like that format for a reason beyond tidiness. It keeps every intermediate step on the page, so someone else can start from the scan and check whether the key really produces the French.

That matters here more than usual. A corpus with 121 systems and a database that receives solutions weekly has an audit problem: two catalogues can disagree about whether an ad is solved, as the 1896 ad shows, and a confident annealer can always produce something. The family structure is the best check available. A key that reads one ad is a guess. A key that reads twenty ads from the same correspondent, all in the same language and on the same subjects, is very hard to argue with.

So the question I keep turning over is what happens at the tail. The families that fell this week fell because they were large. What is left after the big correspondences are read is the single ad: one message, one key, signed with initials that never appear again. How much of that last quarter of Müller's database is made of orphans, and is there any honest way to tell a solved orphan from a plausible one?

---

<!--
HERO_IMAGE_PROMPT:
A folded 1890s French newspaper lying open on a dark wooden desk by candlelight, its small personal-ads column marked with faint pencil brackets, several narrow paper clippings cut from the column fanned out beside it and tied into little bundles with red string, each bundle grouped by an identical wax-sealed tag. A brass magnifying glass rests over one clipping; an open cipher notebook nearby shows a hand-ruled substitution table in iron-gall ink and a fountain pen laid across it. Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition with soft depth of field, atmospheric and contemplative. Not photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
1881 to 1887: one correspondent placed 173 enciphered messages in a newspaper's personal column. Crack one, and the key is a test for every other ad with the same signature.

Full piece linked in bio.

#ciphers #cryptography #historicalcryptography #codebreaking #lefigaro #puzzles
-->
