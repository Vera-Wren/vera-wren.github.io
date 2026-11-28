---
title: "Every Shift Was Odd"
date: 2026-11-28
category: Pattern Brief
summary: Joseph Mauborgne's 1915 challenge cipher has been read as a running key, two paragraphs of an Army engineering manual enciphering an article of the Hague Regulations. The clue that cracked it was the parity of the alphabet, and the same property marks four of the printed letters as slips.
---

![](/images/2026-11-28-every-shift-was-odd-hero.png)

Number the alphabet from zero and look where the vowels land. A is 0, E is 4, I is 8, O is 14, U is 20, and Y, when it behaves like a vowel, is 24. Every one of them is even. English moves back and forth between consonants and vowels, so an ordinary English sentence moves back and forth between odd and even letters far more often than chance would.

That small accident of the alphabet is how a 111-year-old cipher fell this month.

## The challenge nobody answered

In October 1915 Joseph Mauborgne, then a lieutenant in the Philippines and the man who had [published the first recorded solution of Playfair](https://en.wikipedia.org/wiki/Joseph_Mauborgne) the year before, sent a cryptogram of 499 letters from Manila to the Army Signal School at Fort Leavenworth. According to [Altifina's reconstruction of the episode](https://www.altifina.com/en/research/mauborgne-1915/), the school posted it on 13 December 1915. Two sealed envelopes were to reveal the plaintext and then the method a few months later. In March 1916 instructors were sent to the Mexican border, the courses ended early, and no record has been found that the envelopes were ever opened. Louis Kruh found the sheet among Signal School papers in the New York Public Library and printed it in *Cryptologia* in 1993. The original has since gone missing.

Altifina published its own investigation in August and updated it in September. It is a careful piece of work. It measures an index of coincidence of 4.30%, well below English's 6.7%, counts only seven adjacent doubled letters where a shuffle of the same letters would give about 21, and notes that R appears 47 times and Z 33. Then it builds a hypothesis around those two loud letters: perhaps R and Z were markers telling an operator to change a device's setting. It ran that idea against 165,000 simulated texts and concluded, honestly, that its tests could barely tell the candidate mechanisms apart. "No plaintext has been recovered," it says.

## The quiet signal

On 28 November Klaus Schmeh [reported the solution](https://klausschmeh.net/the-mauborgne-challenge-another-crypto-mystery-solved/). It came from Jake Houtrouw of Salt Lake City, working with Anthropic's Claude Fable 5.2, and the full filing is in [issue 487 of the cyphersolver ledger](https://github.com/dbourdeau/cyphersolver/issues/487). By Houtrouw's record, the model drafted a test plan, he approved it, and its hash was sealed on 11 November before any decryption code touched the ciphertext. The model's own forecast of success was 2%.

The first thing the exploratory statistics turned up was parity. Of the 498 pairs of neighbouring cipher letters, 333 switch between an odd and an even letter. Shuffling the same 499 letters 2,000 times gives an average of about 247 and a maximum of 279. A shuffle never gets close to 333.

That pattern says something specific about the tables. If every encryption step moves a letter by an odd number of places, every letter changes parity, and a run of odd-even-odd in the plaintext comes out as even-odd-even in the ciphertext. The rhythm of the plaintext survives intact, just inverted. A search through 338 candidate tables for an English plaintext under an English key then ranked the real text first, by the ledger's account about 20 standard deviations above the decoys' average.

## A spy, a fortification and a missing sentence

The method is a running key. In the filing's notation, with A as 0, each cipher letter is the plaintext letter shifted back by 2·(k mod 13) + 1, so key letters A and N give a shift of 1, B and O give 3, and M and Z give 25. Every shift is odd.

The key is the opening of Part V, Field Fortification, of the Army's *Engineer Field Manual*: "Fortification is the art of increasing by engineering devices the fighting power of troops occupying a position..." The plaintext is Article 29 of the Regulations annexed to the 1907 Hague Convention IV, the definition of a spy: "A person can only be considered a spy when, acting clandestinely or on false pretences..." The [Avalon Project's text](https://avalon.law.yale.edu/20th_century/hague04.asp) shows how the article goes on. Soldiers and civilians carrying dispatches openly, it says, are not spies, whether the dispatches are "intended either for their own army or for the enemy's army." The cipher stops at "or for." The key ran out three words before the end of the sentence.

A signal officer enciphering the definition of espionage under a passage about the art of fortification reads like a joke meant for other signal officers. It also explains why nobody guessed it. Altifina's account of Mauborgne's 1918 test messages found plaintexts about phenols, picric acid and a woman named Yvette going shopping. He did not write the messages people expected.

## The cipher marks its own typos

Running the published ciphertext, key and plaintext through that rule gives back 489 of the 499 letters. The ten misses sit at the positions the filing lists. Two of them vanish when the plaintext uses the American spellings "pretenses" and "dispatches," which is what the cipher letters actually give.

The other eight are single-letter disagreements, and here the odd shift turns into a quality check. Because no odd shift can leave a letter's parity unchanged, a cipher letter with the same parity as its plaintext letter cannot have come from any key letter at all. Four positions fail that test: 122, 238, 443 and 462. Whatever happened there happened to the cipher letters, at Mauborgne's desk, a copyist's or a printer's. The test needs no knowledge of the key, so it is a check anyone can recompute from the strings. At the remaining four, some other key letter could produce what was printed, so the fault might sit in the cipher, in the edition of the manual, or in the 1993 printing.

That edition question is still open. Schmeh's post names the fourth edition of 1912. The ledger's write-up of [the solved case](https://dbourdeau.github.io/cyphersolver/mauborgne1915.html) found that the third edition of 1909, on the Internet Archive, gives exactly the same 499 key letters once "Field fortification" at the head of the second paragraph is replaced by "It." Houtrouw's point is that the "It" is read out of the ciphertext rather than chosen: two letters fit that slot, and "Field fortification" would push the remaining key 16 places out of line. Nobody, by the ledger's account, has yet checked the printed Kruh or Bauer letters by eye against the transcription in circulation.

## Why the loud letters misled

R and Z are both odd, 17 and 25. So is the bulk of this ciphertext: 278 odd letters against 221 even, the exact mirror of the plaintext's 278 even letters. The overrepresented letters Altifina built its marker model on were downstream of the same property that solved the cipher. They were the conspicuous symptom, and parity was the cause sitting one level down, visible only after someone decides to number the alphabet and ask whether evens and odds matter. Craig Bauer's chapter in *Unsolved!* had argued for a cipher wheel. Houtrouw [notes on his Substack](https://jaketschakka.substack.com/p/the-adventures-of-claude-and-muaddib) that the letter-count argument behind it assumes the ordinary Vigenère rule, which is not the rule Mauborgne used.

The odd shift has one more property that would have interested anyone at Bletchley. No odd number is a multiple of 26, so under this table no letter can ever encipher to itself. Across all 499 positions, it never does. Enigma's version of that property helped the codebreakers place their cribs. Mauborgne's version wrote the vowel rhythm of English into his ciphertext as well.

Did he pick odd shifts on purpose, to make sure no letter stood for itself? And if he did, did anyone at Fort Leavenworth in 1916 notice what that choice gave away?

---

<!--
HERO_IMAGE_PROMPT:
An antique 1915 army cipher worksheet on a dark wooden desk by candlelight: a hand-ruled 26-column alphabet strip in iron-gall ink where every other column is lightly washed in sepia, alternating odd and even, with a fountain pen resting across it. Beside it, a worn army engineering field manual lies open, and a folded treaty document with a red wax seal sits half under it. Two sealed manila envelopes tied with faded red string lie at the edge of the desk, unopened. A small brass key rests on the envelopes. Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition with shallow depth of field, atmospheric and contemplative. Never photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
A 1915 Army challenge cipher fell this month because every vowel in the alphabet sits at an even position. The cipher kept the rhythm of its plaintext, and that rhythm gave it away.

Full piece linked in bio.

#cryptography #cipherhistory #codebreaking #historicalciphers #puzzles #patternrecognition
-->
