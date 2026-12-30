# Reels, 22 Dec 2026

Not posted. Garrett approved all four for his TikTok drafts on 24 Dec. All four are 1080x1920 with sound effects built in, so a song is optional.

| File | Format it copies (views seen 22 Dec via vidIQ) | Caption |
|---|---|---|
| 1-how-fast.mp4 | Install in one shot: @swellwakesurf, TikTok, 1.9M | How fast do MAGA fender covers go on? That fast. No tools. FenderU.com #maga #boatlife #boating #boataccessories #lakelife |
| 2-gift.mp4 | "The perfect gift doesn't exi-" plus "comment if you want one": @rollingpatriot, Instagram, 2.6M | Comment MAGA if you want these on your boat. FenderU.com #maga #boatlife #boatowner #boating #lakelife |
| 3-cradle.mp4 | Seamless loop; the 1.4M view @eliminatorboats reel is a looped single shot | Bet you watched it twice. MAGA fender covers at FenderU.com #maga #boatlife #satisfying #boating #lakelife |
| 4-countdown.mp4 | Countdown to Memorial Day weekend: @itsjoeslife, Instagram, 568K | 156 days. Who else is counting? FenderU.com #maga #boatlife #memorialdayweekend #boating #lakelife |
| 5-red-boat.mp4 | Slow push-in on a new boat (deep red wake surf boat, AI from his real covers), FENDERU.COM end card with the site logo | Slips on in seconds, no tools. MAGA fender covers at FenderU.com #maga #boatlife #boating #boataccessories #lakelife |
| 6-pair-drop.mp4 | Two real covers drop in on their ropes, bounce, settle side by side, lift out (loops), blue-grey wall; covers never overlap | MAGA fender covers. Slips on in seconds, no tools. FenderU.com #maga #boatlife #boating #boataccessories #lakelife |
| 7-pendulum-wave.mp4 | Pendulum wave: two real covers, large in frame, swing out of step and line up again at 8 s (exact loop), sand wall; covers never overlap | Fits 8.5 inch round fenders, 26-27 inches long. MAGA fender covers at FenderU.com #maga #boatlife #satisfying #boating #lakelife |

- Reel 4 is dated for 24 Dec. Re-render for the day it posts: `python3 count.py YYYY-MM-DD` in `build/` (needs the TikTok Sans font saved as tt.ttf).
- Reel 4's movement is AI, made from the site photo img_p06. Turn on the AI label when posting.
- Reels 1 to 3 are animated from the real cover photos in `marketing/src/cutout`. The bare fender body in reel 1 is drawn.

- Reel 5 (added 28 Dec): an 8 s AI clip made in vidIQ from the real covers (img_p05, img_p06) on a new deep red wake surf boat, finished locally by `build/red.py`. It ends on the site logo (fenderu.com/img/p01.webp) and FENDERU.COM. The track is silent, so Garrett adds the song. Turn on TikTok's AI label. Not approved, not posted.
- Reels 6 and 7 (added 30 Dec, Content Studio): animated from the real cover cutout (cover-5) with `build/drop.py` and `build/pwave.py` over SI Head's lib.py (through `build/studio_lib.py`). Sound effects built in. No AI. Not approved, not posted.
