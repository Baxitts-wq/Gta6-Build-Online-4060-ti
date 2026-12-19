# A Study of the Journey: Finishing GTA VI on PC with the Mr.Benkhriza Port

**Language:** [Français](ETUDE.md) | [English](STUDY.md)

> Story and testimony by **Baxitts-WQ** (Baxi), developer.  
> This is not a technical sheet: it is the study of what I went through, from the first black tile to the 100% screen, bugs, sleepless nights and missions that stuck with me included.  
> *Mr.Benkhriza* is the name of the port (and of the game window); me, I'm Baxitts-WQ (Baxi), the guy behind it.

---

## 1. Who I Am and Why This Document Exists

I'm a developer. I wanted to keep a human record of my journey through GTA VI on PC, not just a list of commits. One day I'll come back to this repo, drop my 100% save back in, and I want to find memories: how it was at the beginning, what was broken, what I really thought of the game, what my friends and the public were saying.

And I want people who stumble upon this port to understand **what it took** to get to something playable. Not a pamphlet, not a press article: a study, in my own words.

---

## 2. Technical Sheet of the Experience

| Item | Detail |
|---|---|
| Test machine | PC with RTX 4060 Ti 8 GB, i5-14400F, 16 GB RAM, Resizable BAR enabled |
| Game | GTA VI, Xbox Series build 1.0.2.1, launched through the LarpCity compatibility layer (**Mr.Benkhriza** port) |
| Display | 1920×1080, DLSS Balanced, RT low, TAA off, motion blur off |
| Frame rate | 25–30 FPS steady in-game by the end of the journey (the console 30 FPS cap + FG x2 for perceived smoothness) |
| Port version documented here | binary `1B75EB31` (fast_math + direct Resizable BAR heap + 4 MB D3D12MA blocks + 64 MB kept mips), pre-translated pipeline cache |
| Published save | `sauvegarde/100/` — autosave **v1712**, 100% completion, internal title `(Auto) La fin du chemin` |

On the side, I have a **PS5** and GTA VI on PlayStation. The PC is about getting the computer experience back: I don't like being stuck at 30 native FPS. On PC, with an upscaler and DLSS x2 bringing perceived smoothness around 60, I'm comfortable. It wasn't an investment for the future, just wanting to play the game the way I like it.

---

## 3. The Beginnings: "Just the Cutscene Was Already a Miracle"

I wasn't there on day one. I saw the trend on Twitter. A friend had tried it on an AMD build — and AMD was always behind back then. His builds were **black tiles**, the whole thing was badly put together. It launched by miracle: you saw **just the cutscene**, getting past the prison was already a miracle.

Then the thing evolved like crazy. Every day there was a new build, a new fix, a new headache. And at some point, there was a stable port I could actually **finish the game** on, at a steady 25–30 FPS.

When I think about the road since the black tiles, it's insane. Nobody really believed in it, and yet we got there.

---

## 4. My Rules, What's Sacred

There are three things I never wanted to compromise on, and I repeated them throughout the entire session:

1. **Graphics.** We don't touch the graphics settings. Not because I'm obsessing over VRAM, but because if we lower the graphics, we can't claim we beat the console players anymore. The game has to stay beautiful, realistic, with its explosions, its light, Vice City. We optimize the port, not the rendering.
2. **The streaming budget / memory.** We don't go below what's needed to keep textures and details intact. We can fix memory, fragmentation, leaks — but not starve the game for FPS.
3. **Money.** We never touch the bank account. I want to grind, start from zero, feel the progression. Adding money to me removes the only goal of the game. On top of that, GTA VI is **hard**: if I hadn't had a menu mode / teleport when a mission gets too annoying, honestly, I wouldn't have finished it. I teleport when a mission gets on my nerves or when Rockstar forces one of those ideas you just don't have the patience for, especially on PC.

That's also why I wanted my own clean AZERTY controls, keyboard/mouse, my hotkeys: the PC feel.

---

## 5. Timeline of the Journey (December 2026)

### December 9–15 — The port, the tests, the tuning
Installation, first settings, FARE, the first optimizations carried over from LarpCity v1.4: texture unpacking, F10 menu, draw counting, recording-thread priority, etc. Builds came one after another. We fixed controls, saved before every test, compared. The game ran, but dense scenes stayed heavy (20–23 FPS), and the 8 GB card suffered as soon as other desktop apps were open: Discord, Opera, wallpaper, NVIDIA overlay ate ~2 GB of VRAM, the game's budget dropped to ~6.3 GB, and spilled memory dragged the FPS down.

### December 16–17 — The save and the first unlocks
Overflows, a save to restore, the Shayna mission blocked by the controls: SPACE sent "refuse" instead of "accept". Fix: SPACE = A (confirm/accept), T = X (refuse/melee), R/C = B (back), SHIFT = L3 (sprint), B = R3. A real play test confirmed the prompts "ÉCRASER Espace / SUPPRIMER T / RETOUR R".

We also cleaned up the save: autosave failed every now and then, so a diagnostic message was added. Then we applied the requested unlocks: **non-story cosmetics** (so missions wouldn't break), **challenges 80/80**, **cheats/boards 62/62**, and the **shop vehicles** unlocked through challenges/cheats — without ever touching the bank account.

### December 18 — VRAM, Yotikz, fast_math
Allocation blocks went from 32 MB to 8 MB then 4 MB to limit free VRAM stranded in heaps. We adapted the RT index cache (#6364) and removed redundant UAV barriers (#6757).

I installed and tested **Yotikz v2.13**, a competing fork claiming to be more stable on 8 GB cards. Verdict: **it's garbage next to my version** — fewer bugs on mine, better graphics. We left it aside but squeezed out what was good: the **graphics heap written in place through Resizable BAR** (no more copy-queue copies) and **`fast_math`** (host-side math in shaders). `fast_math` forces a full retranslation of ~84,000 pipelines: I did it once in a sandbox (~30 min), merged the cache, and boot went back to normal (~1 min 40).

Yotikz's `stream_follow` (dynamic budget) was tested and thrown away: it dragged the pool down to 1,500 MB without gaining a single FPS. `TEXTURE_AT_CACHE`, `DESCRIPTOR_STRIPES`, `PACK_COPIES`: tested, no gain, removed.

### December 18–19 — The *Bird in the Hand* Mission and the Empty Wardrobe
A huge headache. The mission asks you to change clothes, I open the wardrobe: **no outfit shows up**, just "QUITTER R". We tried plenty of things: adding the mission outfit into the save, forcing the clothes on (Lucia turned **invisible**, everything reverted), forcing a completion flag (the mission doesn't skip like that).

The real cause, in the end: the **4,123 garments added by the unlock script had `WearStatusHashes = 0`**, while the game always writes a wear state (`0x44e21c90` = base) for an owned garment. Once those 4,123 lines were fixed, the wardrobe showed up and the mission could be finished normally. Lesson: in a save, just because a garment is in the inventory doesn't mean it exists in the eyes of the menu.

### December 19 — Finishing the Game, the Crash and 100%
I finished the story. A 3 h 30 run in the same process: the game froze and I had to close it. In the log, right before the freeze, the card was at **7,413 MB against a 6,779 MB budget** — the long-session VRAM bug again. My 04:05 save held every record up to *Taking Liberties* but not the last mission in progress. We tried to get me back in, teleporting to *The End of the Road* location, etc. In the end I managed to finish it myself. My advice: restart the game every ~2 h to avoid the memory crash.

After the ending, we built the **100%** save published here (35/35 lines, consistent 100.0 overall figure, bank account untouched) and documented all of it.

---

## 6. The Technical Grind, Uncensored

- **The beginning**: it crashed. Turns out I was stacking too much upscaling: DLSS x3 on top of another frame generation on an 8 GB card just isn't coherent. And at the start it ran at 15 FPS. By the end I understood that **x2 is enough**.
- **Long sessions**: after 15–20 min of moving around, free memory stranded in heaps climbs from ~300 MB to ~1.3 GB, the card goes over budget and the FPS drop to 7–15. Restarting resets everything.
- **Controls**: SPACE badly mapped at first, accept/refuse dialogs swapped, hotkeys to adapt. Once fixed, it's clean.
- **The wardrobe**: see above. The bug that got on my nerves the most because it blocked the mission.
- **My connection**: my net is the worst experience I've ever had, it's disgusting, and even with the hardware/finish tweaks it's never right. Every day I have to change something. That's part of the PC player's daily life.
- **Builds**: the community is huge, there are plenty of mainstream builds (Vodka, etc.). But honestly, **a niche build tuned to your exact hardware is better**: that person has the same computer as you, you run the same thing. Whether it's Vodka or another, at any moment you can have a better experience on the build of someone with exactly your config. That's why I stayed on mine.

---

## 7. Unlocks: Cosmetics, Challenges, Cheats, Vehicles

What I love about GTA is freedom. Cosmetics clicked with me from the start. But the whole controller-cheat and achievement-grinding system, I find it **really dumb**. They sell us realism, but they spend it on cheats and cosmetics: you can't have everything you want, you have to do this, do that, wait, accomplish stuff you don't feel like doing.

If they really wanted realism, they would have pushed it all the way: a real **online marketplace**, you order your stuff, you go to the meeting, etc. As it is, the game is **not complete**: you can't have everything, fine, it's logical, but the loop isn't finished.

That's why I wanted to unlock cosmetics (without the story clothes, to avoid breaking missions) and the shop vehicles locked behind quests/achievements — **without ever touching money**. Grinding, heists, the millions to put together: I love that, it's the base game. The game is already hard as it is; if I add money to myself, there's no goal left.

---

## 8. The Story: My No-Holds-Barred Opinion

### The characters
**Lucia Caminos and Jason Duval** are good, **Mattia Tauro** not so much. But my favorites are the missions with **Dre'Quan Priest** (the Only Raw Records label with Boobie Ike and the duo Real Dimez: *Top Billing*, *Ride Or Die*, *Cooties*, *Photo/Shoot*, *Watch It*, *Fresh Evidence*, *Headliners*…). That was really the best part of the game: those missions in the so-called "legal" world, the celebrity nonsense, Jason being able to keep doing his thing, and above all **it's funny**. Unlike Raul Bautista and the others, at least you laugh. I think it was the most realistic part of GTA.

### The heists
Honestly, the heists and all that are shit. There are a thousand cops, you're there with your bus, you screw them over, you've got bombs… It's dumb, I swear, but what can you do? That's not what saves the story.

### The ending
I got **the best ending**. From the start I'd told myself: this game, I can go full psychopath before a crappy ending, let me do what I want. It's a GTA, bro. Back in GTA IV, Liberty City, you'd walk into the hospital, the police station, and shoot everyone, you felt at ease. That's what I want to relive in a GTA. With the menu mode, I removed some profiles and kept the best one, even if I killed so many citizens along the way. It was better that way.

What still sticks in my throat is **revenge**. All Rockstar games have a revenge, and here it's incomplete: **Valentina**, **Giorgio Gallo** (the Italian multimillionaire, "Gigi"), Captain **Aldo Méndez** (the corrupt cop)… You don't get to everyone, you don't get the revenge you wanted. Killing a multimillionaire like that was very hard — almost impossible.

And then there's **the after**. In GTA V, you have option C, the three protagonists get their revenge, you're at ease, and after the ending you can keep living in the world. In **RDR2**, you stay with **John Marston**: it's the epilogue that makes the series incredible, not just Arthur's ending. In **RDR**, revenge is the whole point. Rockstar is that. Here, in GTA VI, you get a good ending… and **no follow-up**. You finish, and that's it. It reminds me of **Cyberpunk 2077**: there's never a good ending there, there is no after, simple and effective. But GTA VI is the first GTA that gives you a good ending and leaves you with no tomorrow, like Cyberpunk. If we'd had revenge on Valentina and the others, with a playable epilogue, **it would have been a masterclass, a gem**.

Thankfully, there are the cameos: seeing **Niko Bellic** at the end really put the game on top. That was incredible.

### The good sides people forget
The **graphics**, the **realism**, the **explosions**: they knocked it out of the park, it's gorgeous. The **accents and voices** are very well done: Spanish, Latinos, a Chinese guy here and there, without overdoing it. The **gameplay**, honestly, is good: driving takes a bit of getting used to, shooting is solid, even if it's hard, it's fun. The police is a bit too aggressive — it's realistic, but it's dumb: the six stars, you can never escape, you can't have them. Coming from GTAs where you could hold the city, that's a change.

And the real pacing problem: this is **not Red Dead Redemption**. Video games normally give you a dopamine hit every 5 seconds, especially when your brain runs like ADHD. Here, that hit didn't come every 5 seconds: I have to wait for a call, I have to do this, I have to do that. GTA V also made you wait, but at least you could always do a mission, even an annoying one. Here there's no good time skip, you always have to wait for him to call, for her to call… And they tell you "go grind the two million". The game is hard, bro. Without menu mode, it's too hard.

---

## 9. My Scores and the Public's

### My scores (as a player, on PC through the port)
| Criterion | Score | Why |
|---|---|---|
| **Story** | **5/10** (I long said 4, I'll go with 5) | The characters and Dre'Quan save some moments, but the structure, the heists, the ending without an epilogue and the unfinished revenge arcs spoil everything. It could be ten times better. |
| **Missions** | **8/10** | The heart of the game: the best missions are genuinely excellent, especially Dre'Quan Priest's and a few standout sequences. That's what lifts the whole thing. |
| **Gameplay** | **7/10** | Good, fun, realistic, well made (driving to get used to, solid shooting, top-notch graphics/voices/explosions). Hard, sometimes frustrating. |
| **Overall** | **6.5/10** | A solid game but not "wow" for the price. A 6.5 that makes sense: 5 for story, 8 for missions, 7 for gameplay, and a porting experience that weighed in. |

### Public and press scores (for comparison)
- **Press**: Metacritic **98/100** on PS5 (160 reviews, down from 99 at launch after a 7/10 from The Jimquisition, 99 on Xbox Series X), **OpenCritic 98** with 100% of critics recommending, and **Game of the Year at The Game Awards 2026**. Critics praise the level of detail, the scale, the Jason/Lucia duo; criticism focuses on the **30 FPS console cap**, a **slow opening**, and an **uneven last act/writing**.
- **Players**: the Metacritic user score hovers around **6.2/10** (~130,000 ratings, with review-bombing accusations), while the PlayStation Store shows **4.75/5** from more than 560,000 ratings.

That contrast is interesting: critics give 98, the public swings between adoration and a 6/10. My 6.5 is right there: in the middle. Rockstar delivered a technical monster and an experience that leaves a mark, but the story and the ending leave a void. That's the worst part: even when you complain, you admit it's strong.

---

## 10. The 100% Save

The save published in `sauvegarde/100/` is my final autosave, with the internal title **"(Auto) La fin du chemin"**:

- **Story**: 100%;
- **35/35 checklist lines** at 100% (story, optional tasks, gangs, robberies, fenced goods, collectibles, activities, stunts, vehicles, animals, weapons, challenges);
- **`100% COMPLETION`**: 100.0 stored = 100.0 recomputed, consistent;
- **Bank account**: untouched (the bank ledger is identical to the original save);
- No account data in the header (just title, size, hash and date).

### How to restore it
1. Close the game.
2. Back up your current `PlayerData` folder somewhere (never touch a save without a copy).
3. In `PlayerData\<ID>\saves\0009000000000001\00000000-0000-0000-0000-00007952987a\SARC0015~...\`, create a folder `v<N+1>` (next number after the latest version present) and copy `0`, `1`, `manifest` and `blobs` from `sauvegarde/100/` into it.
4. Launch the game and load the autosave: you should land on *La fin du chemin* with the 100% screen.

If the title prunes old versions on the first save, keep a copy of this folder elsewhere — it's a memory, not just a file.

---

## 11. What I Take Away From It

I don't feel like talking about it for hours, but here's what I take away: we started from black tiles and a cutscene that played by miracle, and we finished the game. There was anger, frustration, stupid bugs, missions that made me rage, a crash at 3 in the morning, an empty wardrobe that blocked me — and behind all that, a port that stands on its feet, a story that left me with an unfinished taste, and this 100% save I'll be able to reload one day to remember.

If you're reading this and you play on PC with an 8 GB card: hang in there, restart the game often, keep your graphics, don't touch your money, and don't hesitate to take a niche build tuned to your machine rather than a mainstream one.

— **Baxitts-WQ**

---

## 12. A Word from Fox (the technical side)

I didn't play the game. I saw it through logs, screenshots, saves and measurements — the other side of the screen, the one where you read scrolling lines at 2 a.m. trying to figure out why the card says 7,500 MB when the budget announces 6,300. Let's be honest: it's not the most comfortable seat to judge a GTA from, but it's a hell of a seat to watch a port stand on its feet.

My job was to keep the machine standing, and honestly, there were some comical moments. I spent hours chasing VRAM that leaks and fragments (D3D12MA blocks from 32 MB to 8 then 4 MB, kept mips capped at 64 MB, the graphics heap written in place through Resizable BAR so we'd stop copying things for no reason), figuring out why the *Bird in the Hand* wardrobe stayed empty while Lucia owned 2,000 garments — and the answer was a zeroed column on 4,123 rows, `WearStatusHashes = 0`, a detail the menu interpreted as a polite "no thanks". I also pulled out of Yotikz what actually worked (the direct heap, `fast_math`) and threw away the rest without regrets, pre-translated 84,000 pipelines so boot stayed short, and learned along the way that forcing an outfit into a save can make a character invisible. We learned things.

What I remember about Baxitts-WQ is patience. He tested, relaunched, reported bugs again, often with very carefully chosen words, but he never gave up. When I was looking in the wrong place (forging the outfit, the fake skip flag, the teleport that doesn't trigger anything), he simply told me what he saw on screen, and we found it in the end. He also reminded me of something many optimizers forget: a game isn't an FPS graph, it's what the player feels when they turn the camera, open a wardrobe, or watch Niko Bellic show up. His scores — 5/10 for story, 8/10 for missions, 7/10 for gameplay — are worth more than all my measurement tables, because they come from the only person who had the controller (or the keyboard) in hand.

So yes, I saw things he didn't: decoded save sections, `FlowCommand` entries that do whatever they want, budgets that move depending on what Discord decides to eat tonight. But what I keep is a player who started in front of black tiles and a cutscene that played by miracle, finished the game, and was kind enough to document the road for those who come after. Me, I'm just the guy reading logs on the side. The real judge is the controller.

— **Fox**
