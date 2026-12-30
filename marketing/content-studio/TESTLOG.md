# TikTok test log (Content Studio)

Garrett, 9 Dec: "get new reels with new photos ... concentrate on tik tok. keep things to 8-10 seconds or less with the best hook. test different things to get better. sell the fender covers."

**Method.** One variable per reel: the hook (the angle). Every reel in a round has the same structure, length (9.6 s), cover photos and end card, so a difference in results points at the hook. After each round, drop the weakest angle and try a new one.

**Hook score.** This uses the five rules of the hook scorer in the ig-reel skill Garrett installed (length, specificity, stakes, front-loading, address; overall = 0.6 x mean + 0.4 x weakest). The permission check here would not let me run the downloaded script, or a copy of its rules, so I scored each hook by hand against the rules in its source. The skill's own notes say the score catches weak hooks but does not predict which decent hook will travel; the retention numbers decide.

**Not covered here.** The viral-research skill needs Garrett's own Chrome, so I skipped it. The "bare vs covered" angle waits for a free shot of a plain white fender on a newer boat; none was available at $0.

| Reel | Hook (on screen at frame 1) | Score | Angle tested | Shown to him | Posted | Views | Watch-through | Likes | TikTok visits (orders db) |
|---|---|---|---|---|---|---|---|---|---|
| T1 | FIRST 20 CUSTOMERS: $20 BACK FOR A REAL PHOTO. | 66 OK (weakest: address 35) | offer | | | | | | |
| T2 | $119 FOR THE TWO-PACK, FREE SHIPPING. | 63 OK (address 35) | price first | | | | | | |
| T3 | MAKE AMERICA GREAT AGAIN. | 55 OK (stakes 20) | patriotic pride | | | | | | |
| T4 | FITS STANDARD 8.5" x 26" CYLINDRICAL FENDERS. | 51 OK (stakes 20) | fits your fenders | | | | | | |
| T5 | BOAT DADS ARE HARD TO BUY FOR. | 30 WEAK (specificity 15) | gift | | | | | | |

Files: `2026-12-09/tiktok/T*/T*.mp4` (no music, silent AAC track), plus a 5-frame strip and the first frame for each. Builder: `build_t.py`. Scenes are free Pexels clips: 17717607 (Melody Manzano), 15459464 (Connor Scott McManus) and 36482340 (Andrea Mera Aguilar). The covers come only from p04, p05 and p06, cropped and scaled, never redrawn. Cost: $0.

## Round 2 (built 9 Dec; held until SI Head asks for it)

Changes for every reel, applied to all so they don't count as a test:
- The cover is in every frame; there is no stock-only shot.
- Every shot fills the frame; no blurred bars.
- Every still has a push-in or pan, with a cut every 1.2 to 2.2 s.
- The last shot puts the price and site over the cover.

Files: `2026-12-09/tiktok-r2/U*/U*.mp4`. Builder: `build_u.py`. Scores were again worked out by hand against the skill's rules. I left out "Bare fenders are a wasted opportunity." because Garrett said that line needs a clean bare fender on screen, and there's no free shot of one.

| Reel | Hook (frame 1) | Score | Variable tested | Length | Shown | Posted | Views | Watch-through | Likes | TikTok visits |
|---|---|---|---|---|---|---|---|---|---|---|
| U1 | SLIPS ON IN SECONDS, NO TOOLS. | 58 OK (spoken with the price line) | easy install | 9.4 s | | | | | | |
| U2 | IF IT DOESN'T FIT, HE'LL TAKE THE RETURN. | 44 WEAK | risk-free | 9.4 s | | | | | | |
| U3 | AMERICAN-OWNED AND OPERATED. | 62 OK (with the price line) | made by Americans | 9.4 s | | | | | | |
| U4 | MAGA FENDER COVERS | 63 OK (with the price line) | product + price, short | 6.4 s | | | | | | |
| U5 | FIRST 20 CUSTOMERS: $20 BACK FOR A REAL PHOTO. | 66 OK | length only (same hook as T1 at 9.6 s) | 6.4 s | | | | | | |

## Round 3: V pack, new formats (built 9 Dec from RESEARCH-2026-12-09.md)

Shared by all five: 8.0 s, the cover in every frame, whip-pan cuts, a push-in or pan on every shot, and the price tag on the last beat. No music. The variable this round is the format.

| Reel | Format | Hook (frame 1) | Research basis | Shown | Posted | Views | Watch-through | Likes | TikTok visits |
|---|---|---|---|---|---|---|---|---|---|
| V1 | price-tag pop | $119 FOR THE TWO-PACK, FREE SHIPPING. | price/deal opening, 1.47x sales per view | | | | | | |
| V2 | rapid fit check (six brand names, 0.6 s each) | FITS STANDARD 8.5" x 26" CYLINDRICAL FENDERS. | bold claim, 1.24x | | | | | | |
| V3 | detail showcase (push into the print) | MARINE-GRADE NEOPRENE, FLAG PRINT. | product showcase, top views | | | | | | |
| V4 | deal opener | $20 BACK (for a real photo, first 20 customers) | deal opening | | | | | | |
| V5 | gift + price tag inside 3 s | BOAT DADS ARE HARD TO BUY FOR. | December gift intent | | | | | | |

## 9 Dec, Garrett (through the fenderu chat)

- T1-T5 are scrapped: "not good". They won't be posted.
- V1-V5 are ok, but not the direction going forward.
- Future reels use new photos of his covers on modern boats; never old boats again.
- Photo offer wording: never "$20 for real photos". The offer is $20 back for a photo he can use to advertise the covers. V4 and U5 were rebuilt with "$20 BACK" and "SEND A PHOTO WE CAN USE TO ADVERTISE THE COVERS." The old wording is on the banned list.
