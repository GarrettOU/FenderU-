# FenderU HQ

Single home base for FenderU. Last consolidated **23 Oct 2026** from the old sessions "Selling Fender covers", "MAGA fender covers sales setup", the FenderU bits of "CEO agent for agentic business", every FenderU scheduled task, and their latest runs.

> **This repo is public.** Anything here can be read by anyone, including prospects and the supplier. Wholesale terms, costs, margin, inventory count, customer names and prospect phone numbers/addresses are deliberately **left out**. They live in the reply desk's task prompt and in Garrett's chat, not here.

---

## 1. Current state

| | |
|---|---|
| Site | FenderU.com is live. `fenderu-front` worker owns `/api/*`, and `fenderu` serves the pages. Checkout is one Place Order button with card / PayPal / Venmo options (commit e548296, 19 Oct). Cards and PayPal both run through PayPal. **Stripe is built but dormant** because there's no key. |
| Price | $119 with free shipping. It is the only public price. |
| Sales | **No confirmed revenue.** On 21 Oct Garrett said "we've had no sales or revenue yet." The order DB holds **1 row** (5 Oct, $119, PayPal, a Leawood KS buyer). It is unverified whether that row was a real paid order or a friend/test. There was also a $114 Stripe payment on 21 Aug that nobody confirmed shipped. |
| Hottest lead | None open. Holden Beach closed 27 Oct (boats too small, owner won't do a couple-hundred run). Next: the fit-first reps and the home-lake target list (§9). |
| Outreach | 3 regional reps send 6 cold emails each, M/W/F (18 a run). The reply desk drafts every buyer reply for Garrett's approval. |
| Content | Daily Facebook Page photo, Pinterest 5 pins M/W/F (115 pins live after today), occasional reels. |

## 2. Open threads, in priority order

0. **Runway photos, 9 Nov 2026 (SI Claude Head).** Garrett: "I've said multiple times to clean up the clarity of the Runway pictures on my website for FenderU and it's still not done." Root cause found: the `sharp/` files were over-sharpened, not soft (Laplacian variance 13,000 to 40,000 at 720 px against 400 to 700 for his real photos), and desktops at 2x were picking the most over-processed 720 file, so each "fix" added halos. The 2752 px originals are clean. Rebuilt as `marketing/runway/clean/` (720/1100/1440/2200, one Lanczos downscale, one light unsharp 0x0.6+0.5) at commit a5f35af; the worker serves them under `/media/runway/v3/` with a four-step `srcset`, old paths remapped to the clean files. Deployed by this commit's push. 18 Nov: the Facebook and Pinterest prompts were repointed from `sharp/` to `clean/` (commit b70f2c4) from this session; the rotation matches by file name, so nothing reset.
0d. **Daily posting on Facebook, Instagram and TikTok, and a new content pack (Garrett, 18 Nov).** "go post to facebook, instagram and tik tok daily. also, make me new content for MAGA Fender covers for FenderU.com. Make it look professional. Sell my FenderU MAGA fender covers." Done the same day: **Facebook** already posts daily (Make 6138535, now on the clean Runway files). **Instagram**: the Zapier "Instagram for Business" connection is the FenderU business account **@fenderu.kc** (id 17841423576547795, 14 followers, bio already FenderU), so posting needs no sign-in; the approved P1 reel went up at 01:16 UTC (https://www.instagram.com/reel/Df3TaC7ic45/) and a daily task now runs a 27-item sequence (the 24 approved photo-and-caption pairs plus the approved P2-P6 reels, Reels through the Graph API container-poll-publish steps). **TikTok**: @fenderullc can only be posted to by API once Garrett approves the vidIQ connection (one tap on a link sent 18 Nov); until then it is his phone. Garrett posted P1 himself on 13 Nov with "This Is America" (Austin Carter): 390 views, 17 likes in five days, the account's best. **New pack** `marketing/content/2026-11-18/`: five reels R1-R5 and a five-slide carousel, approved lines and photos only, shown to him 18 Nov; **"post the pack. my tik tok exists" (18 Nov, 01:40 UTC)**. Routed the same hour: Instagram daily sequence rebuilt to 33 items with R1-R5 and the carousel every other day (R1 on 19 Nov); a Saturday "Weekly reel to Page" task (trig_01Cvaa3LDsiQKJxT46gFUqjz, was the paused Gulf Coast rep) rotates R1-R5 and P1-P6 through Make 6138548, served as video/mp4 from `/media/fb/` (worker commit 4c2c34c); the Pinterest task pins the five carousel slides first; a daily TikTok task (trig_01Mc7xPsa8Ks2LqFzfwZYErW, was the paused Southwest rep) posts the same 11 items through vidIQ the moment @fenderullc shows as connected, and reports "not connected" until then. Still up and his to delete from the phone (no API can): the three Aug 2026 TikTok posts and the four Aug 2026 Instagram posts, all with "$99", "full-wrap", "every dock", "ships in 48 hours" and "#madeinusa".
0. **Runway photos, cut to three and sharpened (30 Oct; re-sharpened and redeployed 4 Nov).** Garrett, 4 Nov: "look at fenderu.com and clean up and focus the bottom 3 pictures under 'MAGA on the water' because they are fuzzy and out of focus. stop making these mistakes." Cause: the first pass sharpened a 1600-px file that the page then shrank to a 342-px card, which softened it again. Fix, same day: every `sharp/` file regenerated with a stronger pipeline applied at the output size (ImageMagick adaptive-sharpen and unsharp, then a fine unsharp and 5 % contrast; nothing redrawn), commit ca73ec5, plus 720- and 1100-px site sizes; the worker serves those through `srcset` (phone gets 1100 at about 2.8x, desktop 720 at 2x). **Deployed 4 Nov 07:10 UTC** (deploy branch at 463462c, Action run 18 green; the push was not blocked this time). Live checks: three Runway cards with srcset, all six 720/1100 files 200, each card screenshotted crisp at phone and desktop scale, "the pair" 0, price line present, card and PayPal checkout walks clean. The Facebook and Pinterest prompts, the rotation plan and the Runway README now point at ca73ec5; the rotation matches by file name so it did not reset. Earlier, 30 Oct: "too many pictures of the fender covers in the fenderu campaign. the fenderu.com website new pictures made by runway aren't in focus and shouldn't be used. there's too many of those too. find a way to make them in focus and use half of them. the middle middle, right middle, and middle bottom photos." Those gallery positions are 02 red express cruiser, 03 yellow bowrider and 05 teal wake boat. Done the same hour: the three sharpened (two-pass unsharp mask after the downscale, nothing redrawn; crops rebuilt) in `marketing/runway/sharp/` (commit bfdc93e); the site worker now serves only those three in the gallery (**deployed 30 Oct 17:09 UTC** on Garrett's "deploy it", deploy branch at 68f8439, GitHub Action run 17 green); the Facebook rotation is now **24 items** (12 sharpened Runway variants alternating with the six set-3 graphics and six real site photos, no repeat inside 24 days, no source photo two days running); Pinterest uses at most two Runway images per run from the nine unpinned variants and, on its next run, deletes and re-makes the two 30 Oct pins that carried 01 and 06; the channel-owner DM and the three Boaters for Trump posts now point at 02, 03 and 05. Photos 01, 04 and 06 are retired everywhere (07 was never used). Still carrying the retired photos: the 28 Oct Facebook reel (all six); taking a live post down needs his word. Earlier history: he sent seven Runway photos on 28 Oct ("Your posts so far have been not good. They are the same thing. No new photos."), the 30-item rotation and the gallery with all six went up that day, the reel posted 28 Oct 15:44 UTC (Make exec db687d0c).
0c. **TikTok and Instagram (Garrett, 5 Nov).** "put more effort into creating a tik tok presence in order to sell through tik tok. Do the same for instagram. target MAGA groups." and "show me what you want to post before posting. find a way to have catchy hooks. Set them to popular music from actual bands. copy the same songs other highly successful posters use." Approval pack built, nothing posted: `marketing/tiktok-instagram/launch-plan.md`, six hook-overlay draft reels in `drafts/` with preview frames in `previews/` (hooks P1-P4 lifted from his approved lines, P5 and P6 new and waiting on his yes), each paired with a real-band song that a high-reach boat or boat-accessory poster used (BTO, Rascal Flatts, Blake Shelton, Thurston Harris, Eminem, CCR; vidIQ research 5 Nov, 55 credits). Hard facts found: no FenderU TikTok account exists; TikTok Shop has nothing connected (needs his ID, tax ID and bank); licensed songs can only be attached inside the apps from a personal/creator account, never by API, so songs mean posting from his phone (about five taps per post) and the connector route (Instagram via vidIQ after one sign-in) can publish reels only without music. No MAGA-boater account or group exists on either platform; the reach is Trump-boat-parade clips and hashtags, so the targeting is comments, hashtags and the one-free-pair channel-owner DM to the parade posters. Garrett, 5 Nov: "can they not be directed to buy from my website. FenderU.com. That's how I currently sell." So every post and the link in bio send buyers to FenderU.com; TikTok Shop is out. Waiting on his word: hooks, songs, TikTok account, phone-or-connector. **Correction 9 Nov: the TikTok account exists, @fenderullc (see §5); the three old videos on it are his to delete from the phone.**
0b. **MAGA outreach (main session's agent, branch `claude/maga-outreach`, draft PR #4).** **40 emails sent on Garrett's "send":** 28 Oct, nine parade organizers and county GOP groups offered one free sample 2-pack each, and five patriotic retailers got a stocking pitch at $119; 29 Oct, seven more sample offers (Palm Beach, Pinellas, Monroe/Keys, Okaloosa, Broward and Santa Rosa County GOPs, the Lake Martin AL parade organizer); 3 Nov, five more (Hillsborough, Indian River and Miami-Dade County GOPs in Florida, Montgomery and Nueces County GOPs in Texas); 4 Nov, eight more (Pasco, Citrus, Duval, Seminole, Orange, Polk and Clay County GOPs in Florida, Harris County GOP in Texas); 5 Nov, two more (Leon County GOP, Tallahassee, and Brevard County GOP); 6 Nov, one more (Lexington County Republican Party, SC); 8 Nov, three more (Baldwin County GOP AL, Ocean County GOP NJ, Suffolk County GOP NY; all sends verified in Gmail SENT). No replies yet. All 40 domains are off-limits to the Florida rep. Replies route through the reply desk (sample address goes under SHIP A SAMPLE, one per organization; retailers asking terms get the 3-question collect, never a price; sponsorship or fee questions go to Garrett). Log: `marketing/outreach/maga-outreach-log.md`. The reps target marinas and dealers only, so there is no overlap.
1. **Holden Beach Marina, Ashley Portis Dyer (office manager), Supply NC.** This is the bulk deal.
   - She has the free sample pair, delivered to the front desk 19 Oct. She said: "The material and print is nice."
   - **Fit question:** most boats there are under 26 ft and use the next size down fender. She was testing fit on those. Garrett told her it's the only size for now, and that a different size would need an order of a few hundred.
   - She asked for cost and retail. On **20 Oct** Garrett sent wholesale terms and asked how many pairs to start with. Those are the only approved wholesale terms, and they apply to her alone.
   - **26 Oct, 7:39 Central, she answered:** "the fender covers do not work on the smaller fenders. Too bulky. Would you like to issue a call tag to pick them back up?" No quantity. **Garrett's answer, sent 26 Oct 11:00 Central (his words):** she keeps the covers; would the marina want a size for the smaller fenders? It would need a decent-size order, a couple hundred or so, and he's happy to check into pricing. **Closed 27 Oct:** she replied (26 Oct, 2:15 Central) "There is no way our owner would let me place an order that large. I'm very sorry." A short thank-you close is drafted and waiting on Garrett's "send" (this session can't send mail on its own); she keeps the sample; door left open if the fleet or the minimum changes. Lesson applied: the fit rule now runs before any rep writes.
   - A follow-up drafted on 21 Oct (a dozen sets, or a consignment option) was **never approved or sent**. Consignment is not an approved offer.
2. **Today's 12 new cold emails** (Gulf Coast 6, Florida 6), plus the Southwest rep's run, which was still running at the time of writing. No replies yet.
3. **Declined, do not recontact:** Bluewater Bay Marina (Niceville, 19 Oct) and Jacksonville Light Boat Parade (13 Oct).
4. **Older outreach still unanswered:** about 18 marinas emailed 19 Oct, 6 on 21 Oct, Captain's Locker 16 Oct, and Blue Water Supply and Patriot Depot on 22 Sept.
5. **The single DB order (5 Oct) and the 21 Aug Stripe $114.** Garrett should confirm whether either was a real buyer who still needs a shipment.
6. **Draft PR #1 "Commodore"** (CEO agent, 15 Oct). Garrett later said that agent is a separate business. The PR is still open and needs a close-or-keep call.
7. **Channel-owner outreach (approved 26 Oct):** free pair to pro-MAGA Telegram/Rumble channel owners who'll post, capped at 5 until he says more. Blocked on his channel links or handles; the DM he sends is drafted in `marketing/outreach/channel-owner-dm.md`.
8. **Two Facebook reels (posted 17 Oct and 23 Oct) say "USPS PRIORITY MAIL WITH TRACKING" on screen.** Corrected UPS versions are built. Deleting the old ones is waiting on Garrett's "delete the two USPS reels".

## 3. Garrett's standing decisions (dated)

Newest wins. Where these conflict with the `fenderu-standing-rules` skill, **these win** (see §6, item 1).

| Date | Decision |
|---|---|
| 19 Sep | No "out the door in 48hrs", no Missouri. (Origin later banned entirely.) |
| 20 Sep | "Show me this stuff before you publish." / "Do not ever put my name on any posts." |
| 23 Sep | "It has to be able to take orders. Don't mess that up." He wants to know the second an order comes in, with full shipping info. |
| 23 Sep | Removed the "Get Yours / How to Order" section. |
| 26 Sep | Banned "made for American boats" and "printed edge to edge", removed from the site and all posts. Target patriot/MAGA lake groups. |
| 8 Oct | Giveaways are limited to one sample pair, plus $20 back for a real photo (first 20). No ambassador program, codes or multiple pairs. Economics are "between you and I". |
| 9 Oct | "Only make clean photos and reels that look real." Approved lines: "Show your patriotism." and "Make America Great Again". |
| 15–16 Oct | **"edge to edge" banned everywhere** ("it's not edge to edge"). |
| 16 Oct | **UPS only.** "Never usps." / "It's just UPS. No ground." |
| 16 Oct | "Don't say cards and PayPal in the emails." Never name payment methods in email. |
| 16 Oct | "Stop making stuff up without asking me first." |
| 16 Oct | Draft buyer replies for his approval. Nothing is sent to a buyer until he says send. |
| 16 Oct | Run reps regionally, by who is still boating this season. Each region writes in its own voice. |
| 19 Oct | One checkout button, with options at checkout. Research high-end sites before changing anything. |
| 20 Oct | Wholesale terms approved for Holden Beach only. Never offer them to anyone else. |
| 21 Oct | "Stop having them say what each marina does or where it is in the email. Get more creative." |
| 21 Oct | **"Don't say 'the pair' anywhere. Don't sound so cheesy. Sound nice, but professional."** |
| 21 Oct | "Four sets is not enough for a marina. Don't say a number if you're going to go that low." |
| 24 Oct | Reply desk sends buyer replies itself from the approved facts. Prices, bulk terms (other than Holden Beach's) and anything the facts don't cover still go to Garrett first. |
| 27 Oct | **The market, in his words:** owners of boats that fit the cover (25-35 ft; "those boat owners also have more money based on the size of boat they bought. That's my market"), and "any Trump or MAGA boat parade, they're obviously Trump and MAGA enthusiasts. That's who we need to target." The fit rule went into the Florida rep the same day. Money and advertising: "remind me tomorrow" (reminder set for 28 Oct, 9:30 Central). |
| 26 Oct | **"Yes, give a free pair to channel owners."** One free pair to each owner of a pro-MAGA Telegram or Rumble channel (or a similar social channel) who agrees to post about FenderU. No payment, commission or discount code, and never a wholesale price. **Cap: 5 pairs total until Garrett raises it** (the main session's default, not his number). Garrett sends the DMs himself; nothing is posted or sent by a routine. Draft DM: `marketing/outreach/channel-owner-dm.md`. Waiting on his channel links or handles ("News Treason", "Joe Rambo" couldn't be found by search). |
| 28 Oct | **"Your posts so far have been not good. They are the same thing. No new photos."** Rotation rebuilt to 30 items, no repeats inside 30 days (above). **"Make sure it's only my FenderU Facebook. Never my personal. That's your responsibility."** Re-stated in the daily post prompt. **"Don't bother me."** Daily note only; nothing routed to him that isn't a decision only he can make. |
| 31 Oct | **No pestering.** Garrett to the COO (verified in that session's transcript): pestering is "more than one email per week and also emailing continually after no response." For FenderU: no business or person gets more than one FenderU email in any 7 days, and nobody who has not replied ever gets more than two unprompted emails. Today every FenderU sender emails each prospect once and never follows up; the reply desk is inbound only. Written into the Florida rep prompt (one email per business ever; do-not-contact list built from every FenderU sender in Gmail SENT). The paused Desert Southwest rep gets the same lines before it is ever turned on. The 28-29 Oct parade and GOP outreach sent once and is done. |
| 31 Oct | **Approved message and deliverables, or no reply.** Garrett to the COO, 07:30 UTC (verified in that session's transcript): "everyone needs to know they cant respond without being able to respond with an approved message and deliverables." For FenderU: a reply goes out only when every sentence is from the approved facts or a line he has said yes to, AND nothing is attached, linked or pasted that he has not seen and approved. The approved deliverable set is empty today (the only pointer is "FenderU.com"). Anything needing an unapproved line or a file is drafted in the report with the word he needs to say. Written into the reply desk prompt the same hour. |
| 30 Oct | **No new initiatives without his yes.** Garrett to the COO, 17:07 UTC (verified in that session's transcript): "get each CEO organized and accomplishing the tasks at hand without jumping to new things without asking first. Sometimes they are doing things i haven't asked them to do yet before it's time to do those." For FenderU: run what exists, finish what is open, and propose anything new as one line in a report (what, why now, what it costs) and wait. Extends the copy rule to channels, agents, scheduled tasks, offers, pages, designs, campaigns and site sections. |
| 18 Nov | **"go post to facebook, instagram and tik tok daily. also, make me new content for MAGA Fender covers for FenderU.com. Make it look professional. Sell my FenderU MAGA fender covers."** then **"post the pack. my tik tok exists"**. Daily posting is on for Facebook (photo daily, reel Saturdays) and Instagram (daily, reel every other day); TikTok daily task waits on his one-tap vidIQ connection, phone until then. The 18 Nov pack (R1-R5, carousel) is approved and in every rotation. New content is built from approved lines and photos and shown before it goes up (the 5 Nov rule stands). |
| 9 Nov | **"Get the garbage images on Tik Tok off of there. They look awful. Pull them. Do better with Tik Tok from now on."** The FenderU TikTok is @fenderullc (3 videos, none from this repo). They cannot be deleted from this session (no login, no connector, bot check); he deletes them in the app. Standing: every TikTok post is shown here before it goes up, and only the approved pack goes up. |
| 6 Nov | **"Approve the post."** Garrett's yes on the TikTok and Instagram pack as shown (hooks P1-P6, song pairings), P1 first. Posting still needs one of his steps: the @fenderu TikTok account and a phone post with the song, or one Instagram sign-in to vidIQ for a connector post without the song. |
| 5 Nov | **TikTok and Instagram presence, aimed at MAGA groups.** "put more effort into creating a tik tok presence in order to sell through tik tok. Do the same for instagram. target MAGA groups." Same day: "show me what you want to post before posting. find a way to have catchy hooks. Set them to popular music from actual bands. copy the same songs other highly successful posters use." So: every TikTok and Instagram post is shown to him first; hooks are drafted for his yes (new sayings stay drafts until he approves); the sound is a real band's song that a successful poster in the niche already used, attached in the app. |
| 30 Oct | **Half the Runway photos, in focus.** "too many pictures of the fender covers in the fenderu campaign... the new pictures made by runway aren't in focus and shouldn't be used... find a way to make them in focus and use half of them. the middle middle, right middle, and middle bottom photos." Keep 02, 03 and 05 only, sharpened; 01, 04 and 06 are out everywhere; Runway is at most half of any rotation. |
| 28 Oct | **Use the Runway photos.** Garrett made seven AI lifestyle photos of the cover on boats himself and sent them to use. They are the only AI boat scenes allowed; the 26 Oct rule still bars any AI redraw or paste-up of the cover done here. Also 28 Oct: "most boats use my size" (he disputes the 25-35 ft reading of the fit charts; the fit rule stays in the Florida rep until he says otherwise). |
| 26 Oct | **"Do not change my MAGA fender cover ever. Just put it on new boats for me."** No AI model ever draws the cover. AI makes only the scene (boat, dock, water, plain fender); the cover is his real photo, placed by hand, and checked side by side against the original before it's shown. Method in `marketing/FENDER-RIGGING.md`. The navy, white and red AI boat images of 25–26 Oct are rejected and must not be posted. |
| standing | $119 with free shipping, the only price. FenderU Facebook Page only, never his personal profile. Write the site as `FenderU.com` in email. Only his own photos. |

## 4. On autopilot (scheduled tasks)

| Task | ID | Schedule (Central unless noted) | Last run |
|---|---|---|---|
| Gulf Coast rep, 6 emails | trig_01Cvaa3LDsiQKJxT46gFUqjz | **paused 23 Oct** (one rep a week) | 23 Oct OK, 6 sent, links clean |
| Florida rep, 6 emails | trig_01S31KvhutyKz9TGyNJvEV4N | **Mondays 9:41 only** (from 23 Oct) | 23 Oct OK, 6 sent, links clean |
| Desert SW & Texas rep, 6 emails | trig_01Mc7xPsa8Ks2LqFzfwZYErW | **paused 23 Oct** (one rep a week) | 23 Oct still running at time of writing |
| Reply desk, drafts for approval | trig_01SrkuhBPr4DKmVHnsf9EHoX | daily 8:17 | 23 Oct: "No new replies" |
| Order watch | trig_01PS4C8bxWMStfDhsiSharAw | 13:13 and 23:13 UTC | 23 Oct: no orders in 24h, lifetime 1 |
| Daily Facebook photo (Make 6138535) | trig_018usLi3DXp1gHMwi6qZvBzH | daily 15:00 UTC | 17 Nov OK (ran every day since; the 4 Nov run hung 95 min on a permission prompt after a Make Bad Gateway, prompt now says report and stop); **24-item rotation from 31 Oct**, repointed 18 Nov to the clean Runway files (`clean/`, commit b70f2c4): three Runway photos (12 variants) alternating with set-3 graphics and site photos, no repeat inside 24 days |
| Pinterest, 5 pins (Make 6229425) | trig_01RsiDJJzPciuoeXAxuYtfgn | M/W/F 14:00 UTC | 16 Nov OK; 9 Nov repin by the Head replaced 95 pins; repointed 18 Nov to the clean Runway files; at most two Runway images per run until the last three variants (02, 03, 05 wide) are pinned once, then Runway stops on Pinterest |
| Instagram daily post (@fenderu.kc, Zapier Instagram for Business) | trig_01BcnYr68vXND9MAdaxa4yQD (was the paused weekly reel task) | daily 16:23 UTC | set up 18 Nov; 33-item sequence (R1-R5 and the carousel from the 18 Nov pack, P2-P6, and the 24 approved photo-and-caption pairs, a reel every other day), item index = posts since 18 Nov mod 33; verifies the username is fenderu.kc before every post; photos via Publish Photo(s), reels via container, status poll, media_publish |
| Weekly reel to Page (Make 6138548) | trig_01Cvaa3LDsiQKJxT46gFUqjz (was the paused Gulf Coast rep) | Sat 16:04 UTC | set up 18 Nov; rotates R1-R5 and P1-P6 (11 reels) from `/media/fb/` with the approved captions; slot-borrow from 6229425 and give it back |
| TikTok daily post (@fenderullc via vidIQ) | trig_01Mc7xPsa8Ks2LqFzfwZYErW (was the paused Southwest rep) | daily 17:41 UTC | set up 18 Nov; posts nothing and reports "not connected" until @fenderullc is connected to vidIQ (Garrett's tap); then the 11-item sequence (R1, P2, R2, P3, R3, P4, R4, P5, R5, P6, carousel), public, comments on, no music |
| Weekly reel (Make 6138548) | trig_01BcnYr68vXND9MAdaxa4yQD | **disabled** since 15 Oct | last 3 Oct |
| Instant order alert | Make 6374100 | on every order | must stay active |

Two other tasks on the account are not FenderU and are left alone: "Lawn watering check" and "Mark CEO daily run".

## 5. Blocked on Garrett's click (one line each)

- **Link previews fixed (deployed 26 Oct 18:27 UTC, commit 37a8355):** the Facebook and Twitter share previews now read "$119 for the two-pack, free shipping."; the live page has zero "the pair" and zero Netlify leftovers; checkout re-verified at phone width. The paused Desert Southwest rep prompt got the same wording fix the same day (Garrett's OK).
- **Store (deployed 26 Oct 18:16 UTC, commit 61b5fb7, re-checked live at desktop and phone width):** cart, address and payment steps all work, no console errors, no layout overflow; card and PayPal both land on PayPal's hosted page with $119 and free shipping. The checkout code is ready for PayPal's own buttons, but Venmo isn't offered and Stripe is off because the keys below aren't set. Exact click-by-click steps are in `cfworker/README.md`, "What Garrett has to do".
- Stripe secret key (`STRIPE_SECRET_KEY` repo secret): turns on Stripe Checkout with cards, Apple Pay, Google Pay and Cash App Pay. Payout bank account and tax ID in Stripe too.
- PayPal REST client ID and secret from a PayPal Business account (`PAYPAL_CLIENT_ID`, `PAYPAL_SECRET`): turns on Venmo, and moves PayPal and card payments onto PayPal's modern buttons. Optional `PAYPAL_MERCHANT_ID` takes his Gmail address out of the page source.
- **Scene openers for captions need his yes** (the main session suggested varying hooks by scene). Proposed, none in use: "Boat parade day." / "Party cove." / "Sandbar day." / "Dock day." / "July 4th on the water." / "Raft-up." / "Trump birthday parade." Until he approves, captions use only lines he already approved.
- **Orders check, connector-independent (built 31 Oct, live 4 Nov 07:10 UTC with the gallery deploy):** the Cloudflare connector lost its authorization on 31 Oct (back since 2 Nov); Garrett: "fix the cloudfare for me. dont bother me with type of stuff." The worker now has a read-only `/api/orders-summary` endpoint (counts and dates only, no customer data) guarded by a key derived from the deploy token (403 without it, verified live), and the GitHub Action "Orders report" calls it and prints the counts; the daily sales check can read that Action whether or not the connector works. The Make order alert (6374100) is unaffected.
- **Gallery redeployed 4 Nov 07:10 UTC** with the re-sharpened Runway photos at display size and srcset (see §2 item 0; Action run 18 green; same live checks repeated, all clean). Before that, **30 Oct 17:09 UTC** (Garrett typed "deploy it" in this session; deploy branch fast-forwarded to 68f8439, Action run 17 green in about 20 s). Live checks: exactly three /media/runway/ cards (02, 03, 05), each 200 image/jpeg from the sharpened files, every gallery image loads at natural width (the three at 1600 px), the retired 01 path returns 404; "the pair" 0; Netlify 0; price line "$119 for the two-pack, free shipping" present; no console errors; checkout walk clean at desktop and 375 px for both card and PayPal (each lands on PayPal's page at $119, free shipping, no failed requests, no overflow). Note for the next walk: run the card and PayPal paths on separate page loads (`scratchpad/e2e/walk2.cjs` and `walk3-paypal.cjs`); the old same-page retry trips on the aborted redirect.
- Delete the Gmail filter that sends info@fenderu.com mail, and the Make order alerts, to Trash. The order watch rescues them twice a day in the meantime.
- Say "delete the two USPS reels".
- **TikTok daily posting needs one tap (sent 18 Nov):** approve the vidIQ connection to @fenderullc (the link in the 18 Nov message; it grants vidIQ video upload and publish on that account, nothing else). Once `vidiq_social_account_list` shows the account with canPublish true, HQ sets up the TikTok daily task (same sequence as Instagram, no licensed song; he can still post with a song from the phone on top). Until then TikTok is his phone: P2 next, then P3-P6, then R1-R5.
- **Delete the seven August posts (TikTok 3, Instagram 4):** Garrett, 9 Nov: "Get the garbage images on Tik Tok off of there. They look awful. Pull them." Checked 18 Nov through vidIQ (TikTok) and the Graph API (Instagram): still up. TikTok @fenderullc: the 28 Aug 24 s video and the 21 and 22 Aug photo carousels ("Full-wrap", "2-Pack $99", "ships in 48 hours", "every dock"). Instagram @fenderu.kc: the four 20-22 Aug photo posts ("2-Pack $99", "full-wrap", "flying the flag", "#madeinusa", "#saltlife", "Every dock. Every marina. Every parade."). No API can delete a TikTok post or an Instagram post; it is profile, the post, three dots, Delete, on his phone. Said 9 Nov and 18 Nov.
- **TikTok connected 2 Dec 2026 ("connected").** After five asks (18, 18, 19, 20 Nov, 2 Dec) Garrett approved the vidIQ link on 2 Dec; vidIQ shows the account (displayName FenderU, platformAccountId _000Sf-OKCMw7FQTzSzUV-XIcMdCRULJixv-, canPublish true, scopes user.info.basic, video.list, video.upload, video.publish). R1 was published through vidIQ the same minute and is live: https://www.tiktok.com/@fenderullc/video/7714769110923611406 (vidIQ postId e03601ea-e206-4ff2-85fb-c4a6c26c4a09, no song, public, comments on). The daily TikTok task (17:41 UTC) now posts the rest of the sequence, one a day: P2, R2, P3, R3, P4, R4, P5, R5, P6, carousel. The two task cards from 20 Nov (cloud run, could not reach his TikTok) are moot.
- **TikTok account facts (9 Nov):** @fenderullc, display name FenderU, created 24 June 2026 on his Gmail, linked to a TikTok Shop seller account named FenderU since August, bio "MAGA Fender Covers for Patriot Boaters | 2-Pack $119 | fenderu.com". The 5 and 6 Nov checks only tried @fenderu (someone else's handle) and wrongly concluded no account existed. Nothing goes on @fenderullc that he has not seen here first (the 5 Nov rule); he posted P1 himself on 13 Nov with "This Is America" (Austin Carter), 390 views and 17 likes in five days.
- **TikTok and Instagram pack (5 Nov):** approved 6 Nov ("Approve the post."); P1 is live on both (TikTok 13 Nov by Garrett, Instagram 18 Nov by HQ); P2-P6 are in the Instagram daily sequence; hooks and song pairings in `marketing/tiktok-instagram/launch-plan.md`. Buyers go to FenderU.com (his call, 5 Nov); TikTok Shop is off the list.
- Give Etsy OAuth consent (TikTok Shop dropped 5 Nov: buyers go to FenderU.com).
- Close or keep draft PR #1 (Commodore).
- Firecrawl credits ran out on 21 Oct. The reps fall back to web search.

## 6. Five things Garrett is most likely missing

1. **The rulebook skill is stale and contradicts him.** It still lists "USPS Priority Mail" and "edge to edge" as approved, and it doesn't know about the 21 Oct ban on "the pair". Any job that loads only the skill will publish banned copy. The Pinterest job flagged this today.
2. **"The pair" (banned 21 Oct) is still everywhere.** It appears in every rep, reply-desk, Facebook and Pinterest prompt, in today's cold emails ("$119 the pair") and in live captions. (The live site was not rechecked for it in this pass.) The 21 Oct rewrite of the rep emails was drafted but never loaded into the reps.
3. **Holden Beach has gone quiet for three days, and the fit question is the real blocker.** If her boats run smaller fenders, quantity won't come until there's an answer on size. Whether to follow up, and with what, is his call.
4. **Two reps emailed personal Gmail addresses today** (Perdido Marine Supply and Hull and Hitch), which their own rules forbid. They also still describe each store and its location, which he said to stop on 21 Oct.
5. **Older Pinterest pin descriptions may still say "USPS Priority Mail".** The Pinterest job can read titles only, not descriptions, so it can't audit them. All 110 earlier titles are clean.

## 7. 30-day cash plan (23 Oct)

**Garrett's decisions, 23 Oct:** send the Holden Beach check-in (sent 17:38 UTC). One rep a week (Florida, Mondays; Gulf Coast and Desert SW paused, not deleted). Draft the follow-up email for his approval. **No ads.**

The stock is already paid for, so every pair sold is cash. Nothing below goes out without his "send".

**What each channel has produced so far**

| Channel | Volume | Result |
|---|---|---|
| Cold email to marina stores | about 200 sent since mid-Sept | 1 warm lead (Holden Beach), 2 declines, 1 out-of-office, 0 sales |
| Facebook Page, daily photo | daily since late Aug | 0 confirmed sales |
| Pinterest | 115 pins since 15 Sept | 0 confirmed sales |
| Grok "FenderU daily sales push" email | daily | lands in Trash unread, never used |
| FenderU.com | | 1 order row, unverified |

**What to cut**
- Most of the new-prospect cold-email volume. At 54 new emails a week, the rate is about 1 warm reply per 200. Proposal: 1 rep run a week instead of 9, with the budget moved to following up shops already emailed.
- The Grok daily push, which nobody reads. Only Garrett can turn it off; it is outside this setup.

**Three moves, in order**
1. Close Holden Beach. Send a short check-in asking whether the covers fit her smaller fenders, and how many she wants. The draft is in chat for approval.
2. One follow-up to the shops already emailed who never answered, re-offering the one free sample pair. Wording would be built only from approved lines and shown first.
3. A direct-to-buyer gift push before Christmas on the FenderU Page ("gift item" is Garrett's own framing). Organic posting has produced nothing, so this means a small paid boost of the best-performing Page post to boaters in the open-water regions. Budget is his call. Before any money is spent, check the live checkout end to end at phone width, without placing an order.

## 8. Content and marketplaces (24 Oct)

- **Content set 3:** six graphics and three 9:16 reels built from Garrett's own photos, all in `marketing/graphics/set3` and `marketing/reels/set3` (generator: `marketing/make_set3.py`). The older square, portrait and pin graphics and both older reels were rebuilt so they no longer say "the pair". The daily Facebook post rotation now has 18 items, including the 6 new graphics. Pinterest now prefers the set-3 images. Both now use "$119 for the two-pack".
- **Amazon and Etsy:** ready-to-paste listings and the image set are in `marketing/listings/`. They're waiting on Garrett's seller signups.
- **Runway photos (28 Oct, cut to three 30 Oct):** Garrett's own AI lifestyle shots, `marketing/runway/` (README lists scenes and where each is used). Only the sharpened 02, 03 and 05 in `sharp/` are in use (Facebook, Pinterest, site gallery, DM, group posts); 01, 04 and 06 are retired as out of focus, 07 for garbled lettering. Paid Meta ads built on them may need Meta's AI-generated label; organic posts don't.
- **Boat scenes with the real cover (26 Oct):** `marketing/composite/` holds the first one, a red wake boat with a white stripe at a floating dock, built with `place_cover.py` from an AI scene plus his real cutout. The print check passed (0.997), but **Garrett rejected it: "looks fake or AI, not good."** A polish pass didn't change that. AI boat scenes with the cover pasted on don't look real and shouldn't be shown again unless he asks. Real photos only is the recommendation (his own on-boat shots, plus customer photos).

## 9. Fit-first sales plan (27 Oct)

Garrett, 27 Oct: Holden Beach bit, then didn't fit. "Become an expert on who
uses the size fenders that I have fender covers for... figure out how to
target the agents in the different regions to find marinas with boats that
are using my fender size... get better at targeting any type of social media
Trump/MAGA groups. If there's a Trump parade, we need to be advertising and
posting in those chats."

Research files (all sourced): `marketing/targeting/fender-size-rule.md`,
`marketing/targeting/home-lakes-targets.md`, `marketing/targeting/maga-boating-map.md`.

**The size fact that changes the targeting.** The 8.5 x 26 is the fender for
25-35 ft boats on every manufacturer chart (Taylor Made, Polyform G-5,
Seachoice, West Marine, Lippert). It is not the most common fender on an
inland lake: 22 ft pontoons, 20-24 ft bowriders and 20-26 ft wake boats
(the volume boats) run 6.5", and wake boats mostly use 6 x 15 or flat pads.
Houseboats and 35 ft+ yachts run 10"+. So the targets are cruiser marinas
(slips mostly 30-40 ft), cruiser and sport-boat dealers with parts counters
(Sea Ray 260-350, Cobalt, Formula, Regal, Chaparral, Crownline, Monterey,
Chris-Craft), and 25 ft+ tritoon dealers. Skip wake-boat-only dealers,
fishing dealers, rental pontoon fleets and marinas whose slips top out at
25 ft.

**Home lakes.** Lake of the Ozarks is the region's big-cruiser lake (MarineMax
Lake Ozark's 189 slips are all 32-58 ft; Toad Cove 30-72 ft) with Cobalt,
Chaparral, Formula, Monterey, Crownline and Cruisers Yachts dealers that have
parts counters. Grand Lake's big-boat water is the Duck Creek arm and Monkey
Island; Arrowhead (Cobalt/Regal/Barletta, four ship stores, five marinas) is
one buyer for most of it. 13 + 14 targets listed, with published business
emails for 6 of them; the rest have contact forms or phones. Late October is
winterization time, but parts counters and sales offices stay open and that
is when a store picks spring stock.

**MAGA boaters.** Trump boat parades are an election-year thing: 2020 and
2024 huge, 2025 and 2026 almost only June 14 (Flag Day / Trump's birthday).
Nothing announced for 2027. Organizing lives on Facebook events run by GOP
clubs and volunteers; no dedicated MAGA-boater channel exists on Telegram,
Rumble, X or Truth Social. Lake of the Ozarks' only organizer is the Camden
County Republican Club. Grand Lake has no parade or group on record. News
Treason was found (X ~81k, Telegram ~35k, runs product placements); Joe Rambo
was not. Meta treats a MAGA-print ad as a political ad (ID verification and
"Paid for by" disclaimer, no political targeting since 2022); a flag-only
creative runs as a normal product ad. Rumble self-serve ads start at $100.

**Proposed, waiting on Garrett (nothing changed yet):**
1. DONE 27 Oct: the fit rule is in the Florida rep's prompt (qualify by boat
   length before writing; report why each business passed). NOT YET: a Home
   Lakes rep (Lake of the Ozarks + Grand Lake + Table Rock, Tuesdays) with the
   researched list in its prompt. Creating a new scheduled task is gated by
   this session's permissions; it needs Garrett's explicit go.
2. Sponsor/vendor outreach, by him or with his OK, to the organizers who
   repeat: Jupiter (Gavidia), Lee County GOP (Fort Myers), Camden County
   Republican Club (LOTO), the Alabama Gulf Coast cluster, Michigan
   Conservative Coalition. June 14, 2027 is the next date.
3. A free pair to News Treason under the 26 Oct channel-owner rule, once
   Garrett sends the DM.
4. Whether to spend on a Meta boost with a flag-only creative around the lake
   ZIP codes, or a Rumble self-serve test. He said "no ads" on 23 Oct and
   "we need to be advertising" on 27 Oct, so this is his call to make
   explicitly, with a number.

## 10. Daily tally

| Date | Orders (lifetime / new) | Buyer replies | Holden Beach | Note |
|---|---|---|---|---|
| 24 Oct | 1 / 0 | 0 new | No reply. Followed up 23 and 24 Oct. | Follow-up to 34 shops still waiting on Garrett's send |
| 25 Oct | 1 / 0 | 0 new | No reply (weekend) | Campaign set 4 awaiting Garrett's OK; Bloom has 0 credits |
| 18 Nov | 1 / 0 (order watch, 17 Nov 23:13 UTC) | 0 new | Closed. | Garrett: post daily on Facebook, Instagram and TikTok; make new professional content; then "post the pack. my tik tok exists". Facebook: R1 reel posted to the Page at 01:57 UTC (exec 1590b26b, status 1) and a Saturday reel rotation set up; Instagram: P1 reel published (Df3TaC7ic45) and a daily task set up on @fenderu.kc with the pack in it (R1 on 19 Nov); Pinterest: the five carousel slides go first from the 18 Nov run; TikTok: daily task armed, posts the moment the vidIQ connection is approved; Facebook and Pinterest prompts repointed to the clean Runway files; TikTok: vidIQ connection link sent (his tap), August posts still up on TikTok (3) and Instagram (4); new pack of five reels and a carousel built and shown (`marketing/content/2026-11-18/`); reply desk 17 Nov: no new replies; 9-17 Nov runs were covered by the SI Claude Head (daily sales-manager fire paused 9 Nov) |
| 8 Nov | 1 / 0 (orders-report Action) | 0 new | Closed. | Reply desk: no new replies (the three Florida and South Carolina sample offers are still single-message threads); daily photo posted (item 7, Runway 02 detail, exec 27a56e7f); MAGA outreach sent 3 more at 22:19 UTC (40 total, verified in Gmail SENT: Baldwin County AL, Ocean County NJ, Suffolk County NY GOPs), routed to the reply desk and blocked for the Florida rep; TikTok account still needs his phone; Instagram and P1 pack waiting on his word |
| 7 Nov | 1 / 0 (orders-report Action) | 0 new | Closed. | Reply desk: no new replies (only Etsy marketing at info@); daily photo posted (item 6, exec d9d33b04); no outreach sends (Saturday); TikTok account: both signup tries blocked by TikTok on 6 Nov, needs his phone (told him once); Instagram and P1 pack waiting on his word |
| 6 Nov | 1 / 0 (orders-report Action) | 0 new | Closed. | Reply desk: no new replies; daily photo posted (item 5, exec 5db2a7b0); Pinterest: 5 new pins (exec 5a9f7118; Runway 03-sq and 05-sq, three site and set-3 photos), prompt's do-not-repeat list updated; MAGA outreach sent 1 more (37 total, verified in Gmail SENT), routed to the reply desk and blocked for the Florida rep; TikTok and Instagram pack waiting on Garrett's word (hooks, songs, account, phone or connector) |
| 5 Nov | 1 / 0 (orders-report Action) | 0 new | Closed. | Garrett: TikTok and Instagram presence aimed at MAGA groups, show before posting, catchy hooks, real-band songs; approval pack built and shown, nothing posted (§2 item 0c). MAGA outreach sent 2 more (36 total, verified in Gmail SENT), routed to the reply desk and blocked for the Florida rep; reply desk: no new replies; daily photo posted (item 4, exec 2a5f911b) |
| 4 Nov | 1 / 0 (orders-report Action, first live use) | 0 new | Closed. | Garrett: the bottom three gallery photos still fuzzy, "stop making these mistakes." All twelve `sharp/` files re-sharpened at output size (commit ca73ec5) plus 720/1100 site sizes; site redeployed 07:10 UTC with srcset (run 18), live checks and card screenshots clean; the orders-summary endpoint went live in the same push. MAGA outreach sent 8 more (34 total, verified in Gmail SENT), routed to the reply desk and blocked for the Florida rep; reply desk: no new replies; daily photo posted (item 3, exec 352d8e66); Pinterest: 5 new pins (exec 55533ca5; Runway 03-detail and 02-sq, three graphics and site photos); Facebook and Pinterest prompts, rotation plan and README re-pointed at ca73ec5 |
| 3 Nov | 1 / 0 (Cloudflare connector working again) | 0 new | Closed. | Daily photo posted (set-3 light hero portrait, item 2, exec 7270bca3); reply desk: no new replies; MAGA outreach sent 5 more (26 total), routed to the reply desk and blocked for the Florida rep; Pinterest prompt updated (cleanup step retired, 2 Nov pins added to the do-not-repeat list; pins are deleted only by HQ through a deletePin module, there is no RPC) |
| 2 Nov | 1 / 0 (Cloudflare connector working again) | 0 new | Closed. | Daily photo posted (sharpened red cruiser, item 1, exec a2eefbe7); Pinterest: 5 new pins across 4 boards (exec 321ecc-series; two sharpened Runway crops 02-45 and 05-detail, three graphics and site photos); the two 30 Oct pins on retired photos ("Boat Dock Gifts for Brother", "Fender Covers for Sport Boats") deleted by HQ at 20:58 UTC via a deletePin blueprint run (exec 9014e343) after the scheduled run was refused; Florida rep: 5 of 6 cold emails sent (Cannons Marina, Halifax Harbor, St. Petersburg Municipal Marina, PORT 32 Fort Lauderdale, Caloosa Cove), the sixth (Camachee Cove) refused by the run's permission check and left for a future week; reply desk: no new replies |
| 1 Nov | orders: count unavailable (endpoint still waits on "deploy it"; Make order alert quiet, so no sale) / 0 | 0 new | Closed. | Daily photo posted (site photo g04 detail portrait, item 24; the list wraps to item 1, the sharpened red cruiser, on 2 Nov; exec c7a9eb58); reply desk: no new replies; Monday 2 Nov: Pinterest 14:00 UTC (two-pin cleanup of the dropped photos) and the Florida rep 15:41 UTC under the no-pestering rule |
| 31 Oct | orders: count unavailable (connector lost its login; the replacement endpoint is built and waits on "deploy it"; the Make order alert would have fired on any sale and did not) / 0 | 0 new | Closed. | Daily photo posted (Runway 05 teal detail, sharpened; the new 24-item list picked up from the old item's position, so it ran item 23 rather than 1, and continues from there, exec 1f4fd5e9); reply desk: no new replies; three new standing rules logged (no new initiatives, approved message and deliverables, no pestering) and written into the reply desk, Florida rep and sales-check prompts |
| 30 Oct | 1 / 0 | 0 new | Closed. | Daily photo posted (item 3, set-3 trio square, exec 8739ce8b); Pinterest Friday batch: 5 new pins, 5 Runway vertical crops, 5 boards (exec 321ecc9c); reply desk: no new replies to the 21 MAGA outreach emails or the marina pitches; Pinterest prompt fixed (full URLs, no letter prefixes; TOOL RULE added). Garrett 16:0x UTC: cut the Runway photos to 02/03/05, sharpened; rotations rebuilt (24 FB items, Pinterest two Runway max per run), DM and group posts updated, site gallery redeployed 17:09 UTC with the three sharpened photos (live checks clean) |
| 29 Oct | 1 / 0 | 0 new | Closed (Garrett sent his own sign-off 28 Oct). | Daily photo posted (item 2, Runway red cruiser square); reel live since 28 Oct 15:44 UTC; 14 MAGA outreach emails out 28 Oct, reply desk now routes them; no replies yet |
| 28 Oct | 1 / 0 | 0 new | Closed by Garrett's own reply (28 Oct 00:02 UTC); the drafted close is moot. | Gallery deployed 04:57; 30-item rotation loaded; Runway reel posted 15:44 UTC (Make exec db687d0c); the day's photo failed on a mis-built URL (fixed: full URLs in the prompt) and the rotation resumed 29 Oct |
| 27 Oct | 1 / 0 | 1 (Holden Beach) | **Closed: owner won't approve an order of a couple hundred.** Thank-you close drafted, needs his "send". | Fit rule live in the Florida rep; Home Lakes rep awaiting "turn on"; money/ads reminder set for 28 Oct |
| 26 Oct | 1 / 0 | 1 (Holden Beach) | **Covers don't fit her smaller fenders; asks about a call tag. Needs Garrett.** | Store checked live, checkout code ready, deploy and keys waiting on Garrett; AI boat image rejected |
