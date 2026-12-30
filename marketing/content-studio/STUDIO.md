# Content Studio log (FenderU)

Future runs: read this first, then `fenderu-standing-rules`, HQ.md §3, `marketing/tiktok-instagram/launch-plan.md`, `marketing/research/social-playbook-2026-11-09.md`, `marketing/captions.md`.

## Built

| Date | What | Where |
|---|---|---|
| 9 Nov 2026 | FenderU F1, F2-A, F2-B, F3-A, F3-B, F4, F5-A, F5-B (research section F). Each has a 9:16 master, a 1080x1350 still and a frame grid; F5 also has carousel slides | `2026-11-09/` (see PACK.md); builder `build_studio.py` |
| 11 Nov 2026 | FenderU G1-G5, all hooks approved (launch-plan P1, P2, P3, P5, P6). Each has a 9:16 master, a 1080x1350 still, a frame grid and a first frame | `2026-11-11/` (PACK.md); `STUDIO_PACK=2026-11-11 python3 build_studio.py` |
| 9 Nov 2026 | The Outfit: **not built**. The repo isn't reachable from this session (attach refused, no clone credentials) | — |

## Garrett's approvals (his word, with date)

| Date | Word | Covers |
|---|---|---|
| 6 Nov 2026 | "Approve the post." | TikTok/Instagram pack P1-P6 as shown, hooks P1-P6 included (launch-plan.md); P1 first. HQ.md §3 wins, so the P5 and P6 hooks are approved (confirmed by SI Claude Head, 9 Nov). |
| 13 Nov 2026 | "post G1" | G1 to the Facebook Page (reel, UploadVideo) and Pinterest (video pin). **Not yet posted:** the Make connector failed to connect on 13 Nov, so it posts as soon as Make is back. File: raw.githubusercontent.com/GarrettOU/FenderU-/79bc533/marketing/content-studio/2026-11-11/fenderu/G1/G1.mp4 (checked: 200, 2.07 MB) |
| — | none yet | Content Studio F-series |
| — | none yet | Keyword-style Pinterest title (DRAFT, PACK.md) |

## Posted (where, when)

- **13 Nov 2026: G1 posted to TikTok (@fenderullc) by Garrett from his phone** (he said "posted"). Caption: the reel caption with 5 hashtags. Sound: his pick from the in-app library, or none.
- **13 Nov 2026, 16:19 UTC: G1 posted to the FenderU Facebook Page** as a video. Page check passed: the connection lists exactly one page, FenderU 1235020856358701. Make scenario 6138548 used UploadVideo with the bank reel caption whole, execution fdaa7ab99c154ec8bf749659968d3d53, SUCCESS. The slot was borrowed from 6229425 and given back (6229425 active again, 6138548 inactive); 6374100 was not touched.
- **14 Nov 2026, 18:26 UTC: G1 still pinned to Pinterest** on Garrett's "pin G1 still" (13 Nov). Board: Patriotic Boat Fender Covers (763852855489296990). Title: "MAGA fender covers — marine-grade neoprene, sold as a 2-pack." Description: the group-post caption without hashtags. Link: https://fenderu.com/. Image: G1-still-1080x1350.jpg at 79bc533. Make scenario 6229425, execution 1f088f931d59407881d1143aea57c7e1, SUCCESS. The scenario was temporarily set to this single pin, then restored to its five-pin blueprint and left active.
- Video pins: not built. That needs a Pinterest media-upload step and waits on "build video pins".

- **20 Nov 2026: H1 posted to the FenderU Facebook Page** on Garrett's "post H1". Page check passed: the connection lists one Page, FenderU 1235020856358701. Make 6138548 used UploadVideo with the bank reel caption whole, execution 9a2e4834af224b6e9f46ab77c39f6a3f, SUCCESS. The slot was borrowed from 6229425 and given back; 6138548 was restored to its R1 blueprint for the Saturday task and left inactive. TikTok: H1.mp4 was sent to Garrett for a phone post, because vidIQ still has no connected accounts.

- **25 Nov run (sweep):** Garrett's 20 Nov "Stop saying right down to your fenders." and the drawstring correction ("elastic top" is wrong) are applied to all Studio work.
  - Rebuilt under the same names: G3 (hook now "MAKE AMERICA GREAT AGAIN."), H4 (boat line now "MAKE AMERICA GREAT AGAIN."), F2-A and F2-B ("ELASTIC TOP." replaced by "SOLD AS A 2-PACK.").
  - Every PACK.md caption now uses the bank's new reel line, "Make America Great Again."
  - The banned list now includes "right down to", "elastic" and "like fabric covers".
  - Still live with the old phrase in the caption: the Facebook posts of G1 (13 Nov) and H1 (20 Nov, posted about 7 hours before the ban). Editing or removing a live post needs Garrett's word ("fix captions").
  - TikTok: H1 is not on @fenderullc yet (4 videos, newest is G1 at 459 views, 18 likes, 3 comments). vidIQ still has no connected accounts.
  - Cyber Monday (30 Nov) the site shows $89 all day. Studio end cards say $119, so nothing from the Studio goes up on 30 Nov.

- **2 Dec run.** No new approvals from Garrett since "post H1" (20 Nov).
  - F1 was rebuilt under the same name. The 29 Nov fit list ("yes it fits all those") makes "Extreme Max BoatTector" a banned name, so F1's brand cards are now Bass Pro Shops, Dock Edge, Seachoice, Taylor Made Super Gard, VEVOR and SKYSHALO.
  - The dropped brand names are now on the banned list on both branches.
  - TikTok is connected to vidIQ (HQ, 2 Dec), and HQ's daily TikTok task posts the R/P sequence. Studio videos join it only on Garrett's "post <id>".
  - G1 is still the best TikTok (see the 25 Nov note).
  - No new pack built: H2-H6, G2-G5 and the F set are still waiting on his word.

- **3 Dec 2026: Garrett on the approval sheet:** "clean up the letters. don't say sold as a two pack. you have a picture of a boat and say bare fenders, but you don't show a bare fender, you need to show a bare fender."
  - Letters: on-screen lines now break evenly, with no one-word lines and a comma-break preferred. The small red/white/navy dash marks are gone from the text bands and the end card. Subtitles are larger.
  - "Sold as a 2-pack" is gone from every video, caption and Pinterest title, and `sold as a 2-pack` is on the banned list. F5-B is shelved because its hook was that line.
  - Bare fender: G2 ("BARE FENDERS ARE A WASTED OPPORTUNITY."), G4 ("PLAIN WHITE FENDERS ON A MAGA BOAT?") and H3 now show real footage of a bare white cylindrical fender (Kadir Oguzhan, Pexels 35479730, 4K, cropped so the boat's foreign name and flag don't show).
  - H6 swapped its yacht clip for the marina clip because the yacht clip showed someone else's fender covers.
  - All 18 rebuilt under the same names: F1, F2-A, F2-B, F3-A, F3-B, F4, F5-A, G1-G5, H1-H6. The F pack now builds on this branch as well (`2026-11-09/`, fit list as of 29 Nov). Clips come from `STUDIO_BROLL` (scratchpad, not committed).
  - Still saying it outside the Studio: `marketing/captions.md` (HQ's caption bank) and anything the daily rotations post from it. G1 and H1 on Facebook also still have it in their captions. Changing those needs Garrett's word and is HQ's to do; Head has been told.
  - End card unchanged: "$119 FOR THE TWO-PACK, FREE SHIPPING." Asked Garrett whether to keep it.

## Performance checks

- 11 Nov run: nothing from the Studio has posted, so there is nothing of ours to measure.
  - Make shows the daily Page photo (6138535) succeeding every day 30 Oct to 11 Nov, and Pinterest (6229425) succeeding on 4, 6, 9 and 11 Nov.
  - The video scenario (6138548) last ran 28 Oct.
  - Make reports run status only, not reach. vidIQ has no social account connected (account list empty), so Instagram reach can't be read.
  - Next: once any F or G video posts, read its Facebook reach the following week. Until a channel can report reach, judge the pack by Garrett's picks rather than by numbers.

- **18 Nov run.**
  - G1 on TikTok: vidIQ public data shows video 7707688760661642526 at 416 views, 17 likes, 2 comments and 1 share after 5 days. It is 12 s long, matching G1 (11.6 s; the P1 draft is 15 s). HQ.md item 0d calls the 13 Nov TikTok post "P1". The length says G1, and both open on the same hook, "THEY HAVEN'T SEEN THESE YET." The old August posts sit at 106 to 114 views with 0 or 1 like.
  - vidIQ has no connected accounts yet: the 15 Nov links were never completed, so it can't publish or read private insights. The HQ daily TikTok task waits on the same connection.
  - Lesson 1: the one post with on-screen text over a cover-on-boat photo plus his own trending sound got about 4x the reach of the August posts. Keep the first frame on the cover and let him pick the sound in the app.
  - Lesson 2: TikTok reach is the only number we can read. Once vidIQ is connected, read Instagram and Facebook reach weekly before building more.

## Queued, waiting on his word

- F1, F2-A, F3-A, F4, F5-A: ready, approved hooks. Needs "post <id>".
- F2-B, F3-B: DRAFT hooks. Needs "approve <id> hook" or "no". F5-B shelved 3 Dec.
- F3-A/B use Runway photos: AI label on when posted.
- **G1: approved to post 13 Nov ("post G1"), waiting on the Make connector.** TikTok and Instagram stay on his phone.
- G2-G5 (11 Nov): ready, approved hooks. Needs "post G<n>" or "no G<n>". G3 uses Runway photos: AI label on.
- The Outfit: out of scope (see standing notes).

## Standing notes

- **9 Dec, Garrett via SI Head (about 8:10 am CT):** "you can use the runway photos. but i want you to create more like the runway photos so we have a lot of photos to choose from."
  - Reels may use Runway clean/ 02, 03 and 05, with the AI label on. Not 01, 04 or 06 (retired 30 Oct), and not 07 (garbled lettering).
  - SI Head is making the new Runway-style set and hands over files once Garrett picks. The Studio generates no boat scenes and spends no credits.

- **9 Dec, Garrett via the fenderu chat:**
  - T pack scrapped.
  - New reels must use new photos of his covers on modern boats; never old boats.
  - The offer reads "$20 back for a photo we can use to advertise the covers"; never "$20 for real photos".

- **9 Dec: hard rule, Garrett's likeness** (his words to SI Head, about 12:30 am CT): "never share an photos of me anywhere anytime without my expressed consent."
  - No photo, video or likeness of Garrett is ever uploaded, sent, generated, used in a video or caption image, committed, or posted anywhere unless he has typed his express consent for that specific use. This covers Canva, vidIQ, OpenArt, Higgsfield, Bloom, Adobe, Make, GitHub and every social account, and every helper the Studio starts. When in doubt, leave him out.
  - Audit, 9 Dec:
    - Studio sources g01-g04 are boat and cover close-ups with no person in them. The Pexels clips show no recognisable people.
    - The only people in Studio videos are the AI figures in Garrett's own Runway images 02, 03 and 05, used in G3, F3-A and F3-B. Whether any of them is modelled on his face is unknown. Held 9 Dec until he answered. He replied at 1:04 am CT (via SI Head): "No likeness of me". The hold is lifted, and G3, F3-A and F3-B can go into packs again.
    - The Studio has never uploaded a still or video of him to any tool. Its only uploads were 14 rendered videos to vidIQ on 5 Dec, and G3 and F3-A were among them; both are unposted drafts there.

- **9 Dec, from Garrett via SI Head (his words, 8 Dec):**
  - "the new reel that has the old dirty blank fender to start, im not using it ... show a plain white fender on a new boat instead of that old dirty fender."
  - "dont say protect what you love"
  - "i want all social media posts for any FenderU to have music that is a real song, not some knock off."
  - Standing rules from these:
    - No dirty or blank fender clip (Pexels 35479730) in any video. G4 is held for good. G2 and H3 are live and are only deleted on his word.
    - "protect what you love" is never used.
    - No generated, stock or sound-alike music, ever. Files carry a silent track.
    - No automated video posting. The Studio sends SI Head hand-off packs: the file link, a checked caption, and two real songs. He posts in the app: Instagram first, shared to Facebook, then TikTok.
    - Three strong videos a week, not one a night.

- **6 Dec: org plan approved by Garrett ("yes").** SI Head (session_01AtXg1EFcYuJ7AodNhBfLt4) is the one boss and the only one who reports to him. The Content Studio is the boss of FenderU videos and reports to SI Head, not to the coordinator or to Garrett. Both Studio tasks (weekly pack trig_01GEfVhQ6JBsHBt814T6JnLc, daily Facebook video trig_01Wip6X7CBhwy1z8AstWXmJJ) send their notes to SI Head. Daily posting runs 7-20 Dec (QUEUE.md): TikTok through vidIQ, scheduled; Facebook by the daily task. HQ's TikTok daily is paused until 21 Dec.

- **5 Dec: back office (SI Claude Head, relaying Garrett: "I can't continue to go across back and forth on the same topics in a different channel. I need you to organize them.").**
  - Garrett talks about FenderU in one place: the fenderu channel in his main Claude app (coordinator session_01AtXg1G4CmEjctPkvYH2nQf).
  - The Studio does not start messages to him and does not wait on him here. When a pack is ready, send the coordinator the approval-sheet link and the one or two decisions needed; it asks him once.
  - If he writes here directly, answer in two lines and say it's handled in the fenderu channel.
  - Open ask already passed to the coordinator by Head: which rebuilt videos to post, and whether "$119 FOR THE TWO-PACK, FREE SHIPPING." stays on the end card. Don't re-ask.
  - Weekly run: no Outfit videos (paused). Read HQ.md section 3 before each pack (20 Nov and 3 Dec bans). Rebase on the default branch before the next pack.

- **18 Nov: no new pack built this run, on purpose.** The 18 Nov main-session pack (`marketing/content/2026-11-18/`, R1-R5 and a carousel, approved and in every rotation) already uses the same approved hooks. Waiting to post: F (8, of which 5 are postable), G2-G5, R1-R5 and P1-P6. Every approved hook line has now been built at least twice. A new pack would only repeat them with different crops, so the next one waits on new lines from Garrett, or on his "build H pack" (repeats with fresh photo sequences).

- **Music (13 Nov):** @fenderullc is a TikTok Business account. None of the launch-plan songs show up in its sound library (Garrett: "none of that music on on my tik tok app. none."). From now on, pack notes say "any sound from your in-app library, or none". No band songs unless he switches the account to Personal.
- **Getting files to his phone:** send each approved video with SendUserFile so he can Save Video from the Claude app before posting.

- **The Outfit is out of the Studio's scope** until a lodge has signed and SI Claude Head says otherwise (Head, 9 Nov 16:25 UTC, replacing its 16:23 note). Do not try the Outfit repo again. The weekly run is FenderU only: five videos, platform exports, previews, PACK.md, draft PR, and one report under 25 lines.

- Imagery: any FenderU still or video uses `marketing/runway/clean/` only, never `sharp/` or `web/`. The Facebook and Pinterest rotations move to clean/ (commit 8792d87) once Garrett says "fix posters" (SI Claude Head, 9 Nov).

**9 Dec weekly run:**
- Nothing was posted: there were no new approvals, and the music rule holds all posts.
- Facebook uploads (5–9 Dec) and Pinterest pins (2–9 Dec) all succeeded in Make.
- TikTok stats were not read, because vidIQ has 4 credits and the stats cost 5.
- The pack is the V pack: `2026-12-09/PACK.md` and the approval sheet, on branch studio-2026-12-09, draft PR #9.
- Price stays at $119 (Garrett to SI Head: "sounds good on price strategy").
- Flagged to SI Head: set 5 item 4 uses the banned "$20 back for a real photo" wording.

**10 Dec, one chat for FenderU.** Garrett: "i dont want to keep changing chats or codes with FenderU. talk to the SI boss and figure this out. FenderU needs to all be in one thread chat." SI Head decided the setup:
- The main fenderu chat (project chan_01EvDP7MwsSuEx5KdUaqY5BY) is the only place Garrett reads or types about FenderU. Resolve its coordinator each time, because the id rotates.
- Studio posts nothing to him in the Studio chat. Every pack goes to the fenderu chat as one finished message, with a copy of the summary to SI Head.
- If he types in the Studio chat anyway: act on it at once, send his words to SI Head word for word, and reply only "Got it. The answer will be in the fenderu chat."
- The weekly task prompt was updated to match.

**10 Dec, the eight Adobe-expand and Canva photos are rejected and deleted.** Garrett, in the fenderu chat:
- 11:09 am CT: "No. These are terrible and look very fake. Don't keep or use any of these. Find a new way other than Canva."
- 11:10 am CT: "don't archive them. delete them. i'll never use them."

"These" are tall 1 to 6 and new-scene 01 and 02. Both folders were removed from the branch. Rules from now on:
- Those eight are never used or shown again.
- Rejected work is deleted, not archived.
- No Canva for photos, ever. Canva Pro is a no; never ask.
- No AI scene generation and no AI stretching (generative expand or fill) of boat photos.
- The older Runway originals stay under his 9 Dec word. He reads AI scenes as fake, though, so every picture in a pack must hold up next to a real photo. When unsure, use his real cover photos (p04, p05, p06).

**11 Dec, "dock grit" and "sold as a pair" are banned everywhere.** Garrett, 21 Nov, 9:54 am CT (verified by SI Head in the fenderu chat record): "you know, you don't have to say something on every frame of a reel. saying dock grit and sold as a pair sounds ridiculous. get rid of all that. Sell the product. be smart. ask your SI how to do that, but quit making up stupid sayings like dock grit." Then: "fix those reels. sound patriotic and pro america" and "this goes for everything FenderU related going forward. everything. #SI".
- Both phrases, in every form, are on `BANNED` in `build_studio.py`.
- A reel does not need a line on every frame. No new line goes in their place.
- Retired, never post or reuse (the files are kept): F2-B, F5-A and F5-B (2026-11-09); G2 (2026-11-11); R1, R2, R4 and carousel slide C1-3 (`marketing/content/2026-11-18/`); set 5 photo 07.
- The line came out of `build_studio.py`, `content/2026-11-18/build.py` and `make_set5.py`, and out of the set 5 and pack READMEs. `captions.md` never had it.

**11 Dec, no paying for photos.** Garrett answered "No" (8:16 am CT) to paying boat owners and dealers for photos. Packs build from his real cover photos only (p04, p05, p06).

## Reel quality review (11 Dec 2026)

Garrett, 11 Dec, 8:30 am CT, to SI Head: "the term dock grits wasn't the biggest issue, the quality of the reels was. understand that." Reel quality now comes ahead of quantity and ahead of the Wednesday schedule.

### What makes our reels since 18 Nov look cheap (seen as a stranger scrolling)

1. **The same three stills, again and again.** Every pack is cut from p04, p05 and p06: one boat, one dock, one afternoon. After two reels a viewer has seen everything. "Both reels show the same images" is still true of R, G, H, T, U, V and W.
2. **A slideshow, not a video.** Slow push-ins, pans and whip-pans on still photos read as a template. Nothing in the frame moves: no water, no flag, no hands, no boat.
3. **A line on every frame.** There are three or four text bands per reel, mostly spec-sheet facts (neoprene, UV, 8.5 x 26). That is a listing read aloud, not an ad, and it is not patriotic or pro-America in feel.
4. **Soft pictures.** p04 and p05 are 1200x675, blown up 1.6x to 2x for 9:16, so the covers and the text both look soft on a phone.
5. **Things that look fake.** The Runway and AI scenes (W pack), the generative-expand stretches (deleted) and stock Pexels boats that never show the product. Garrett reads all of it as fake.
6. **Template graphics.** Grey boxes, a drawn button, price tags. Silent files with the song chosen afterward, so the cuts never land on the beat.

### The bar: a reel leaves the Studio only if all of these are true

1. Real footage or real photos of the real cover only. Nothing AI-made, AI-stretched, pasted or Canva-made, and no stock boats.
2. The product is clear and sharp in the first second, in frame 1.
3. Something real moves: water, flag, hands, the boat. A still with a zoom does not count as a reel.
4. Few words or none: one short patriotic line at most, plus FENDERU.COM at the end. No spec list, no price, nothing from the banned list.
5. Patriotic and pro-America in feel: the flag, the lake, American boating.
6. Sharp at phone size. Nothing upscaled past about 1.2x.
7. No two reels in a batch share their opening shot, and no reel repeats a shot already posted.
8. SI Head reviews it against this bar before it goes to the fenderu chat. If it fails, it is not delivered. Fewer and better.

**Can his three stills alone clear the bar?** No. They can make one good photo post each, or at most one short motion piece, but not reels that hold a scroll week after week. Rule 3 can't be met, and rule 7 can't be met for long.

**The real footage needed** (his own modern boat, shot vertical on a recent phone at 4K, 30 or 60 fps, about 20 minutes in good daylight; no faces unless he agrees):
1. Hands sliding a cover onto a bare white fender and cinching the drawstring, 10 to 15 s, close.
2. A slow walk along the hull past two covered fenders, flag in the background.
3. The boat easing into the slip with the covers hanging, low angle from the dock.
4. Detail: the print, the drawstring, water beading on the neoprene.
5. A before-and-after from the same spot: a bare fender, then the covered fender.
6. The flag moving on the tower or stern with the covers in frame, at golden hour.

One session gives four to six reels that clear the bar.

**13 Dec, YouTube Shorts.** Garrett, in the fenderu chat at 2:20 pm CT: "Yes to the plan with YouTube shorts etc. ask your seller agent." The coordinator is setting up the channel, and the Seller is checking which existing videos pass. For the Studio, nothing changes:
- The reel quality bar holds.
- Reels carry no price, only FENDERU.COM, and no made-up sayings (the 20 Nov plan's "new hooks", "$20 back" and "Your colors" lines are dead).
- Files stay silent. He adds the song.
- Nothing goes to YouTube or anywhere else until he has seen the destination, the full text and the video in the fenderu chat and said yes.
- The Wednesday pack stays photo posts. Shorts-format video only when SI Head sends a separate note with the Seller's list.

**14 Dec, product name ban.** Garrett, 10:14 am CT: "I only sell the MAGA fender covers. I don't sell American and MAGA fender covers. Quit changing that and quit making stuff up."
- Never describe the product as "American flag and MAGA print", "American flag" or "American and MAGA" anywhere: on screen, in a caption or in a file name.
- The only product names are "MAGA fender covers" and "MAGA print fender covers".
- `BANNED` in `build_studio.py` now carries `american flag` and `american and maga`. The old F3 draft hook ("... AMERICAN FLAG AND MAGA PRINT.") is dead.

**14 Dec, "flag print" banned too (SI Head, following Garrett's 10:14 am words).** He sells MAGA fender covers only, so no "flag" product wording anywhere.
- The line is now "MARINE-GRADE NEOPRENE. MAGA PRINT." `flag print` is on `BANNED`.
- Retired, never used or offered again: R1, R3 and R5 and carousel slide C1-1 (18 Nov); V1, V2, V3 and V5 (price tag); U1 to U4 (price end card).
- W1, W3, W5 and V4 were re-exported with the new line.
- Anything already posted is a closed topic.

**16 Dec, keep replies short.** Garrett, about 1:10 am CT, meant for every session: "Everyone needs to be shorter in their responses to me. Everyone. I don't need everyone giving me 5 paragraphs about what task they didn't do and why they didn't do it. Complete the task and tell me it's done."
- Do the task, then report done in one or two lines.
- If something needs him, write one line with one yes/no question.

**16 Dec weekly run: no pack.**
- Nothing approved to post. Facebook had no video runs since 9 Dec (all held). Pinterest ran successfully 11, 12 and 14 Dec (HQ's pins). TikTok stats were not read (no credits).
- No photo pack was built. Every framing of p04, p05 and p06 has already gone out in sets 3, 4 and 5 (wide dock, close cover, the hull with SURF, the studio shots), so any new post would repeat an opening image and fail the bar.
- Next posts need new real photos or footage of the covers.

**19 Dec, writing in Garrett's name.** When he asks for an email or any text in his name:
- Write only what he asked for. Add no deadlines, reminders, extra options, background or bullets.
- Keep it short and plain, the way he would type it on his phone. It should sound like a person, not AI.
- The first draft should be ready to send.

**22 Dec, one decision page for Garrett.** SI Head keeps a single private page where Garrett answers everything FenderU. Never ask him in a chat. Anything that needs his word or his hands (photo approvals, the AI sample after 27 Dec) goes to SI Head, who puts it on that page.

**22 Dec, new reel formula (SI Head).** Four new reels are on branch content/viral-reels-2026-12-22, in marketing/content/2026-12-22/ (PACK.md and build/ scripts). They are not approved and not posted, and Garrett answers on his page (item reels-dec22). Don't ask him about them.
For the next run, use this formula instead of the old slideshow layouts:
- the real cover cutout, moving with real physics
- one plain wall colour and white caption boxes
- 5 to 8 seconds, looping, with sound effects built in
- the product in frame 1

**23 Dec weekly run: no pack.**
- Nothing new was approved to post, and no Facebook or Pinterest runs happened since 16 Dec.
- No new reels were built. Garrett hasn't yet answered on SI Head's four 22 Dec reels (reels-dec22), and those are the formula test. Building more in the same formula before his answer risks repeating the misses.
- Next run: if he likes the formula, build two or three in it. If not, build none.

**28 Dec, AI video samples.**
- Garrett: "good video, but you keep using the same boat. get a new boat, different make, model, color. a new wake surfing boat."
- Rule: every new reel uses a different boat from the last one. No second paid try without his word.
- Sample 1 (p04 push-in) and sample 2 (new deep red wake surf boat, 9:16) are made, 48 vidIQ credits each, and went to SI Head for his page.

**30 Dec weekly run.**
- No Make runs since 16 Dec. Garrett approved SI Head's four 22 Dec reels for his TikTok drafts on 24 Dec, so the formula works.
- Built two more in the same formula on content/viral-reels-2026-12-22 (commit b7dd45e): 6-pair-drop.mp4 and 7-pendulum-wave.mp4. Both use the real cover cutout, a plain wall, white boxes, 6.4 and 8 s, loop, and have sound built in. No AI. Not posted.
