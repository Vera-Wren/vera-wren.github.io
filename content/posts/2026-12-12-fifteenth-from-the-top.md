---
title: "Fifteenth From the Top"
date: 2026-12-12
category: Pattern Brief
summary: General James Wilkinson's spy letters were encoded by page and row in a dictionary nobody could find. A new reading names the book, and the check came down to a librarian counting entries in a column.
---

![](/images/2026-12-12-fifteenth-from-the-top-hero.png)

On 5 December 2026 a librarian at NC State University's D. H. Hill Jr. Library opened the page images of a 1789 dictionary and counted down a column. "Acquainted" was the 15th entry from the top. "Acquisition" was the 24th. Both sat in the left column.

That count, made at the request of a caller from New York State, is the closing check on a puzzle that has been open since at least 2020: which book General James Wilkinson used to encode his letters to his Spanish paymasters.

## A code written in coordinates

[Wilkinson](https://en.wikipedia.org/wiki/James_Wilkinson) was Senior Officer of the US Army and later the first governor of the Louisiana Territory. Letters found long after his death in a Cuban archive showed he had been an agent of the Spanish Crown for nearly his whole career. His cipher correspondence with Spanish officers survives in the Library of Congress.

The system mixes two kinds of substitution. Common words and names come from a numbered table, written with a caret: `[1255]^`. Everything else comes from a dictionary, written as a page, a row, and one or two bars for the column. In the notation of [Chu, Valenti and Knight's 2020 paper](https://aclanthology.org/2020.emnlp-main.471/), `123.[4]=` is the fourth row of the second column of page 123.

So each dictionary code is a coordinate in a book. Without the book, you can only read the words someone already wrote out in plain beside the code. Chu, Valenti and Knight said plainly that despite serious efforts they could not obtain the dictionary. Working from the distribution of codes, they estimated it at about 780 pages with 29 rows to a column. Their neural language model, searching the alphabetical gaps between known words, read 75.1% of the cipher words in their test material correctly. Two letters in the system stayed unread.

## Measuring a book you cannot see

[Klaus Schmeh reported on 6 December](https://klausschmeh.net/more-decipherments-reported-by-my-blog-readers/) that a reader, John Bellocchio, had read both of those letters and named the dictionary: Thomas Sheridan's *Complete Dictionary of the English Language*, printed by William Young in Philadelphia in 1789. Bellocchio's [write-up](https://klausschmeh.net/wp-content/uploads/2026/12/Wilkinson-Decoded.pdf) says he set the questions and directed the research, with Claude, Anthropic's AI model, as his research tool for building word lists from scans and running the counts.

The method is what held me. The solved letters pin 39 words to known pages, from "accomplish" on page 6 to "yourself" on page 765. Any candidate dictionary can be tested against that list: find those 39 words in a scan, scale the scan to the same length, and measure how far each word lands from where the code says it should be.

Two printings of the same work miss each other by under two pages in the first half of the alphabet. Boyer's English–French dictionary misses by more than four. Bailey, Dyche, Fenning, Barclay, Martin and Rider fall well outside. The spacing of the word list points to Johnson's family, and Sheridan's first London edition of 1780 fits A–K most closely, within 0.7 pages. Yet none of the 39 scanned printings Bellocchio measured matched page for page. Every Johnson-family scan gives the second half of the alphabet 5 to 15% more room than the code's book does.

That shape points to one edition with no free scan he could find: the Philadelphia printing, a single duodecimo volume of 766 unnumbered pages in two columns. The last solved word sits on page 765, with only the Z words after it. Its only page images are in a licensed database, so Bellocchio telephoned libraries that subscribe and asked someone to count.

## What a single row is worth

The solved letters place "acquainted" at `8.[15]-` and "acquisition" at `8.[24]-`, rows 15 and 24 of one column on page 8. The librarian found them at rows 15 and 24 of the left column. Bellocchio is careful about the weight of this. On its own, he estimates, a match at one row could happen by chance about once in twenty tries. Taken together with the length, the two-column format, the word list and the two-part printing, the match lets him treat the book as identified. An earlier count at another library, made from a hard-to-read scan, put the two words a row apart, and he set it aside because Sheridan's own list has "acquire" between them. The American Antiquarian Society has been asked to repeat the count.

There is a nice piece of circumstantial support too. A clerk in the governor's office in 1795–96 swore the cipher used a small English dictionary, with page and line numbers. And the 1799 auction list of [Manuel Gayoso de Lemos](https://en.wikipedia.org/wiki/Manuel_Gayoso_de_Lemos)'s library includes a Sheridan dictionary in one volume, though its edition is not recorded.

## The letters themselves

Both letters concern drawing Kentucky toward Spain in 1795. One, probably Wilkinson to Gayoso from Fort Washington, introduces a Kentucky supreme judge sent as "the secret agitator of a body of notables," and asks that he be put on the Spanish pension list. Sheridan defines an agitator as "he who manages affairs," which is the sense the code chose. The other, probably from Gayoso at Fort San Fernando, describes taking the Chickasaw Bluffs with "our fleet" and calls trade "the true connexion" with the western settlers.

The reading is honest about its gaps. Of 1,336 words in the two letters, 132 are unread and 90 are marked as guesses. On a solved test letter the method read 163 of 182 words correctly, against 75% for the 2020 computer method on the same letter. Every word has an evidence row, and the scripts that rebuild them are published.

What stays with me is the physical end of the chain. A cipher whose security rested on one small book was finally checked by a person with a database login, counting fifteen lines down a column. How many other "lost key" ciphers are lost only because their book was never scanned?

---

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets a 1790s frontier governor's study, sepia and candlelight. A small leather-bound duodecimo dictionary lies open on a writing desk, two narrow columns of tiny unreadable print, a slender brass ruler laid across one column with a single line marked by a thin red thread. Beside it, a folded letter covered in rows of numbers with small bars and carets above them, an iron-gall ink bottle, a quill, a brass key and a broken wax seal. In the background, a faint parchment map of a wide river with bluffs. Warm candlelight, painterly art with photographic framing and shallow depth of field, quiet and contemplative. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
A general in the pay of Spain encoded his letters as page and row numbers in a dictionary that nobody could find. In December 2026 the book was named, and the final check was a librarian counting fifteen entries down a column.

Full piece linked in bio.

#cryptography #ciphers #codebreaking #historyofcryptography #earlyamericanhistory #patternrecognition
-->
