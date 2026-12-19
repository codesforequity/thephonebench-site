#!/usr/bin/env python3
"""Build /blog advertorial pages for thephonebench.com.
Images are embedded as base64 webp data URIs because the GitHub push
path available here is text-only. og:image points at an existing asset.
"""
import base64, io, os
from PIL import Image

SITE = os.path.expanduser("~/workspace/thephonebench-site")
REC = os.path.expanduser("~/workspace/benched-app/marketing/blog-images")
REAL = os.path.expanduser("~/workspace/benched-app/marketing/real-screens")

_cache = {}
def img_uri(path, width=780, quality=66):
    key = (path, width)
    if key in _cache:
        return _cache[key]
    im = Image.open(path).convert("RGB")
    # center crop to 4:5 portrait for phone width
    target = 4/5
    if im.width/im.height < target:
        h = int(im.width/target); y=(im.height-h)//3
        im = im.crop((0,y,im.width,y+h))
    if im.width > width:
        im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=quality)
    uri = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
    _cache[key] = uri
    return uri

def rec(name):
    return img_uri(os.path.join(REC, name))

def real(name, width=520):
    return img_uri(os.path.join(REAL, name), width=width, quality=78)

CSS = """
:root{--bg:#F6F5F2;--raised:#FFFFFF;--inset:#EEEDE8;--ink:#1C1B19;--ink-2:#5E5B55;
--ink-3:#918D85;--line:#E2E0DA;--sage:#5F7D6A;--sage-soft:#DCE6DF;--amber:#B8862E;
--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
--sans:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",Helvetica,Arial,sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html,body{overflow-x:clip}
body{background:var(--bg);color:var(--ink);font-family:var(--sans);font-size:18px;
line-height:1.65;-webkit-font-smoothing:antialiased}
a{color:var(--sage)}
.topbar{border-bottom:1px solid var(--line);padding:18px 24px;display:flex;
justify-content:space-between;align-items:center;max-width:1100px;margin:0 auto}
.wordmark{font-weight:700;font-size:19px;color:var(--ink);text-decoration:none}
.wordmark span{color:var(--sage)}
.disclosure{font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--ink-3)}
.col{max-width:680px;margin:0 auto;padding:0 20px 110px}
.eyebrow{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;
color:var(--sage);margin:26px 0 12px}
h1{font-family:var(--serif);font-weight:400;font-size:clamp(32px,8.5vw,54px);
line-height:1.12;letter-spacing:-.01em;margin-bottom:18px}
.dek{font-size:19px;color:var(--ink-2);line-height:1.45;margin-bottom:16px}
.byline{font-size:14px;color:var(--ink-3);border-top:1px solid var(--line);
border-bottom:1px solid var(--line);padding:10px 0;margin-bottom:22px}
figure{margin:28px 0}
figure img{width:100%;height:auto;display:block;border-radius:18px;background:var(--inset)}
figure.phone img{max-width:340px;margin:0 auto;border-radius:36px}
figcaption{font-size:14px;color:var(--ink-2);text-align:center;margin-top:12px;line-height:1.45}
p{margin-bottom:22px}
h2{font-family:var(--serif);font-weight:400;font-size:30px;line-height:1.2;margin:42px 0 16px}
.pull{font-family:var(--serif);font-size:26px;line-height:1.35;color:var(--ink);
border-left:3px solid var(--sage);padding:4px 0 4px 22px;margin:36px 0}
.cta{background:var(--sage-soft);border:1px solid var(--line);border-radius:20px;
padding:28px 26px;margin:40px 0;text-align:center}
.cta h3{font-family:var(--serif);font-weight:400;font-size:26px;margin-bottom:10px}
.cta p{font-size:16px;color:var(--ink-2);margin-bottom:18px}
.cta .btn{display:inline-block;min-height:52px;background:var(--sage);color:#fff;font-weight:600;
text-decoration:none;border-radius:999px;padding:14px 28px;font-size:16px}
.cta .alt{display:block;margin-top:14px;font-size:15px}
.statrow{display:flex;gap:12px;flex-wrap:wrap;margin:30px 0}
.stat{flex:1 1 150px;background:var(--raised);border:1px solid var(--line);
border-radius:16px;padding:18px;text-align:center}
.stat b{font-family:var(--serif);font-weight:400;font-size:30px;display:block}
.stat span{font-size:13.5px;color:var(--ink-2)}
ol.signs{list-style:none;counter-reset:sign}
ol.signs li{counter-increment:sign;margin-bottom:8px}
ol.signs h2::before{content:counter(sign) ". ";color:var(--sage)}
.more{border-top:1px solid var(--line);margin-top:56px;padding-top:28px}
.more h3{font-size:13px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;
color:var(--ink-3);margin-bottom:16px}
.more a{display:block;font-family:var(--serif);font-size:21px;color:var(--ink);
text-decoration:none;padding:12px 0;border-bottom:1px solid var(--line)}
.more a:hover{color:var(--sage)}
footer{border-top:1px solid var(--line);padding:30px 22px 110px;text-align:center;
font-size:14px;color:var(--ink-3)}
.sticky{position:fixed;left:0;right:0;bottom:0;background:rgba(246,245,242,.94);
border-top:1px solid var(--line);padding:12px 18px;display:flex;gap:12px;
align-items:center;justify-content:center;backdrop-filter:blur(8px);z-index:10}
.sticky span{font-size:15px;font-weight:600}
.sticky a{min-height:48px;display:inline-flex;align-items:center;background:var(--sage);color:#fff;font-weight:600;text-decoration:none;
border-radius:999px;padding:11px 22px;font-size:15px;white-space:nowrap;
animation:benchpop 2.2s ease-in-out infinite;transform-origin:center}
@keyframes benchpop{0%,100%{transform:scale(1)}8%{transform:scale(1.06) rotate(-1deg)}
16%{transform:scale(1.02) rotate(1deg)}24%{transform:scale(1.07)}32%{transform:scale(1)}}
@media(prefers-reduced-motion:reduce){.sticky a{animation:none}}
@media(max-width:560px){.sticky span{display:none}.sticky a{flex:1;text-align:center}}
.card{display:block;text-decoration:none;color:var(--ink);background:var(--raised);
border:1px solid var(--line);border-radius:20px;overflow:hidden;margin-bottom:26px}
.card img{width:100%;height:auto;display:block;aspect-ratio:4/5;object-fit:cover}
.card .pad{padding:22px 24px 26px}
.card h2{margin:0 0 8px;font-size:27px}
.card p{color:var(--ink-2);font-size:16.5px;margin:0}
.card .meta{font-size:13px;color:var(--ink-3);margin-top:14px}
"""

CTA_MID = """
<div class="cta">
  <h3>Want to try it?</h3>
  <p>The Bench is normally $49. Right now we are sending them free to people who will tell us honestly how it goes. No catch, we just want the feedback.</p>
  <a class="btn" href="https://www.instagram.com/phonebench/">DM @phonebench for a free Bench</a>
  <a class="alt" href="https://thephonebench.com/#free-bench">No Instagram? Request one by email</a>
</div>
"""

CTA_END = """
<div class="cta">
  <h3>Bench your phone. Get your life back.</h3>
  <p>Make your smartphone dumb when you need it to be. DM us and we will send you a Bench free in exchange for honest feedback. It is normally $49, once, no subscription.</p>
  <a class="btn" href="https://www.instagram.com/phonebench/">DM @phonebench for a free Bench</a>
  <a class="alt" href="https://thephonebench.com/#free-bench">Or request one by email</a>
</div>
"""

def fig(uri, caption, cls=""):
    return f'<figure class="{cls}"><img src="{uri}" alt="{caption}" loading="lazy"><figcaption>{caption}</figcaption></figure>'

def page(slug, title, desc, eyebrow, h1, dek, read_mins, body, more):
    more_html = "".join(f'<a href="{s}.html">{t}</a>' for s, t in more)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Benched</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="article">
<meta property="og:url" content="https://thephonebench.com/blog/{slug}.html">
<meta property="og:image" content="https://thephonebench.com/assets/bench-wide.webp">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%235F7D6A'/%3E%3Ccircle cx='32' cy='32' r='11' fill='%23F6F5F2'/%3E%3C/svg%3E">
<style>{CSS}</style>
</head>
<body>
<div class="topbar">
  <a class="wordmark" href="https://thephonebench.com/">Benched<span>.</span></a>
  <span class="disclosure">Advertisement</span>
</div>
<main class="col">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="dek">{dek}</p>
  <p class="byline">From the Benched team &middot; {read_mins} min read</p>
{body}
{CTA_END}
  <div class="more"><h3>Keep reading</h3>{more_html}</div>
</main>
<footer>Benched. Make your smartphone dumb when you need it to be.<br>
<a href="https://thephonebench.com/">thephonebench.com</a> &middot; <a href="https://www.instagram.com/phonebench/">@phonebench</a></footer>
<div class="sticky"><span>Free Bench, in exchange for honest feedback.</span>
<a href="https://www.instagram.com/phonebench/">DM @phonebench for a FREE Bench</a></div>
</body>
</html>
"""
    path = os.path.join(SITE, "blog", slug + ".html")
    with open(path, "w") as f:
        f.write(html)
    print(slug, len(html) // 1024, "KB")
    return slug, title

# ---------------------------------------------------------------- article 1
def article1(more):
    body = f"""
<p>I did not lose her to another man. I lost her to a rectangle.</p>
<p>She did not leave during a fight. That is the part that took me months to understand. There was no slammed door, no last straw I could point to. She left quietly, the way people leave a room where nobody is talking to them.</p>
<p>When I finally asked what happened, she said a sentence I have not been able to shake: "I got tired of competing with your phone, and I was losing."</p>
{fig(rec("a1-dinner-phubbing.jpg"), "She is mid-sentence. He is mid-scroll.")}
<h2>I was there. I just was not there.</h2>
<p>Here is the honest inventory. Phone face up on the table at dinner, just in case. Phone in my hand on the couch while she told me about her day, nodding at the right moments, reading none of it. Phone on the nightstand, last thing at night, first thing in the morning. She would start a sentence, watch my eyes drop, and finish it to the top of my head.</p>
<p>I told myself I was not addicted. I checked it the way everyone checks it. Which turns out to be about 144 times a day for the average person. I was not special. I was average, and average was enough to make the person across from me feel alone.</p>
<div class="pull">"I got tired of competing with your phone, and I was losing."</div>
<h2>The fixes that do not fix it</h2>
<p>I tried the obvious things before she left, mostly to prove I could. Screen Time limits, which I overrode with one tap and a passcode I obviously knew. Deleting the apps, which lasted until the weekend. Grayscale mode, which made everything ugly and changed nothing. A flip phone in a drawer that I never once carried.</p>
<p>The problem with every software fix is that the same person who set the limit can unset it, in the exact moment they least want to keep it. Willpower is a terrible lock when you hold the key. Here is where it gets interesting.</p>
{fig(rec("a1-couch-nodding.jpg"), "Nodding at the right moments. Reading none of it.")}
{CTA_MID}
<h2>What actually worked was a physical object</h2>
<p>A friend showed me a Bench. It is a plain matte black object, about the size of a credit card, that lives in a drawer or a tray by the door. You tap your phone to it and the distracting apps sit out. Calls, maps, camera and wallet still work. The feeds do not. To get them back you tap the Bench again, which means getting up and walking to where you left it.</p>
<p>That walk is the whole product. There is no button on the phone to cheat with, no passcode to type half asleep. The decision you made at 7pm, when you were thinking clearly, still holds at 9pm when you are not.</p>
{fig(rec("a1-tap-tray.jpg"), "One tap at the door. The feeds sit out until you tap again.")}
{fig(real("lockscreen-real.png"), "Your phone is benched. The timer counts the time you are getting back.", "phone")}
<h2>Dinner, the second time around</h2>
<p>I am not going to pretend a small black rectangle saved a relationship. She had already made her decision, and she was right to. What it changed was the next hundred dinners. Phone tapped, face down, conversation finished. Boredom came back, and boredom turned out to be where the good talk lives.</p>
{fig(rec("a1-dinner-present.jpg"), "Phone face down. Conversation finished.")}
<p>If someone you love has started finishing their sentences to the top of your head, you already know. The fix is not trying harder. It is making the phone boring on purpose, before dinner, with one tap.</p>
"""
    return page(
        "why-my-girlfriend-broke-up-with-me",
        "She Stopped Competing With My Phone",
        "She got tired of competing with my phone, and she was losing. A story about phubbing, failed Screen Time limits, and the physical tap that finally worked.",
        "Relationships", "She stopped competing with my phone",
        "I checked my phone 144 times a day and called it normal. Here is what finally broke the habit, one relationship too late.",
        4, body, more)

# ---------------------------------------------------------------- article 2
def article2(more):
    body = f"""
<p>My son is four. Last month I watched him pick up a wooden block, hold it to his ear, then stare at it and swipe his thumb across it, over and over, with the exact glazed expression I make on the couch. He was not playing phone. He was playing me.</p>
<p>Kids do not do what we say. They do what we do, at 144 checks a day, in every spare second. I had been asking how he turned out like this. The answer was sitting in my hand.</p>
{fig(rec("a2-kid-mirror.jpg"), "He was not playing phone. He was playing me.")}
<h2>The mistake every parent makes in the car</h2>
<p>Every parent knows the car ride move. Hand the phone back so they can draw, or watch one thing, and get ten quiet minutes. Then a notification lands, a small thumb taps it, and suddenly your kid is three videos deep in content you never approved, while you are driving and cannot do a thing about it.</p>
<p>But that is not even the worst part. The drawing was fine. The feed was the problem. What I wanted was a phone that could be one app and nothing else, without a settings maze or a passcode my kid would memorize by Tuesday.</p>
{fig(rec("a2-car-backseat.jpg"), "Ten quiet minutes, until a notification lands.")}
<div class="pull">He was not playing phone. He was playing me.</div>
{CTA_MID}
<h2>Bench it before you hand it over</h2>
<p>Now the routine is one tap. Before the phone goes into the back seat, I tap it to the Bench from my bag. The drawing app stays. The video feed, the games with ads, the notifications that lead somewhere else, all sit out. If he taps one, he gets a plain screen that says the phone is benched, and he shrugs and goes back to drawing. When we arrive, I tap again and my phone is mine.</p>
{fig(real("shield-real.png"), "Benched right now. The exact screen he sees, and shrugs at.", "phone")}
<p>The same tap works at home. Bench the phone at the door and the evening changes shape. Blocks get built. Towers fall down. Nobody is half watching a feed while pretending to watch the tower.</p>
{fig(rec("a2-floor-blocks.jpg"), "Blocks get built. Towers fall down. Nobody is half watching.")}
<h2>What he mirrors now</h2>
<p>I will not claim he never swipes a wooden block anymore. But more often he mirrors the other thing: phone face down, dad on the floor, full attention on a tower that is definitely going to fall. That is the version of me I would like him to copy.</p>
{fig(rec("a2-bench-before-handover.jpg"), "Bench it before it goes into the back seat.")}
<p>If you have caught your kid imitating your scroll face, you do not need a lecture. You need the phone to sit out for an hour, on purpose, with one tap.</p>
"""
    return page(
        "how-did-my-kid-turn-out-like-this",
        "How Did My Kid Turn Out Like This?",
        "My four year old started swiping a wooden block with my exact scroll face. On kids mirroring our phone habits, and benching the phone before you hand it over.",
        "Parenting", "How did my kid turn out like this?",
        "The habit your kid is copying that nobody talks about, and the one mistake every parent makes with the back seat phone.",
        4, body, more)

# ---------------------------------------------------------------- article 3
def article3(more):
    body = f"""
<p>I have deleted Instagram fourteen times. I counted once, in a notes app, which is exactly the kind of thing you do at 1am when you are supposed to be asleep. Deleted it on a Sunday night full of resolve. Reinstalled it by Thursday, usually for a reason that sounded legitimate. A friend sent a reel. Someone's birthday photos. Work, somehow.</p>
<p>Fourteen deletions, fourteen reinstalls. The app was never the problem. The door was.</p>
{fig(rec("a3-delete-1am.jpg"), "Deletion number fourteen. 1am, full of resolve.")}
<h2>The real reason it never works. It is not your discipline.</h2>
<p>Screen Time asks the fox to lock the henhouse. You set a limit in a moment of clarity, then the limit expires in a moment of weakness, and the phone politely asks if you would like fifteen more minutes. You would. You always would. The passcode is your birthday. The override is one tap. It is not a wall, it is a speed bump with a snooze button.</p>
<p>Deleting apps is the same trick in a different costume. The account still exists. The browser still works. Reinstalling takes eleven seconds and no one ever finds out. Every software fix fails for the same reason: the person who wants out is the person holding the key.</p>
<div class="pull">Every software fix fails for the same reason: the person who wants out is holding the key.</div>
{fig(rec("a3-override.jpg"), "Fifteen more minutes? You would. You always would.")}
{CTA_MID}
<h2>Friction beats willpower</h2>
<p>Here is where it gets interesting. What finally worked was embarrassingly physical. A Bench is a plain matte black object the size of a credit card that lives in my desk drawer. I tap my phone to it in the morning and the distracting apps sit out. Calls, maps, camera and banking stay open, because life still happens. Instagram simply is not available, and there is no button on the phone that changes that.</p>
<p>To unbench, I tap the Bench again. That means standing up, walking to the drawer, and making the decision with my whole body instead of one thumb. Most days, by the time I get there, I realize I did not actually want anything. I wanted a break. There is a difference.</p>
{fig(rec("a3-desk-drawer-tap.jpg"), "Tap in the morning. The drawer holds the decision all day.")}
<h2>Deletion number fifteen never happened</h2>
<p>The apps are still on my phone. That is the point. I do not need them gone forever, I need them gone during work, dinner and the last hour before bed. Stricter than Screen Time, looser than a flip phone. The phone stays smart. It just sits out when I tell it to, and it cannot talk me out of it.</p>
{fig(real("shield-real.png"), "Benched right now. No snooze button, no passcode, no negotiation.", "phone")}
{fig(rec("a3-deep-work.jpg"), "The apps are still on the phone. They just sit out.")}
<p>If you are on deletion number nine, or fourteen, the problem is not your discipline. It is that every lock you have tried opens from the inside.</p>
"""
    return page(
        "i-deleted-instagram-14-times",
        "I Deleted Instagram 14 Times. It Never Worked.",
        "Fourteen deletions, fourteen reinstalls. Why Screen Time and deleting apps always fail, and why a physical tap with no cheat button finally stuck.",
        "Focus", "I deleted Instagram 14 times. It never worked.",
        "Screen Time has a cheat button, and that is not an accident. The real reason deleting apps never works, and the mechanism that does.",
        4, body, more)

# ---------------------------------------------------------------- article 4
def article4(more):
    body = f"""
<p>Nobody wakes up one day and decides to give their phone six hours. It happens in thirty second pieces, 144 times a day, until the pieces are the day. Here are the five signs it has already happened to you, and the one change that reverses all five.</p>
{fig(rec("a4-morning-reach.jpg"), "Before water. Before light. Before a thought of your own.")}
<ol class="signs">
<li><h2>You check it before your feet hit the floor</h2>
<p>89% of people check their phone within 10 minutes of waking up, according to Reviews.org. For most of us it is closer to 10 seconds. Before water, before light, before a single thought of your own, the feed tells you what to care about. The day starts on defense.</p>
</li>
<li><h2>It sits on the table at every meal</h2>
<p>Face up, just in case. Face down counts too, everyone at the table knows what the buzz means. The people across from you have learned to pause mid sentence while you glance. They have stopped mentioning it, which is worse.</p>
{fig(rec("a4-table-buzz.jpg"), "Everyone at the table knows what the buzz means.")}</li>
<li><h2>You open it without deciding to</h2>
<p>You picked it up to check the weather. Twenty minutes later you know three strangers' opinions and nothing about the weather. The reach is automatic now, a reflex with a home screen. If you cannot remember deciding, you did not decide.</p>
{fig(rec("a4-auto-open.jpg"), "Picked it up for the weather. Still does not know the weather.")}</li>
{CTA_MID}
<li><h2>It is the last thing you see at night</h2>
<p>The feed never ends, so the day ends whenever exhaustion wins. One more video becomes an hour, and the sleep you traded was the good kind. Tomorrow starts tired, which makes the morning check even more automatic. The loop feeds itself.</p>
{fig(rec("a4-night-scroll.jpg"), "One more video becomes an hour.")}
</li>
<li><h2>Conversations feel like interruptions</h2>
<p>This is the quiet one. Someone starts talking and a small part of you is annoyed, because you were mid scroll. The people in the room have become the notification you swipe away. When real life feels like the interruption, the phone is not a tool anymore. It is the main event.</p>
{fig(rec("a4-conversation.jpg"), "Real life, treated like the interruption.")}</li>
</ol>
<div class="pull">When real life feels like the interruption, the phone is the main event.</div>
<h2>The one change that reverses all five</h2>
<p>But that is not even the best part. Every sign above has the same root: the distracting apps are always one thumb tap away, and willpower loses to convenience 144 times a day. So remove the tap. A Bench is a plain matte black object, credit card size, that lives in a drawer or tray. Tap your phone to it and the feeds sit out. Calls, maps, camera and wallet stay open. Tap again when you want them back, which means walking to the Bench on purpose.</p>
{fig(rec("a1-tap-tray.jpg"), "One tap at the door reverses all five.")}
<p>Bench it before bed and sign four dies. Bench it at the door and signs two and five die. Bench it the night before and your morning starts with your own thoughts. One object, five signs, gone in the order you choose.</p>
"""
    return page(
        "5-signs-your-phone-is-stealing-your-life",
        "5 Signs Your Phone Is Stealing Your Life",
        "144 checks a day, the morning reach, the phone on the table. Five signs your phone has become the main event, and the one tap that reverses all five.",
        "Listicle", "5 signs your phone is stealing your life",
        "It happens in thirty second pieces, 144 times a day. Five signs, the mistakes keeping them that way, and the one change that reverses all five.",
        5, body, more)

# ---------------------------------------------------------------- article 5
def article5(more):
    body = f"""
<p>Six hours a day does not sound like a crisis. It sounds like background noise, the cost of modern life. So do the math out loud, slowly, the way nobody ever does.</p>
<div class="statrow">
  <div class="stat"><b>6 hrs</b><span>a day on your phone</span></div>
  <div class="stat"><b>91 days</b><span>a year, gone</span></div>
  <div class="stat"><b>2.5 yrs</b><span>every decade</span></div>
  <div class="stat"><b>20 yrs</b><span>of an 80 year life</span></div>
</div>
<p>Six hours a day is 91 full days a year. Not waking days, full twenty four hour days, three months of every year spent looking at a rectangle. Across a decade it is two and a half years. Across an 80 year life, twenty years. A quarter of everything, traded in thirty second pieces so small you never felt a single one leave.</p>
{fig(rec("a5-reading.jpg"), "91 days is every book on your nightstand, twice.")}
<h2>What 91 days actually buys</h2>
<p>Ninety one days is a language, learned properly. It is a marathon, trained for and run. It is every book on your nightstand, twice. It is learning the instrument in the corner, cooking your way through one great cookbook, or simply being at dinner, fully, for a year of dinners.</p>
<p>You do not need all of it back. Nobody is asking for a cabin in the woods. Take back two hours a day and that is a month a year. Take back the last hour before bed and the first hour after waking, and watch what happens to your sleep and your mornings.</p>
<div class="pull">A quarter of everything, traded in thirty second pieces so small you never felt one leave.</div>
{CTA_MID}
<h2>The math only changes with friction</h2>
<p>Here is where it gets interesting, and uncomfortable. You already knew the numbers were bad, roughly, and it changed nothing, because knowing is not a mechanism. Screen Time reports are just guilt with a chart. The hours come back when the feed is physically harder to reach than the life around it.</p>
<p>That is what a Bench does. It is a plain matte black object, the size of a credit card, that lives where you decide: desk drawer, entry tray, gym bag. Tap your phone to it and the distracting apps sit out while calls, maps, camera and wallet stay open. The lock screen shows a timer counting up, your time back, accumulating in real time.</p>
{fig(real("lockscreen-real.png"), "Your time back, counting up while the apps sit out.", "phone")}
{fig(rec("a3-deep-work.jpg"), "Two hours back a day is a month a year.")}
<h2>Start with one hour</h2>
<p>Bench the phone for dinner tonight. One hour, one tap, phone face down. Notice how long the hour feels, and how much fits inside it. Then do the math again, in the other direction. Six hours a day is 91 days a year. One hour back is 15 days. That is a vacation, hiding in your evenings.</p>
{fig(rec("a5-hour-dinner.jpg"), "One hour back is 15 days a year. Start with dinner.")}
"""
    return page(
        "six-hours-a-day-is-91-days-a-year",
        "Six Hours a Day Is 91 Days a Year",
        "Six hours a day on your phone is 91 days a year, 2.5 years a decade, 20 years of an 80 year life. The math nobody does out loud, and how to take it back.",
        "The math", "Six hours a day is 91 days a year",
        "91 days a year. 2.5 years a decade. 20 years of an 80 year life, traded in thirty second pieces. Do the math out loud, slowly.",
        4, body, more)

# ---------------------------------------------------------------- index
ARTICLES = [
    ("why-my-girlfriend-broke-up-with-me", "She stopped competing with my phone",
     "There was no fight. She just got tired of competing with my phone, and she was losing.",
     "a1-dinner-phubbing.jpg", "4 min read"),
    ("how-did-my-kid-turn-out-like-this", "How did my kid turn out like this?",
     "He picked up a wooden block and started swiping it. He was not playing phone. He was playing me.",
     "a2-kid-mirror.jpg", "4 min read"),
    ("i-deleted-instagram-14-times", "I deleted Instagram 14 times. It never worked.",
     "Fourteen deletions, fourteen reinstalls. The app was never the problem. The door was.",
     "a3-delete-1am.jpg", "4 min read"),
    ("5-signs-your-phone-is-stealing-your-life", "5 signs your phone is stealing your life",
     "It happens in thirty second pieces, 144 times a day, until the pieces are the day.",
     "a4-morning-reach.jpg", "5 min read"),
    ("six-hours-a-day-is-91-days-a-year", "Six hours a day is 91 days a year",
     "Do the math out loud, slowly, the way nobody ever does.",
     "a5-reading.jpg", "4 min read"),
]

def index():
    cards = ""
    for slug, title, dek, image, meta in ARTICLES:
        cards += f"""
<a class="card" href="{slug}.html">
  <img src="{rec(image)}" alt="{title}" loading="lazy">
  <div class="pad"><h2>{title}</h2><p>{dek}</p><p class="meta">{meta}</p></div>
</a>"""
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Stories | Benched</title>
<meta name="description" content="Stories about phones, presence and getting your time back, from the team behind the Bench.">
<meta property="og:title" content="Stories | Benched">
<meta property="og:description" content="Stories about phones, presence and getting your time back.">
<meta property="og:type" content="website">
<meta property="og:url" content="https://thephonebench.com/blog/">
<meta property="og:image" content="https://thephonebench.com/assets/bench-wide.webp">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%235F7D6A'/%3E%3Ccircle cx='32' cy='32' r='11' fill='%23F6F5F2'/%3E%3C/svg%3E">
<style>{CSS}</style>
</head>
<body>
<div class="topbar">
  <a class="wordmark" href="https://thephonebench.com/">Benched<span>.</span></a>
  <span class="disclosure">Advertisement</span>
</div>
<main class="col">
  <p class="eyebrow">Stories</p>
  <h1>Your phone is stealing your life in thirty second pieces.</h1>
  <p class="dek">Five stories about presence, parenting, failed app deletions, and the math nobody does out loud.</p>
{cards}
{CTA_END}
</main>
<footer>Benched. Make your smartphone dumb when you need it to be.<br>
<a href="https://thephonebench.com/">thephonebench.com</a> &middot; <a href="https://www.instagram.com/phonebench/">@phonebench</a></footer>
<div class="sticky"><span>Free Bench, in exchange for honest feedback.</span>
<a href="https://www.instagram.com/phonebench/">DM @phonebench for a FREE Bench</a></div>
</body>
</html>
"""
    path = os.path.join(SITE, "blog", "index.html")
    with open(path, "w") as f:
        f.write(html)
    print("index", len(html) // 1024, "KB")

if __name__ == "__main__":
    titles = {slug: title for slug, title, *_ in ARTICLES}
    def more_for(slug):
        return [(s, titles[s]) for s in titles if s != slug][:3]
    article1(more_for("why-my-girlfriend-broke-up-with-me"))
    article2(more_for("how-did-my-kid-turn-out-like-this"))
    article3(more_for("i-deleted-instagram-14-times"))
    article4(more_for("5-signs-your-phone-is-stealing-your-life"))
    article5(more_for("six-hours-a-day-is-91-days-a-year"))
    index()
