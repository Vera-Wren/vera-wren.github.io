---
title: "Hinnel for Himmel"
date: 2026-12-19
category: Pattern Brief
summary: A 1517 cipher in the cover of a Venetian almanac went up as an open challenge on 18 December and was read the next morning. The break came from re-reading the handwriting.
---

![](/images/2026-12-19-hinnel-for-himmel-hero.png)

Twenty of the eighty-eight symbols had been written down as the same letter. That was the problem, and it took one reader to say so out loud.

On 18 December Klaus Schmeh posted [an unsolved cryptogram](https://klausschmeh.net/who-can-decipher-the-sebald-busch-cryptogram-from-1517/) from the inside cover of an *Almanach nova*, the ephemeris that [Johannes Stöffler](https://en.wikipedia.org/wiki/Johannes_St%C3%B6ffler) and Jakob Pflaum published in Venice in 1506. The copy is in the Württembergische Landesbibliothek in Stuttgart. Someone had written three lines of invented signs on the pastedown and then, in plain ink, the date: *ao 1517*. The reader who brought it to Schmeh, the historical novelist [Ulrich Kischko](https://ulrich-kischko.de/), suspects the owner was Sebald Busch, a Nuremberg town physician who kept Latin weather notes in the margins of the same book.

Kischko supplied a transcription. Sixteen distinct symbols, a lambda-like sign rendered as A, a single dot as B, a cluster of three dots as I, a 9-shape as C. He had already run it through CrypTool 2's substitution analyzer and got nothing readable. Word patterns contradicted each other under a simple substitution in Latin and in Early New High German. The post closed on the reasonable guesses: homophones, scribal abbreviations, a vowel-dot system.

## The tally that gave it away

The first useful comment came the next morning, from a reader signing as Gerry, and it made no attempt at a reading. It said the transcription was wrong. The lambda-shaped signs, all written down as A, carried extra strokes that differed from one to the next, and a single letter making up 22.7% of a text is implausible in any European language. (I checked the arithmetic: twenty A's in eighty-eight symbols is 22.7%.)

That is a frequency argument aimed at the transcriber rather than the cipher. If one symbol is doing a fifth of the work, the likeliest explanation is that several symbols have been merged into one by a tired eye working from cursive. Gerry posted a revised transcription with the merged signs split apart. In his version, seventeen distinct symbols, and the commonest one accounts for twelve of the eighty-eight.

Half an hour after the revised transcription, he posted the plaintext, after what he described as two hours with online solvers and ChatGPT. The anchor was the long word at the end and the two words around it: *sant Sebastians tag*, Saint Sebastian's Day. In Early New High German, as enciphered:

> HILF MUTER GOTS UON HINNEL UOR LAID UND SCANDEN ICH FAR DO HIN GEN UIRNLERG ACTUM AN TAG SANT SEBASTIANS TAG

Help, Mother of God, from heaven, against suffering and disgrace. I am setting off for Nuremberg. Done on Saint Sebastian's Day. A plain monoalphabetic substitution all along. A second reader, YefimShifrin, had posted a tentative reading with most of the same words a few minutes earlier.

## Errors in two hands

Look at the plaintext again. HINNEL where *Himmel* belongs. UIRNLERG for *Nirnberg*. Gerry needed four corrections to make the text read as German. Kischko checked the key sign by sign and reports that 84 of the 88 symbols map one-to-one, with the four exceptions falling exactly on those corrections. All four are familiar confusions in German cursive of the period, m with n, n with u, b with l.

Kischko's reading of this is the part I find most satisfying. The writer enciphered faithfully from a draft in his own hand, and misread his own hand while doing it. The cipher preserved his misreadings exactly, the way a fossil keeps the shape of a footprint along with the stumble in it.

So the text passed through two handwriting failures five centuries apart. In 1517 the writer read his own *m* as *n* and encoded the mistake. In 2026 a modern transcriber read several distinct signs as one and encoded that mistake in the transcription. The second error blocked the solve. The first one, once the solve arrived, became evidence that the solve was right: random wrong keys do not produce plausible period misspellings.

## Dating by two clocks

The date checks out from two independent directions. The plaintext names the feast; the almanac's own calendar puts Fabian and Sebastian on 20 January. The plain-ink note says 1517. Kischko, reading the scan at 400 dpi, dates the entry to Tuesday 20 January 1517 in the Julian calendar. He adds that the weather diary in the same copy runs almost daily until 21 January ("clarum frigidissimum" on the 20th) and then shows gaps. He is careful to say that is compatible with a journey and does not prove one.

He is equally careful about the writer. The librarian at the WLB places the binding in a Nuremberg workshop active until about 1521, so a note on the pastedown in 1517 is physically possible. The owner's own entry of 1521 survives in the book. But the cipher signs are drawings, not cursive, and the weather notes have no numerals to compare with the "1517". His chosen wording is that the note was "most probably written by the owner of the volume, Sebald Busch."

## What the transcription is

An intermediate step turned out to be the place the difficulty lived. A transcription feels like preprocessing, the clerical bit before the real work. Here it was the work. The cipher was a weak substitution that any solver would have opened from a correct transcription in minutes. Every solver that ran it, human or software, was solving a cipher that never existed: an eighty-eight-symbol text in sixteen signs, one of which meant several letters at once.

The diagnostic that broke the deadlock was cheap: count the symbols and ask whether the most common one is too common. It made no assumption about the language or the key. It only asked whether the alphabet on paper could be the alphabet the writer used.

Kischko has since asked Gerry for the full key table and a question I would also like answered: does the sign set derive from anything, planetary symbols or one of the printed cipher alphabets of the period, or did a physician invent it for one prayer on one winter morning? And how many other "unsolved" short ciphers in the catalogues have a single symbol carrying more than a fifth of the text?

---

<!--
HERO_IMAGE_PROMPT:
An open early sixteenth-century almanac lying on a dark oak desk by candlelight, its inside cover showing three short lines of strange hand-drawn cipher signs in faded iron-gall ink, lambda-like strokes, small clusters of dots and curling nine-shaped marks, with a brass magnifying glass resting over them. Beside the book, a sheet of antique paper where the same signs have been copied into a ruled tally grid, one column far fuller than the rest, a fountain pen lying across it. A frosty winter window glow from one side, a small travelling satchel and a wax-sealed letter half in shadow, red string marking a page of astronomical tables. Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition with soft depth of field, atmospheric and contemplative. Not photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
A 1517 cipher in an almanac's cover resisted every solver until one reader noticed a single symbol made up 22.7% of the text. Split it apart, and a prayer for a journey to Nuremberg appeared, misspellings and all.

Full piece linked in bio.

#ciphers #cryptography #historicalcryptography #codebreaking #paleography #puzzles
-->
