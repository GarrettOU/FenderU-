# FenderU content pack, 18 Nov 2026 (rebuilt 3 Dec 2026)

> **RETIRED 11 Dec 2026, never post or reuse (files kept):** ALL of R1 to R5 and carousel slides C1-1 and C1-3 (banned dock-grit line, or "American flag and MAGA print": Garrett 14 Dec, "I only sell the MAGA fender covers"). Garrett, 21 Nov: "saying dock grit and sold as a pair sounds ridiculous. get rid of all that." Banned everywhere in every form. A reel does not need a line on every frame.

Garrett, 18 Nov 2026: "go post to facebook, instagram and tik tok daily. also, make me
new content for MAGA Fender covers for FenderU.com. Make it look professional. Sell my
FenderU MAGA fender covers." Then "post the pack."

Garrett, 3 Dec 2026, reviewing videos in the Content Studio: "clean up the letters.
don't say sold as a two pack. you have a picture of a boat and say bare fenders, but
you don't show a bare fender, you need to show a bare fender." The whole pack was
rebuilt that day: no frame says "sold as a 2-pack" (the price card now reads
"$119 · FREE SHIPPING / FOR THE TWO-PACK"), the "Bare fenders" opener is gone until
there is a photo of a bare fender, and the product lines match the live site
(drawstrings at both ends, the six-brand fit list Garrett confirmed on 30 Nov).

Built in this folder: five vertical reels (1080 x 1920, 30 fps, H.264, silent AAC
track, 15 to 18 s each) and one five-slide carousel (1080 x 1350). Every photo is one
Garrett has approved (his site photos under `/media/southern/`, the three Runway
boat scenes he kept, in the clean 9 Nov versions, and the set-4 price card). Every
line on screen is copy he has already approved, the site's own product wording, or
his own words; nothing new was written.

Look: the photo whole and centred on a softened copy of itself, one line of white
Oswald on a dark band in the upper third (clear of the TikTok and Instagram UI),
the set-4 red-white-blue mark, a slow push-in on every shot, 0.45 s dissolves, and
the approved set-4 price card as the end card. Built by `build.py` in this folder
(ffmpeg zoompan + xfade; frames rendered at 2x in PIL).

## Reels

| # | File | Lines on screen, in order | Shots | Length |
|---|---|---|---|---|
| R1 | `reels/R1-fits-your-fenders.mp4` | Fits standard 8.5" x 26" cylindrical fenders. / Bass Pro Shops. Dock Edge. Seachoice. Taylor Made Super Gard. VEVOR. SKYSHALO. (the fenders it fits) / Drawstrings at both ends. Slips on in seconds, no tools. / Marine-grade neoprene. American flag and MAGA print. / [banned line removed 11 Dec] / price card | g04 detail, 02 detail, g01, 03 detail, 03 4:5 | 17.9 s |
| R2 | `reels/R2-show-your-patriotism.mp4` | Show your patriotism. / Marine-grade neoprene. / UV protected. Waterproof. Salt-resistant. / [banned line removed 11 Dec] / American flag and MAGA print. / price card | 05 4:5, 02 detail, g05 Tigé, g06 teal, g01 | 17.4 s |
| R3 | `reels/R3-make-america-great-again.mp4` | Make America Great Again. / Marine-grade neoprene, flag print. / American flag and MAGA print. / UV protected. Waterproof. Salt-resistant. / price card | 03 4:5, g03 wake surf, 02 4:5, g04 | 14.8 s |
| R4 | `reels/R4-keeps-dock-grit-off.mp4` | [banned line removed 11 Dec] / Marine-grade neoprene, American flag and MAGA print. / UV protected, waterproof, salt-resistant. / Fits standard 8.5" x 26" cylindrical fenders. / price card | g02 dock, 05 detail, g06, g07 story | 15.4 s |
| R5 | `reels/R5-they-havent-seen-these-yet.mp4` | They haven't seen these yet. / American flag and MAGA print. Marine-grade neoprene. / Fits standard 8.5" x 26" cylindrical fenders. / Drawstrings at both ends. Slips on in seconds, no tools. / American-owned and operated. / price card | g01, 02 4:5, g04, 05 4:5, g02 | 17.8 s |

The 18 Nov R4 (`R4-bare-fenders.mp4`, opener "Bare fenders are a wasted opportunity."
over covered fenders) was retired on 3 Dec and deleted from this folder. It comes back,
with that opener over an actual bare fender, once Garrett sends a bare-fender photo.

Frame grids for each are in `previews/`.

Where each line comes from: "Show your patriotism." and "Make America Great Again"
(approved 9 Oct; the "right down to the fenders" tail was banned 20 Nov, "Stop saying
right down to your fenders.", and came off R3 and the reel caption on 3 Dec); "They haven't seen these yet." (Garrett, 16 Oct,
and the P1 hook he posted himself on 13 Nov); the fit list, drawstrings, neoprene,
waterproof/salt/UV, price and American-owned lines are the live site's
product copy (`cfworker/worker.js` scrubCopy and `marketing/listings/LISTING-KIT.md`).

## Carousel (TikTok photo post and Instagram carousel)

`carousel/C1-1.jpg` to `C1-5.jpg`: 1 "Patriotic neoprene fender covers." (g01) /
2 "Waterproof, salt-resistant, UV protected." (05 detail) / 3 "[banned line removed 11 Dec]" (g02) / 4 "Fits standard 8.5" x 26" cylindrical fenders." with the six
brands (g04) / 5 the set-4 price card. Caption: the Photo caption below.

## Captions (approved bank, as scrubbed 3 Dec)

Reel caption (R3, R5):
> Make America Great Again.
> Marine-grade neoprene, flag print.
> $119 for the two-pack, shipping included.
> fenderu.com
> #maga #boatlife #lakelife #wakesurf #boating #americafirst #patriot

Photo caption (R1, R2, carousel):
> Show your patriotism.
> Marine-grade neoprene. UV protected, waterproof, salt-resistant. Fits standard 8.5" x 26" cylindrical fenders.
> $119 for the two-pack, shipping included.
> fenderu.com
> #boataccessories #boatlife #marina #neoprene #boatgear #boating #americafirst #patriot

Group-post caption (R4):
> MAGA fender covers — marine-grade neoprene.
> Fits standard 8.5" x 26" cylindrical fenders. $119 for the two-pack, shipping included.
> American-owned and operated.
> Questions welcome.
> fenderu.com

## Songs (picked in the app at posting time, from the 5 Nov research)

R1 Little Bitty Pretty One (Thurston Harris) · R2 Life Is a Highway (Rascal Flatts) ·
R3 Calling Me from Miami (Blake Shelton) · R4 Lose Yourself, instrumental (Eminem) ·
R5 Ain't Seen Nothin' Yet (BTO). Garrett's own 13 Nov post used "This Is America"
(Austin Carter) and did 390 views and 17 likes in five days, the account's best;
reusing it on R5 is a fair call too.

## Where it goes

- Instagram (@fenderu.kc, connector): R1 to R5 are in the daily sequence, one every
  other day, through the Reel steps in the Instagram daily task.
- TikTok (@fenderullc, vidIQ, connected 2 Dec): the daily task posts them without the
  song; R1 went live 2 Dec.
- Facebook Page: R1 to R5 are in the Saturday reel slot (Make scenario 6138548),
  served from `/media/fb/`.
- Pinterest: the carousel slides are five vertical pins.

## Hooks that still need his yes (not built)

"THE BOAT ACCESSORY NOBODY AT THE DOCK HAS YET." / "MOST BOATERS HAVE NEVER SEEN A
FENDER COVER." / "PLAIN WHITE FENDERS ON A MAGA BOAT?" (P5, built 5 Nov) / "BOAT DADS
ARE HARD TO BUY FOR." (P6, built 5 Nov; the gift angle for December).
