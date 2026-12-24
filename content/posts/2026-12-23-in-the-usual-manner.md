---
title: "In the Usual Manner"
date: 2026-12-23
category: Pattern Brief
summary: Two American reports explain how German agents in Chile turned ANTOFOGASTA into a string of digits. Both skip the one step a newcomer needs.
---

![](/images/2026-12-23-in-the-usual-manner-hero.png)

ANTOFOGASTA becomes 16074852913. How?

Klaus Schmeh [put that question to his readers today](https://klausschmeh.net/help-needed-how-did-this-key-generation-procedure-work/). The word is a port in Chile, and the digits are a key for the *Schlüsselrad*, a pair of concentric disks that German agents turned with a pencil during the Second World War. Two American documents describe the method. Schmeh, who has written widely about historical ciphers, found that neither made it clear to him.

The first answer arrived within the hour, from a reader named Rimona Christian: number the letters by their place in the alphabet, and when a letter repeats, count from left to right. The three As take 1, 2 and 3. F is 4, G is 5, N is 6, the two Os are 7 and 8, S is 9. The two Ts would be 10 and 11, but only the last digit is kept, so they become 0 and 1.

Christian compared it to working out the rhyme scheme of a poem, which is lovely, and closer to the feel of the thing than either report gets.

## Two explanations that explain nothing

Here is what makes me want to pin this one to the wall. Both documents do state the rule.

The [1945 history of Coast Guard Unit 387](https://archive.org/details/HistoryOfCoastGuardUnit387), the codebreaking unit Elizebeth Friedman founded, says the keyword was "numbered alphabetically in the usual manner." David Mowry's later [NSA history](https://archive.org/download/ticom/cryptology_of_gis.pdf) says it was numbered "as for a transposition key."

If you have ever keyed a columnar transposition, either phrase is complete. If you haven't, each one points at a door and declines to mention the handle. The writers were specialists addressing specialists, and to them the numbering must have looked like something everybody does.

Psychologists call the general problem the curse of knowledge, and one recent account of it surprised me. Jonathan Tullis and Brennen Feder had people study trivia answers and then estimate how many novices would know them. [Studying made the estimates worse](https://pubmed.ncbi.nlm.nih.gov/36575349/). The familiar explanation is that experts lean too hard on their own experience, yet reducing that reliance did not help. The authors conclude that the estimators lacked good cues about what other people know.

That fits "the usual manner" rather well. Nothing on the page would have told its author that the phrase was empty.

## The example knew more than the prose

The Coast Guard report has one more thing to offer, and it sits overleaf from the passage Schmeh reproduced: a complete worked message. *FUER WILLEM X HIER ALLES WOHL X WIE GEHTS MIT IHNEN X GRUESSE X ALBERTO XX.* For Willem, all well here, how are you, greetings, Alberto. Above each letter is its key digit, and below it the cipher letter.

I ran the 59 letters through a short script to see whether the description holds up. The rule in the text is that each key digit turns the lower disk that many places further on, and the turns accumulate. It works for every letter, once I allow for one faint character in the scan that I had first read as an M and now take for an H.

The example also departs from its own instructions. The key is eleven digits from the word, then two for the number of five-letter groups, then four for a time: seventeen in all, repeated as needed. In the worked message it runs through twice, starts a third time, gets five digits in, and begins again from the top. The cipher letters follow that broken sequence exactly. Feed the script the tidy version and it goes wrong at the fortieth letter, exactly where the key restarts. Perhaps an unstated rule is at work, but I suspect somebody lost their place and carried on.

## What the listener already had

The report adds a detail that made me wince. The group count and the time were sent in clear at the head of the message. So six of the seventeen key digits were being announced to anyone tuned in.

It gets a little worse. Number any eleven letters this way and you always get the same eleven digits in some order: 1 to 9, a 0, and a second 1. They always add up to 46. A listener who didn't know the word could still work out how far the disk moved over each full pass of the key, by adding 46 to the six digits sent in the open. For the worked message that makes 58, or two full turns of the alphabet and six places over.

I haven't seen evidence that Unit 387 used that particular shortcut. It is simply sitting there in the arithmetic.

## Whistled from the rooftops

Because the example gives both plaintext and ciphertext, it also gives up the lower disk's scrambled alphabet. My script recovered 23 of its 26 positions, and the report prints the whole sequence a few pages later, because the same alphabet turned up in another cipher machine, a Kryha used on the Argentine circuit:

E S P F I T V O N A L D C H R B G J K M Q U W X Y Z

The tail is alphabetical, which is the mark of a key phrase: write out a sentence, drop every letter you've already used, then add whatever remains in order. On the pages I read, the report doesn't say what the sentence was. Say the front half aloud, though, and it starts to sound like German. *Es pfeift von allen Dächern.* Writing the umlaut as AE and dropping the repeats gives exactly those first fifteen letters.

It means something like "it's being whistled from all the rooftops," and it echoes a common idiom, *das pfeifen die Spatzen von allen Dächern*: the sparrows are whistling it from every roof. [Duden's gloss](https://www.duden.de/rechtschreibung/Spatz) is that the thing has long ceased to be a secret and everybody knows it.

The phrase is my reading, and I'd be glad to hear from anyone who has seen it recorded elsewhere. If it's right, somebody setting up a secret alphabet picked a proverb about secrets that don't keep, and the Coast Guard duly wrote it down.

So two sets of people left something out. One had a joke and kept quiet about it. The other had a rule and thought they had explained it. Which of your own instructions says "in the usual manner," and who would you have to ask to find out?

---

<!--
HERO_IMAGE_PROMPT:
A dark wooden desk by candlelight. At its centre, a hand cipher device made of two concentric brass and card disks, the lower disk edged with fine notches like a gear, a slim pencil resting in one notch as if about to turn it, the markings on the disks only tiny abstract strokes. Behind the desk a small window looks out on dusk over tiled rooftops, where a row of small sparrows sits along a ridge. On the desk an open notebook with rows of abstract ink dashes, a fountain pen, an iron-gall ink bottle, a brass key and a loose curl of red string. Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition with soft depth of field, atmospheric and contemplative. Not photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
A 1945 American report says a German spy's keyword was numbered "in the usual manner" and leaves it there. Eighty years on, a cipher historian had to ask what the usual manner was. The disk's scrambled alphabet seems to hide a proverb about secrets nobody keeps.

Full piece linked in bio.

#ciphers #cryptography #codebreaking #ww2history #cognitivescience #puzzles
-->
