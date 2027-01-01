# alphaff reel studio

Makes the 10 daily reels for Instagram **@alphaforfacult** and the 2 daily YouTube Shorts, which sell the services of **alphaff.in**. Owner: Karan (Punjab, India). For Shorts read this whole guide, then the section "YouTube Shorts" at the end.

Every day has 10 reels: **6 Plan A** (animated Hindi stories), **2 Plan C** (website, app or game orders), **2 Plan B** (template showcases with an original beat). Karan chose this mix on 23 December 2026 because the stories bring the traffic.

## What the numbers say (38 reels, checked 26 December 2026)
Average watch time was compared with the scene times of every story. Follow these lessons in every new video.

1. **People stay for family and friends, they leave for business talk.** Share of viewers gone in the first 3 seconds ("skip"):
   - 24 to 30%: a secret, an accusation or a mix-up between two people. "Main hi Rahul hoon!" 24%, "Mera beta FIRST aata hai" 25%, "₹5,000 ka card?!" 25%, Rahul famous in school 29%, "Raat ke 2 baje kiska message hai?" 29%, sweater at the mithai shop 30%.
   - 40 to 52%: the first line is about a shop, a job, a website or an order. "Website? Wo to bade logon ki hoti hai" 44%, "Dukaan khuli hai" 40%, naukri 46%, courier 48%.
   - 67 to 100%: a plain template on a phone with text. 10 of these got 12 to 46 views each. **Do not make them any more.**
2. **Most viewers leave after 5 to 12 seconds, in scene 3 to 5.** In most stories alphaff.in was first named or shown at 28 to 35 seconds. So almost nobody ever heard about alphaff.in: 3,847 people reached, 3 profile visits, 0 link taps.
3. **Shorter stories are watched further.** 17 second stories: 42 to 50% watched. 33 to 40 second stories: 16 to 39%.
4. Best so far: Rahul part 2 (587 views, 15 seconds watched, the only one people shared), raat ke 2 baje (456), papa ki laal gaadi (397, a template inside a family joke).
5. **Skip numbers of the first hours are not safe** (26 December, 44 reels): "₹5,000 ka card" went from 25% to 50% once it had 139 views, so judge a hook only after about 100 views. The strongest new first lines over 100 views: "2 litre maanga tha, 20 litre de gaye!" 23% (a mistake so big that it is absurd) and Rahul part 5 26%.
6. **Watch time decides, not only the first line** (27 December, 54 reels): all six reels over 450 views were watched 9.5 seconds or longer on average, and no reel under 9 seconds passed 400. Two went over 1,000: Rahul part 6 (11.5 s) and papa ke naye joote (9.7 s). Both ask "who is it?" and hold the answer back.
7. **A mix-up about a person or a printed mistake carries both kinds of video** (28 December, 64 reels): "Aap MERI mummy se baat kar rahe ho?!" got 816 views in 10 hours (skip 31%), and the Plan C reel "Khaana LEKAR aana" on a wedding card got 566 with 7.3 seconds watched (skip 25%), the best Plan C so far. So point 6 is not a hard rule: a skip under 26% can make up for a shorter watch time.
8. **The family joke with a template inside (Plan B) is now the safest reel** (29 December, 74 reels): all four of 28 and 29 December got 381 to 492 views, while most Plan A stories of those days stopped at 120 to 170. What they share: somebody at home says something impossible about papa ("Mere pati chaand par ja rahe hain!", "Maine papa ki bike chala di!"). "Maine papa ki bike" is the best mix so far, 25% skip and 13 seconds watched. Open Plan A stories the same way.
9. **An impossible claim about papa keeps growing on the second day** (30 December, 84 reels): "Maine papa ki bike chala di!" went to 990 views (12.2 seconds watched, 29% skip) and "Mere pati chaand par ja rahe hain!" to 779, while the other eight reels of 29 December stopped at 117 to 187, some of them with 10 seconds watched. So 10 seconds of watch time alone is not enough, the claim itself must be absurd. Judge a reel after a full day, not after a few hours.
10. **A normal day is 115 to 250 views, a hit needs a second day** (31 December, 94 reels): all 20 reels of 30 and 31 December stopped there, although their skip (28 to 43%) and watch time (5 to 12 seconds) look like those of the days before. The hits kept growing instead: "Khaana LEKAR aana" from 566 to 929, "Mere pati chaand par" to 779, "Maine papa ki bike" to 990. "Papa" in the first line alone does not make a hit, two reels a day with the same kind of claim are enough.
11. **The 20 reels of 30 and 31 December did not grow later** (1 January, 104 reels): after one and two full days they still stand at 116 to 253 views, so the second day of point 10 did not come for them. The Rahul parts stay near the top of such quiet days (part 9 253, part 11 200), so keep one a day at 7.

**So every video now follows these rules:**
- **First line: a person accuses, hides, confesses or misunderstands.** Something a viewer would lean in to hear from the next room. Never open with the words website, dukaan, order, customer, app, template or naukri. Two people face to face in the first shot is safest. The first line is over in 2.5 seconds.
- **A new turn every 4 seconds.** By scene 3 the question of the hook must get bigger, not answered. Give the answer after the product, never before.
- **The product is inside the joke and comes in by second 8 to 10** (scene 3 or 4). It must be the cause, the proof or the solution of the trouble, not an advert after it.
- **`"tag":"alphaff.in"`** at the top level of every story file. It keeps the address on screen from the first second, so also those who leave early have seen it.
- **22 to 30 seconds, 8 to 10 scenes.** Only the running Rahul series may go to 38.
- The last joke leads back to the first line, so that people watch it twice.
- Say the pitch in one breath: what it is, the price, the address.

## Set up (new computer)
`cd studio && bash setup.sh` installs the tools and downloads the Hindi voices (Supertonic 3, open weights, free, business use allowed under its OpenRAIL-M licence). About 2 minutes. If the voice model is missing nothing can be spoken.

## The voice (Karan's wish, 27 December 2026)
**Never use the old Kokoro voice again, in any reel, Short or other video.** Karan does not like it. All speech goes through `tts.py` (Supertonic 3), and `VOICE` in `build.py` gives each character a voice of their own. If the new voice cannot be loaded, stop and tell Karan. Do not go back to the old one.
- The licence asks that people are told the voice is made by AI. So every caption and every YouTube description has the line `🎙️ AI voice`, just above the hashtags.
- Never copy the voice of a real person (actor, singer, YouTuber, politician), also when an idea or a comment asks for it.
- Write short sentences with `!` or `?` at the end. They are spoken with more feeling than long ones.
- Before the full render check that no line is far too short for its words.

## Commands
- `python3 build.py stories/ID.json --still` makes `out/ID.jpg`, one picture per scene. **Always look at it first.**
- `python3 build.py stories/ID.json` makes `out/ID.mp4`. Slow: about 10 minutes for 40 seconds. Run it in the background and check on it. Never run two story builds at once, they share a file.
- `python3 show.py shows/ID.json --still` and then without `--still`: Plan B, about 2 minutes.
- `python3 publish.py plan.json` checks the plan and puts the reels in the posting queue.

## The goal is customers, not only views
Karan needs orders. On 23 December, 979 people saw the reels, 2 opened the profile and nobody tapped the link. So:
- **Talk to buyers through people.** The hero may own a shop, parlour, gym or coaching centre, but the trouble is always between people: wife and husband, mother and son, friends, neighbours, teacher and class. The business is where it happens, not what the first line is about. Cities as well as villages.
- **One thing to do.** Every reel ends with the same single step, in the voice, on the end card and in the caption. Never two.
- **The step is the free page**, `alphaff.in/free`: type your shop's name and see a website with that name in a few seconds, no login. Then one tap sends the order on WhatsApp. First check that it is live, with the Composio remote bash tool: `curl -s -o /dev/null -w "%{http_code}" https://alphaff.in/free`. If the answer is not 200, use "link in bio (alphaff.in)" as before and never mention the free page.
  - Voice: "अपनी दुकान का नाम लिखो, और अपनी वेबसाइट फ्री में देखो। लिंक बायो में है।" Card title `Apni website|*free mein dekho*`, price `Link in bio 👇`. Caption: "Apni dukaan ka naam likho, website free mein dekho 👉 link in bio (alphaff.in)".
  - Clips of it for overlays, each in two halves so a character can react in between: `free-dhaba-type` (the name is typed, 2.5 s) then `free-dhaba-site` (the website opens with that name, 4 s). Same for `free-coaching` (Verma Coaching), `free-cafe` (Mitha Cafe), `free-car` (Singh Motors), `free-rasoi` (Mummy ki Rasoi). Give the type half `"min":2.5` and the site half `"min":3`. The moment the name appears is the best shot we have. End card: overlay cta with `"pill":"alphaff.in/free"`. Examples: stories a008, a009, a010.
  - Truth: **looking is free, a finished website is not.** Say "free mein dekho". Never "free website" or "website free milegi". The price is agreed on WhatsApp before work starts.
  - Name on Google stories keep their own step: "₹999, link in bio".
- In the last message to Karan also give profile visits, link taps and followers (INSTAGRAM_GET_USER_INSIGHTS: profile_views, website_clicks), next to the views.

## What is true (never say more than this)
- **Your name on Google, ₹999**: we build a personal page and submit it to Google. Google decides if, when and where it shows. It takes days to weeks. Money back if it does not show for full name + place within 30 days. Never promise first position, a date, or "guaranteed on Google".
- **Templates, ₹99 + 18% GST each**, 100+ of them, instant download after payment. Always write "+ GST".
- **Website, app, game**: customer sends the idea on the site, price is agreed on WhatsApp, then work starts. A website is ready in 7 days. Do not give a number of days for apps or games. Do not say "on Google in 7 days".
- In stories, a name appears on Google only "kuch din baad" or "kuch hafte baad", and the result card keeps its small "Kahani ka example" note.
- Never invent customer reviews, sales numbers, "sirf aaj" discounts or fake urgency. Never show the WhatsApp number.

## Keep it safe for the account
- No real people, celebrities, politicians, brands, film dialogues, song lyrics or known characters. Only the cast below.
- Stories with students stay innocent in the caption too. No hook that hints at a secret between a teacher or other adult and a student, and never #teacherstudent. Say the funny part plainly.
- No jokes about religion, caste, skin colour, body weight, disability or gender. Turbans and faith are never the joke. Friends can tease about ego, homework, chai, phones, business.
- No beef (do not use burger clips). No alcohol, smoking, gambling, violence, or romance between the school characters (they are children). In stories with children, a parent agrees before anything is bought.
- Do not repeat an idea. Read the names in `stories/` and `shows/` and `ideas.md` first, and add yours to `ideas.md`.

## Plan A: how to write a story that people finish
22 to 30 seconds, 8 to 10 scenes, one line per scene, 4 to 10 words per line. Hook in the first scene: the angriest, funniest or strangest moment. A "rewind" only if the story needs it, because it costs 3 seconds. One clear problem, one twist near the end, a joke after the solution. Sell in at most 2 scenes plus the last card. Mix the products: name on Google, templates, website. Bring back characters people comment on. End with a question or a "Part 2" when the story deserves one.

Six stories a day must feel like six different videos. In one day use at least 4 different settings or casts (school, home, shop, street, office), at most 2 parts of a running series such as Rahul, and spread the products: about 2 name on Google, 2 templates, 2 website, app or game. Vary the first shot too: a shout, a question, a strange object, a phone message, silence. Render each story on its own, one after the other; six take about an hour.

`text` is what is spoken: simple Hindi in **Devanagari**, numbers and English words written as they sound (नौ सौ निन्यानवे रुपये, वेबसाइट, अल्फ़ा एफ़ एफ़ डॉट इन). `cap` is the caption: the same line in Roman letters, `|` splits it into screens, `*word*` is highlighted, one emoji at most. Keep each caption screen under 28 letters.

```json
{"title":"Short name","tune":3,"scenes":[
 {"set":"school","cam":"close","music":"comic","label":"PART 1","shake":0.1,"flash":0.6,"fx":["boom",["ding",0.8]],
  "chars":[{"who":"rahul","at":"C","mood":"angry","act":"pointcam"}],
  "line":{"who":"rahul","text":"कल देखना!","cap":"*Kal* dekhna!"}}
]}
```
- **set**: `school` (setOpts board, board2, board3), `room` (day), `night`, `home`, `shop` (setOpts sign), `street` (setOpts sign), `studio` (brand background, for the end card)
- **cam**: `close`, `mid`, `low` (one person), `two` (use at L and R), `wide`, `crowd`, `title` (end card). `move`: in, out, left, right. `focus`: a name, for close shots when that person is not first.
- **who**: children `rahul` (hero), `vicky` (teases), `golu` (funny friend, glasses), `simran`, `anu`, `bobby` (smart small kid). Adults `uncle` (shopkeeper, father), `papa`, `aunty`, `priya` (customer), `harjeet` (turban, cheerful), `sir` (teacher), `boss`. Voices only: `narrator`, `promo` (female, for the product).
- **at**: C, L, R, LL, RR, BL, BR, BC, BLL, BRR (B is behind), or `[x,z]`. Extra: `z`, `ry`, `enter` (left, right, pop, drop), `shades` (true or "drop"), `then` {"at":0.5,"mood":..,"act":..} to change mid scene.
- **mood**: happy angry sad shock smug laugh sleepy scared think proud tease cry love neutral
- **act**: idle point (dir 1 or -1) pointup pointcam pointdown crossed handshead phone showphone celebrate wave hips belly namaste facepalm shrug fist chin
- **music**: comic tense sad lullaby panic beat win filmy none. It carries on until a scene names another one, so always name it when the mood changes.
- **fx**: boom thud pop ding sparkle buzz whoosh scratch wrong tick laugh, or [name, seconds]
- **words**: big comic words like ["HA","HA"], `rewind`: true for a flashback, `post`: extra seconds at the end, `lines`: several lines in one scene (each may have `gap`)
- **overlay**: `{"type":"msg","from":"Simran","text":"..","time":"9:02"}` or `"msgs":[[name,text],..]`; `{"type":"reel"}` our ₹999 reel on a phone; `{"type":"site","page":"name"}` or `"website"`; `{"type":"clip","clip":"supercar-showroom-play"}`; `{"type":"text","emoji":"🔍","title":"a|b","sub":".."}`; `{"type":"ok","title":"Order|ho gaya!"}`; `{"type":"result","query":"..","title":"..","desc":".."}`; `{"type":"title","title":"Part 2","sub":".."}`; `{"type":"cta","title":"..","price":".."}`. Phone overlays may have `head` (a line on top).
- Last scene: `studio`, `title`, one character with `pointdown`, overlay `cta`, a `promo` line, `"post":0.9`.

## Plan C
Same tool, 18 to 25 seconds, 6 or 7 scenes: a character with a real business problem, three simple steps, a happy ending, the end card "Order: Link in bio 👇". Over a week use website about 7 times, app 4, game 3.

## Plan B
2 a day, both made with `build.py`. No plain showcases (`show.py`), they lose 9 of 10 viewers in 3 seconds. The recipe that worked (b012, 397 views): somebody makes a big claim at home ("Maine laal gaadi le li!"), everybody runs, and then it is a website on the phone (overlay `clip`). The template must be the surprise of the joke. 16 to 24 seconds, end card ₹99 + GST.

## Templates: a different one every time
Karan has 100+ templates and people kept seeing the same car, shoes and coaching centre. So:
- **Never use a template that is in `templates-used.md` with a date in the last 14 days.** After making a video, add a line there: date, template, video id. This counts for Instagram and YouTube together.
- `supercar`, `custom-shoe`, `restaurant`, `education` (coaching), `sofa` and `furniture` rest until 20 January 2027.
- Clips to use, `NAME-play`, about 3.4 seconds each. Look at the clip before you write about it, and only claim what it shows:
  - `gold-jewellery-boutique` (a bridal book opens, pages turn, lamp goes on), `ethnic-fashion-store` (dark, then the light shows a red lehenga), `nail-art-studio` (nails change colour), `makeup-studio` (a lipstick shade is swiped on), `luxury-watch-showroom` (real time watch that glows in the dark)
  - `football-store` (tap to shoot, GOAL!), `fitness-brand` (every tap counts one rep), `smartphone-store` (phone changes colour), `kitchen-studio` (kitchen changes colour), `bakery-showroom` (press and hold to peek into the oven, "Strawberry Tart ₹180")
  - from before and rested: `luxury-fashion-runway` (3D clothes turn), `digital-banking-website` (3D card flips)
  - new on 28 December: `sunglasses-studio` (a lens moves over a wall of sunglasses and turns them golden)
  - new on 30 December: `denim-collection` (a denim jacket changes its wash: blue, dark, light, black)
  - filmed on 29 December, but the clips are not saved in this repository, so film them again with `record_demo.py` when their 14 days are over: `chocolate-boutique` (tap and the bar snaps in two), `pizza-experience` (the 90 second oven timer runs down), `motorcycle-showroom` (tap start, wait a second, then hold: headlight and rev counter), `space-explorer` (countdown, then LIFT OFF)
  - **Broken pictures on the site** (28 December: the demo page asks for `photos/undefined`), do not use until Karan has repaired them: `architecture-portfolio`, `bike-gear-store`, `camera-store`, `dream-house-experience`, `drone-showroom`, `luxury-handbag-store`, `luxury-suv-experience`, `real-estate-website`, `travel-adventure`
  - filmed on 30 December, also not saved here: `luxury-ring-collection` (press and hold, the box opens: green ring, "₹1,89,000"), `headphone-showroom` (play, sound bars jump, then noise cancelling on), `perfume-boutique` (tap to spray, a scent name floats up), `ice-cream-world` (tap for sprinkles). For the last two the page height must be 820, otherwise the spray and sprinkles are above the picture. Lines for T: `'luxury-ring-collection':(3.4,[(.4,'hold','.hold',0,2.4)])`, `'headphone-showroom':(3.6,[(.4,'tap','.go',0),(1.9,'tap','.anc',0)])`, and add `,820` after the list of `perfume-boutique` and `ice-cream-world`
  - filmed on 31 December, also not saved here: `smartwatch-store` (tap changes the face, the heart rate number moves), `sandal-showroom` (dark, one switch and the sun comes), `classic-car-museum` (a torch finds old cars in the dark, then the lights go on), `music-studio` (play, sound bars jump). Lines for T: `'smartwatch-store':(3.8,[(.9,'tap','.go',0),(2.3,'tap','.go',0)],740)`, `'sandal-showroom':(3.4,[(.9,'tap','.switch',0)])`, `'classic-car-museum':(3.4,[(.2,'drag','.play-box',0,1.7),(2.0,'tap','.lights',0)])`; `music-studio` is already in T
  - filmed on 1 January, also not saved here: `basketball-world` (tap to shoot, the ball flies, "GOAL!"), `diamond-jewellery-store` (a light moves over a diamond ring, then the showroom lights go on), `mens-formal-wear` (a suit book opens, desk lamp, pages turn), `cycling-studio` (tap fast, the speed climbs to 52 km/h). Lines for T: `'basketball-world':(3.6,[(.4,'tap','.go',0),(2.0,'tap','.go',0)])`, `'diamond-jewellery-store':(3.6,[(.2,'drag','.play-box',0,2.1),(2.5,'tap','.lights',0)])`, `'mens-formal-wear':(3.6,[(.4,'tap','.turn',0),(1.5,'tap','.lamp-btn',0),(2.5,'tap','.turn',0)],700)`. For `cycling-studio` the clock must stand still between the pictures, otherwise the speed stays at 2: put `pg.clock.pause_at(pg.evaluate('Date.now()')/1000+1)` just before the line with `d=f'fr/{n}'`, and tap 6 times a second.
  - filmed on 2 January's reels, also not saved here: `laptop-showroom` ("Battery life?", the laptop answers, its green text is hard to read), `luxury-bedroom-design` (bedside lamp on and off), `gaming-universe` (controller, the buttons change colour), `digital-art-gallery` (torch in the dark, then the lights). Lines for T: `'laptop-showroom':(4.0,[(.4,'tap','.chip',1)],740)`, `'luxury-bedroom-design':(3.4,[(.9,'tap','.switch',0),(2.4,'tap','.switch',0)])`, `'gaming-universe':(3.6,[(.3,'tap','.mode',1),(1.3,'tap','.mode',2),(2.3,'tap','.mode',0)])`, `'digital-art-gallery':(3.6,[(.2,'drag','.play-box',0,2.1),(2.5,'tap','.lights',0)])`
  - not shown yet, film test worked on 1 January: `smart-home-store` (a switch lights the kitchen) `'smart-home-store':(3.4,[(.9,'tap','.switch',0)])`, `beverage-brand` (crack open, bubbles) `'beverage-brand':(3.4,[(.5,'tap','.go',0),(1.8,'tap','.go',0)],820)`
  - filmed on 1 January for YouTube, saved here: `haircare-store` (tap SPRAY, a fine mist, names of oils float up)
  - **do not use** `hoodie-customization-studio`: the face of the man in the picture changes colour together with the hoodie. Karan should repair it first
  - do not film the countdown of `esports-arena`: the numbers get mixed up in the film. Film in `/tmp`, not in `/mnt/files`, it is faster
- More templates can be filmed with `record_demo.py` (read its first lines). The full list is on alphaff.in/templates.
- What a ₹99 template is: a ready one page website that the buyer opens and edits. It shows products and has the special moving part. **It does not take payments or orders by itself**, so no "order aa gaya" from a template. For orders the customer asks for a full website.

## Captions
Hinglish, warm and funny, first line works as a hook. Ask one easy question that gets comments. Product and "link in bio (alphaff.in)". For ₹999 add "Google ko page dikhane mein kuch din se kuch hafte lagte hain." 5 to 8 hashtags that fit, not the same set every time. Every caption's first line must be different from all earlier ones: the poster uses it to avoid posting twice.

## plan.json
```json
[{"date":"2026-12-24","hour":6,"plan":"B","id":"b006-x","thumb_ms":1500,"caption":"..."}]
```
Hours 6 to 15 (India time), one reel each. Order: 6 A, 7 A, 8 C, 9 A, 10 B, 11 A, 12 A, 13 C, 14 A, 15 B. Put the running series (Rahul) at 7, and the strongest new story at 11.

## YouTube Shorts (channel @alphaapkstore, 2 a day: 6 PM and 6 AM India time)
The channel is there to sell two things: **name on Google (₹999)** and **templates (₹99 + GST)**. Of the two daily Shorts one is for each. Made with `build.py` like the stories, same rules, and even pickier: only the two best ideas of the day.
- **Name on Google**: start from something everybody has felt. Somebody searches a name and finds a stranger, nobody, or too much. Examples: y001 (friends search themselves), y002 (wife finds another Chaman Lal with two wives).
- **Templates**: the big claim that turns out to be a website, or a family secret on a phone. Example: y003 (papa brings home gold). Always a template that was not used in the last 14 days.
- An Instagram story that did really well (over 300 views and skip under 30%) may be made again for YouTube instead of a new one, once, with the ending changed as below. Used so far: a002.
- **Links in a Short's description and comments cannot be tapped**, and there is no "link in bio". So never say or write "link in bio". Say "अल्फ़ा एफ़ एफ़ डॉट इन" in the pitch, keep `"tag":"alphaff.in"`, and end with a `cta` card that has `"pill":"alphaff.in"` and a `price` text of its own (without `price` it writes "Link in bio").
- 18 to 32 seconds. No PART numbers: every Short must work for somebody who has never seen the channel.
- Ids start with `y`: y004, y005 and so on. Add the ideas to `ideas.md`.
- **Title**: up to 70 letters, Hinglish, the hook as a question or shock, one emoji, `#shorts` at the end. **Description**: one funny line, one question, then the product with its full address, the honest line for ₹999 ("Google ko page dikhane mein kuch din se kuch hafte lagte hain"), 5 or 6 hashtags. Category 23 (comedy). Not made for kids: the videos are for adults who own a name or a shop.
- Uploading: `yt_upload.md`.

**Numbers of the Shorts (1 January 2027, 13 public):** "Tumhari DO biwiyan hain?!" 1,980 views, "Aap to MAR CHUKE ho!" 1,388, "beti ka HAATH" 1,353 (most likes, 14), "PEHCHANA MUJHE" 1,264, papa's SONA 1,259, "CHARGER kisne nikala" 1,246. The four newest stopped low: baraat 222, daal 164, jeans 43, khatra 18. What the good ones share: one shocking sentence about papa that is understood without the story. All before y014 were plain stories, so compare the magic Shorts (y014, y015) with these.

### Best quality and monetisation (Karan's wish, 31 December 2026)
Karan wants the channel to earn from YouTube as well.
- `build.py` saves every id that starts with `y` in higher quality (about 11 Mbit/s instead of 3 to 5). Upload that file as it is, never compress it again. A 30 second Short is about 40 MB. Only if an upload is refused because of its size, make a copy with `-crf 20` and tell Karan.
- YouTube does not pay channels whose videos feel mass-produced or interchangeable. So a new Short must differ from the last six in place, pair of characters, kind of trouble and ending. Check them in `yt_log.json` and `stories/` before writing.
- The story comes first: it must still be funny with the product taken out. Sell in one scene plus the end card.
- Two good Shorts beat more weak ones. If a finished one has a dull hook, a wrong face, cut off text or bad sound, repair it before uploading.
- Only our own stories, characters, voices and beats. Never clips or music of others.

### Magic tricks (Karan's wish, 31 December 2026)
Karan wants Shorts that work like short visual magic videos: something impossible happens in front of your eyes. From now on **every new Short is built around one impossible picture**, also the ones that sell. Example: `stories/y014-papa-phone-mein.json`.
- The trick must be understood without sound and be visible in the first 2 seconds. A new impossible thing every 4 to 5 seconds, each bigger than the last. Then the magic goes wrong, and the last picture leads back to the first.
- The product is part of the trick (something comes out of the website on the big phone, a name flies out). In the pitch say plainly what is really sold: a template cannot do magic.
- Think of our own tricks. Never copy a trick, video, name or face of a real creator, and never put a creator's name in a title or tag. Do not use the phone trick more than once a week.
- No tricks a child could copy and get hurt: fire, knives, electricity, heights, swallowing things.
- Tools, per scene: `"props":[{"type":"phone","at3":[1,0,0.4]}]`. Types: `phone` (giant open phone, a character can stand in it; `ripple`:[seconds], `off`: second or true, `on`, `bg`:[top colour, bottom colour], `w`, `h`), `samosa`, `gulab`, `ladoo`, `note`, `gift`, `burst` (sparks, `at` second). All take `s` (size), `show`:[from,to] and `keys`:[[second,{x,y,z,s,rx,ry,rz},"back" or "lin"],...].
- Characters take `keys` too (fly, shrink, grow, jump), `show`:[from,to], `small`, and `id` for a second copy of the same person. In a phone at x 1.0: `"at":[1.0,-0.55],"small":0.68`. `cam` may be [distance, height, look height], for person plus phone [18.5,3.2,2.75].
- New on 1 January (example y015): prop `bus` (`text` on its side, put it at z -2.9 on the street), `"look":{"shirt":"#c8324a","sweater":"#ffe3b0"}` with an own `id` gives a person other clothes or a knitted sweater, `sy` in `keys` stretches only the height, `"camKeys":[[second,[distance,height,look height]],...]` moves the camera, `"pitch":6` in a line makes a tiny voice and `-3` a big one. For a tiny person use `"small":0.3` and the camera [22,3,2.1], so that he stands above the caption.
- New props: write them in `src/engine.js` (PROPS), then run `bash build_engine.sh`.
