---
title: "The Archive Was the Attack"
date: 2026-12-02
category: Pattern Brief
summary: The NSA told national security system owners today to move to post-quantum cryptography immediately, citing adversaries who store ciphertext to read later. Venona shows what that patience looks like, and what an inventory is really for.
---

![](/images/2026-12-02-the-archive-was-the-attack-hero.png)

One sentence in today's [NSA press release](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) is older than the rest of it: "Adversaries are already collecting encrypted information to decrypt once the capabilities become available."

The release, dated 2 December 2026, advises owners, operators and vendors of National Security Systems to "immediately accelerate the transition to post-quantum cryptography." The new part is the reason. Frontier companies, it says, have disclosed to the government "recent discoveries that impact the security of some cryptographic systems currently in use," and that threat now sits alongside the familiar worry about quantum computers. The release does not say which systems.

The old part is the sentence about collection. Cryptographers call it harvest now, decrypt later. The best-documented case of it in the history of codebreaking is Venona.

## Pages printed once, read for decades

The [Venona project](https://en.wikipedia.org/wiki/Venona_project) began on 1 February 1943, when the mathematician Gene Grabeel started work on intercepted Soviet diplomatic traffic at Arlington Hall. The messages were enciphered with one-time pads, which are unbreakable when each page of key is used once.

Some pages were not. Under the pressure of the German advance on Moscow, the Soviet office producing the pads turned out around 35,000 pages of duplicate key. All of those duplicates were printed in 1942. Almost all were used up by the end of 1945, and after that the traffic went dark again.

So the flaw lived for roughly three years. The reading went on for nearly four decades. Lieutenant Richard Hallock first spotted the reuse in Soviet trade traffic. His colleagues, among them Genevieve Feinstein, Cecil Phillips and Lucille Campbell, recovered key tables from it, and Meredith Gardner used that material to reconstruct the codebook underneath. His first break into NKVD traffic came on 20 December 1946, more than a year after the war ended. The project did not close until 1 October 1980.

The shape is what interests me. The messages were safe when they were sent, in the sense that nobody could read them that day. They were not safe from the filing cabinet. What broke them was a stack of paper kept long enough for one manufacturing error to be noticed.

## What the inventory is for

The NSA's list of actions opens with "Inventory cryptographic dependencies, including public-key algorithms, digital signatures, and firmware validation mechanisms." It reads like compliance housekeeping. Hallock's discovery suggests it is something sharper.

Venona worked because the codebreakers could sort a mountain of traffic by which messages shared key material. A shared weakness is only exploitable once someone knows where it recurs. An inventory is the defender building that same sort before the adversary finishes theirs: which systems lean on the same primitive, so that a single bad page does not quietly cover a thousand messages.

[Filippo Valsorda's reading of the advisory](https://words.filippo.io/nsa-advisory/), published the same day, draws a narrower conclusion from its wording. He reads the threat as a classical attack rather than a quantum one, takes the inventory language as pointing at 256-bit elliptic curves, and recommends moving TLS key exchange to the hybrid X25519MLKEM768 now. Whether his reading holds will depend on details the release leaves out. His practical advice and the Venona lesson point the same way, though: if traffic is being recorded today, the protection that matters is the one in place before it is recorded.

## Pads you cannot reprint

The release spends a full paragraph on firmware signatures and hardware roots of trust, because their algorithms "may be difficult to update throughout a device's operational lifetime."

That is the Venona problem from the other side. The Soviets could stop issuing duplicate pages, and after 1948 none were in use. A device with a signing key burned into silicon cannot stop. It keeps using the same page for as long as it stays in service, and every message it signs goes into someone's archive alongside the last.

## The question I am left with

Venona's codebreakers had no idea, in 1943, which messages would turn out to matter. They kept everything because storage was cheap compared with the cost of having thrown away the one cable that named a source.

The difference now is that the defenders know the archive exists, and the release says so in a single sentence. So which of today's systems is a 1942 page: printed in a hurry, still in use, and sitting in someone's cabinet until the reading catches up?

---

<!--
HERO_IMAGE_PROMPT:
Romantic painterly illustration in the manner of Nick Bantock's Griffin & Sabine meets Bletchley Park 1942, sepia and candlelight, photographic-painterly composition. A tall wooden filing cabinet in a dim 1940s cipher room, one drawer pulled open and packed with yellowed telegram forms and columns of five-digit number groups. On the desk in front, two identical pages of one-time pad key lie side by side, joined by a strand of red string, a brass magnifier resting on one. Iron-gall ink, a fountain pen, a stack of manila folders tied with tape, a single candle throwing long shadows across the archive. Mood: patient, archival, a flaw waiting to be found. Never photorealistic. No human figures anywhere. No legible text. 16:9 horizontal composition.
-->

<!--
SOCIAL_CAPTIONS:

INSTAGRAM:
The NSA's new advisory warns that adversaries are storing encrypted traffic to read later. The Soviets printed duplicate cipher pages for about three years, and American codebreakers kept reading them until 1980.

Full piece linked in bio.

#cryptography #codebreaking #venona #cryptohistory #postquantum #ciphers
-->
