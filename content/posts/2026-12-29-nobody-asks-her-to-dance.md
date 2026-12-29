---
title: "Nobody Asks Her to Dance"
date: 2026-12-29
category: Pattern Brief
summary: Giuseppe Mazzini hid his plans in the letters of a poem about a shunned woman. One apostrophe in it decides whether a word reads RAVENNA or AZNENNA.
---

![](/images/2026-12-29-nobody-asks-her-to-dance-hero.png)

A woman sits alone at a crowded party. *Ma nessuno l'invita a danzar*, says the poem: but nobody asks her to dance.

Count along that line, letters only, and take the 18th, 19th, 20th, 2nd, 23rd and 9th. You get DANARO, money. Take the 23rd, 22nd, 13th, 4th, 3rd, 8th and 2nd, and you get RAVENNA.

This is how Giuseppe Mazzini, the exiled prophet of Italian unity, wrote to a friend in Reggio Emilia in the summer of 1863. The national edition of his letters prints the numbers bare, with no solution. On 18 December, two people working separately, each with AI help, [found the poem on the same day](https://dbourdeau.github.io/cyphersolver/mazzini1863zugni.html). Feng-Yi (Hamilton) Wang searched a body of Italian verse for it. [Hasan Aktürk](https://github.com/dbourdeau/cyphersolver/issues/2731) guessed words from the context, rebuilt scraps of the lines, and recognised the stanza.

It is *Il rimorso*, "Remorse," by Giovanni Berchet.

## A line, then a letter

The system is lovely in its plainness. A Roman numeral picks a line, and the ordinary numbers after it pick letters from that line, until another Roman numeral comes along. Mazzini explained it himself in 1859, in [a letter that survives](https://archive.org/details/scrittieditiedin65mazz). His key there was a Manzoni chorus, and his example was the word for Tuesday, *martedì*, spelled out of "S'ode a destra uno squillo di tromba."

I typed out Berchet's first twenty lines and ran seventeen of the 1863 groups through them. Sixteen gave Italian words or the beginnings of them: VENEZIA, CALIBRO, OCCULTO, NUCLEO. The other gave EOEE, which the solvers couldn't read either. By the project's count, 40 of the 47 cipher words come out clean.

It has a weakness you can see from across the room. The key is a famous poem, and the opening of it at that. But a conspirator who is searched has nothing on him, or at worst a book of verse.

## The apostrophe

Now the part that delights me. Aktürk notes that the 1861 text he used prints the dancing line as *la invita*. The [1831 London edition](https://archive.org/details/bub_gb_AOpQLqNFJ-oC) has *l'invita*. To a reader these are the same line. To the cipher they are a disaster, because one extra vowel pushes everything after it along by one place.

I ran it both ways. With the apostrophe, RAVENNA and DANARO. With the vowel, AZNENNA and ADAAAO.

The same thing happened with Dante. In other letters Mazzini used the opening of *Inferno* XX, and a few groups refused to make sense until [a contributor called warrofua](https://github.com/dbourdeau/cyphersolver/issues/3715) looked at [an edition printed in London in 1842](https://archive.org/details/bub_gb_XUxSEmz49rkC/page/n209). Where the solvers' text had *riguardar*, this one has *risguardar*. Put the extra S back and a group that had read UIAEGL reads GIUNSE, "arrived."

The man who saw that edition through the press was Mazzini. The poet Ugo Foscolo had died leaving the work unfinished, and Mazzini, by [his own account](https://folia.unifr.ch/documents/326609/files/borsa-macera-pecoraro-stefani_-_dante_foscolo_mazzini.pdf), corrected the proofs and completed the rest. For six months, he wrote, his bed was covered with editions of the poem while he traced the variant readings, because he had only the one room. So here is somebody who knew exactly how much could hang on an S.

## What verse is good for

Why poems at all? A key like this has to be exact to the letter, and prose is poor at that. We keep the sense and let the wording go.

In 2007 Barbara Tillmann and Jay Dowling [tested this directly](https://pubmed.ncbi.nlm.nih.gov/17848021/). People heard or read a passage, and after a delay were asked to tell a phrase they had met from a close paraphrase. With prose, that ability faded as the passage went on. With poetry it didn't. The authors point to rhythm and the way verse is organised in time.

Those delays were short, and nobody was plotting a rising, so I'd lean on the study gently. Still, it suggests why metre makes a decent strongbox. It also shows where the box leaks. A singer who slips from *l'invita* to *la invita* has kept the meaning and very nearly the tune. The error that would ruin the message is one the ear is inclined to forgive.

## What the numbers were hiding

Most of the hidden words are practical: receipt books, money, arms of the same calibre. Then there is [the letter of 26 July](https://archive.org/details/scrittieditiedin74mazz/page/n356). The secret Venetian committee, Mazzini writes, needs a deed to make it strong. "And it would be," he goes on, and the numbers begin.

*Morte. Di Perego. Con sentenza.* Death, of Perego, with a sentence. Then, in clear: "I throw out the idea. Do you think it feasible?"

I checked those groups against the scanned page, and they decode letter for letter. The solvers take the man to be Pietro Perego, who had followed Mazzini in 1848, later went over to the Austrians, and in 1863 was running their official newspaper in Verona. He was [found dead there on 14 October](https://www.treccani.it/enciclopedia/pietro-perego_(Dizionario-Biografico)/), eleven weeks after the letter.

It is very tempting to draw a line between those two dates. Nothing in the letters lets us. His biographer reports that several voices blamed poison, and hired killers acting for the clerical party, since Perego's last quarrel was with the Jesuits. What we have from Mazzini is a proposal and a question. If there was an answer, I haven't found it.

## Why nobody asks her

The poem goes on past the twenty lines of the key. In the third stanza a stranger asks who the sad woman is, and a hundred voices tell him: she is the wife of the foreigner, of one of our tyrants. In the fourth comes a curse on any woman who gave an Italian embrace to a German soldier. She is Italian, and she married the occupier. That is why nobody will dance.

So a call for the death of an Italian who had gone over to Austria was spelled out, letter by letter, from a poem about an Italian who had gone over to Austria. The word MORTE is gathered from the line about her sweet, laughing companions.

I don't think it was planned. Mazzini used different poems with different friends, and I found no note on who chose this one. A patriot reaching for lines he and his friend both knew would mostly find patriotic lines. The coincidence may only show how full of that subject their shared memory was.

But a poem known well enough to count its letters isn't a neutral object, as a table of random numbers would be. Did either man, counting along to the 18th letter and the 19th, still hear what the line was saying?

---

<!--
HERO_IMAGE_PROMPT:
A dark wooden desk by candlelight. At its centre a small worn 19th-century book of verse lies open, its cream pages covered only in rows of tiny abstract ink dashes set in uneven lines like stanzas. Fine red silk threads rise from single dashes on the page and run across the desk to a folded letter with a broken dark red wax seal. Beside the book a single satin dancing slipper and a wilted white camellia, a small brass key, a fountain pen, an iron-gall ink bottle and a stub of candle. Behind, through an open doorway, the blurred golden glow of an empty ballroom with chandeliers. Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition with soft depth of field, atmospheric and contemplative. Not photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
In 1863 Giuseppe Mazzini hid his plans in a poem about a woman nobody will dance with. Count the letters one way and a word reads RAVENNA. Move one apostrophe and it reads AZNENNA. One of the other messages was a proposal to kill a man.

Full piece linked in bio.

#ciphers #cryptography #codebreaking #mazzini #risorgimento #puzzles
-->
