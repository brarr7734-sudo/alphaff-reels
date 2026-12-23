# alphaff reel studio

Makes the 10 daily reels for Instagram **@alphaforfacult**, which sells the services of **alphaff.in**. Owner: Karan (Punjab, India).

Every day has 10 reels: **6 Plan A** (animated Hindi stories), **2 Plan C** (website, app or game orders), **2 Plan B** (template showcases with an original beat). Karan chose this mix on 23 December 2026 because the stories bring the traffic.

What the first two days showed: stories got 122 to 538 views and 31 to 44% left in the first 3 seconds. The game reel (Plan C with characters) got 113. Plain template showcases got 8 to 35 views and 74 to 100% left in the first 3 seconds. Best so far: Rahul part 2 (school, friends, a jealous rival, the teacher's twist).

## Set up (new computer)
`cd studio && bash setup.sh` installs the tools and downloads the Hindi voice (Kokoro, Apache 2.0, free for business use). About 2 minutes. If the voice model is missing nothing can be spoken.

## Commands
- `python3 build.py stories/ID.json --still` makes `out/ID.jpg`, one picture per scene. **Always look at it first.**
- `python3 build.py stories/ID.json` makes `out/ID.mp4`. Slow: about 10 minutes for 40 seconds. Run it in the background and check on it. Never run two story builds at once, they share a file.
- `python3 show.py shows/ID.json --still` and then without `--still`: Plan B, about 2 minutes.
- `python3 publish.py plan.json` checks the plan and puts the reels in the posting queue.

## The goal is customers, not only views
Karan needs orders. On 23 December, 979 people saw the reels, 2 opened the profile and nobody tapped the link. So:
- **Talk to buyers.** Of the 6 stories, 4 have a business owner as the hero with a problem they know from daily life: shop, parlour, coaching centre, dhaba, garage, boutique, gym, property, freelancer. Cities as well as villages. The other 2 are for reach (Rahul and friends, family comedy).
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
35 to 45 seconds, 10 to 13 scenes, one line per scene, 4 to 10 words per line. Hook in the first scene: the angriest, funniest or strangest moment, then "rewind" to how it began. One clear problem, one twist near the end, a joke after the solution. Sell in at most 2 scenes plus the last card. Mix the products: name on Google, templates, website. Bring back characters people comment on. End with a question or a "Part 2" when the story deserves one.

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
Only 2 a day, so make them count. A showcase that opens on a phone with text loses almost everyone in 3 seconds. At least one of the two should be made with `build.py` instead: a character reacts first (surprise, a bet, an argument), then the template on the phone with overlay `clip`, then the end card with ₹99 + GST. 15 to 22 seconds.

For the plain showcase: 12 to 17 seconds. `clips/` holds the footage: NAME-hero (opening), NAME-play (the interactive part), NAME-shop (products). Look at a clip before you write about it, and only claim what it shows. Good ones without photos: streetwear-brand, custom-shoe-studio, sofa-showroom, modern-furniture-store, speaker-showroom, luxury-fashion-runway (3D objects that turn), digital-banking-website, personal-portfolio, beauty-salon-website (cards that flip). Do not use burger-experience.
```json
{"title":"..","bpm":132,"style":"phonk","seed":7,"key":0,"theme":["#14060a","#8c1020","#ff4a4a"],
 "hook":"Is website ka|*engine* start|hota hai 🔊",
 "shots":[{"clip":"supercar-showroom-hero","beats":5,"head":"Car showroom|*website*","tag":"Real photos"}]}
```
style: phonk, house, trap, lofi, bhangra. Change bpm, seed and key every time so no two reels sound the same. theme: dark background, glow, bright accent. A shot may have `from` (seconds into the clip) and `speed`. Vary the idea too: one template, "3 websites for X", "which one would you pick, 1 2 or 3?", before and after, one feature close up. End is always ₹99 + GST.

## Captions
Hinglish, warm and funny, first line works as a hook. Ask one easy question that gets comments. Product and "link in bio (alphaff.in)". For ₹999 add "Google ko page dikhane mein kuch din se kuch hafte lagte hain." 5 to 8 hashtags that fit, not the same set every time. Every caption's first line must be different from all earlier ones: the poster uses it to avoid posting twice.

## plan.json
```json
[{"date":"2026-12-24","hour":6,"plan":"B","id":"b006-x","thumb_ms":1500,"caption":"..."}]
```
Hours 6 to 15 (India time), one reel each. Order: 6 A, 7 A, 8 C, 9 A, 10 B, 11 A, 12 A, 13 C, 14 A, 15 B. Put the running series (Rahul) at 7, and the strongest new story at 11.
