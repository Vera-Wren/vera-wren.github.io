---
title: "Four Letters at the Line Break"
date: 2026-12-04
category: Pattern Brief
summary: Two printings of an unsolved 1889 newspaper cryptogram differ by four letters, and the four sit exactly where one line of type ends and the next begins. Which printing you trust changes what the statistics say.
---

![](/images/2026-12-04-four-letters-at-the-line-break-hero.png)

In one clipping of the Gun Wa cryptogram the first line of type ends with the letters LDKX. The second line begins with LDKX.

In another clipping of the same advertisement those four letters appear once.

The first clipping is the one Klaus Schmeh published on 30 November in [Still unsolved: The Gun Wa cryptogram](https://klausschmeh.net/still-unsolved-the-gun-wa-cryptogram/). It is set in three lines and runs to 81 letters. The second is in his [June 2022 post under the same title](https://scienceblogs.de/klausis-krypto-kolumne/still-unsolved-the-gun-wa-cryptogram/), where he gives the source as the Denver Times of 23 July 1889. It is set in four lines, and the transcription printed beneath it, credited to a Reddit reader, has 77 letters. I read both images letter by letter. Up to the join the two agree, and after it they agree again, apart from one letter in the older, blurrier clip that I can't call either way.

## An advertisement nobody could read

Gun Wa was a patent-medicine business fronted by a Chinese physician who did not exist. [The Quack Doctor's account](https://thequackdoctor.com/index.php/dr-gun-was-chinese-remedies/) has Frank L. M. Smith opening the first branch on Larimer Street in Denver in 1888, with William Hale as manager, and offices in half a dozen other cities by 1889. The cryptogram ran over the Denver address: a block of capitals, then "GUN WA, 1629 LARIMER ST."

Schmeh has worked on it with Elonka Dunin and Taylor Leach. Schmeh writes that they have found a good deal of background, which they are holding for publication, and that the cipher itself has beaten them. The letter frequencies are flat. The index of coincidence reported in the post is 4.4%, against roughly 6.5% for English. One cipher-identification tool gave no cipher type more than a 16% probability. A second suggested the Vigenère family, and none of those hypotheses produced plaintext. A solver is offered co-authorship.

The 2022 post reported an index of coincidence of 4.1%, and two readers, Norbert Biermann and ShadowWolf, suspected a polyalphabetic cipher with a period of five. The 2026 post doesn't mention period five. It also doesn't mention that the text has grown by four letters.

## What four letters do to a period

A periodic cipher is read in columns. Write the text in rows of five, and if the key has five letters, each column was enciphered with a single alphabet and should look like ordinary language: a few common letters, many rare ones. The [index of coincidence](https://en.wikipedia.org/wiki/Index_of_coincidence) measures that lumpiness.

I ran the numbers on both versions. On the 77-letter text, the average index of coincidence across five columns is between 6.1% and 6.3%, depending on the one disputed letter. That is close to the English figure. When I shuffled the same 77 letters a hundred thousand times, about one shuffle in a hundred scored as high at period five.

On the 81-letter text the same measurement gives 3.9%, and three shuffles in four do as well or better.

The reason is mechanical. Four extra letters after position 31 push every later letter four places along, so 46 of the 81 letters land in a different column. Whatever regularity the columns held is cut in two at the join, and each half now sits against the wrong part of the other.

Two cautions. If I let the period range from two to ten instead of fixing it at five, somewhere between 15% and 19% of shuffles reach that score at some period, so the signal is suggestive and no more. And a plain Vigenère or Beaufort fit at period five gave me no English on either version.

## Which printing made the mistake

Textual critics have names for both possible errors. [Dittography](https://en.wikipedia.org/wiki/Dittography) is copying a stretch twice. [Haplography](https://en.wikipedia.org/wiki/Haplography) is writing once what should be written twice, usually because the eye jumps from one occurrence to its twin. Either could have happened here. A compositor setting this text had no words to check the work against. The job was to copy, letter by letter, a sheet of what looked like noise, and no sense of English could flag a slip.

Two things make me lean towards dittography in the three-line setting. The first is where the repeat falls. A compositor finishes a line, looks away to space it out, and comes back to the copy to find the place. That is the moment a stretch gets set twice. The 81-letter text has 80 gaps between letters and two of them are line breaks, so a repeat that belonged to the message would have about one chance in forty of straddling a break so neatly. The second is the period. An accidental deletion would be an odd way to create column structure, and the shorter text has it.

Neither is proof. The repeated stretch, XLDKXLDKX, is also the single most patterned thing in the cryptogram, and a solver who believes it is real will build on it.

## The question I am left with

A third printing would settle the matter in an afternoon. An advertiser who paid for a cryptogram presumably ran it more than once, and each resetting is an independent witness to the copy. Has anyone collated them? And of the other newspaper cryptograms on the unsolved lists, how many are known from one clipping only?

---

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition. Two yellowed nineteenth-century newspaper clippings lie side by side on a worn wooden desk, each a small block of dense capital letters rendered as indistinct painterly marks, one clipping set in three lines and the other in four. A brass magnifier rests over the end of one line, and a strand of red string runs from that line's end to the start of the line beneath it. Beside them a printer's composing stick holds a short row of metal type, with loose sorts scattered near a brass key, a fountain pen, and a sheet of antique paper ruled into five columns in iron-gall ink. A single candle, deep shadow, the quiet of a cipher room. Never photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
Two printings of an unsolved 1889 newspaper cryptogram differ by four letters. In one, a line of type ends LDKX and the next line starts LDKX. Which printing you trust changes what the statistics say about the cipher.

Full piece linked in bio.

#cryptography #unsolvedciphers #codebreaking #cryptohistory #patternrecognition
-->
