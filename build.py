#!/usr/bin/env python3
"""Builds the guide pages in docs/ from the bodies below. Run after any edit and commit docs/. Fails on any dash.

The look is the Zanoshky Standard, the same as firstflow.zanoski.com: docs/tokens.css is a copy of the house
tokens (never edit it here), docs/style.css maps them to First Flow's rose looks and holds the guide's own parts. Both are inlined into every page so no
stylesheet holds up the first paint. Every screenshot in docs/img is a real capture of the app."""
import json
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/first-flow-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.firstflow&amp;referrer=utm_source%3Dgithub%26utm_medium%3Dguide%26utm_campaign%3Dfirst-flow-2026-11"
SITE = "https://firstflow.zanoski.com"
BASE = "https://zanoshky.github.io/first-flow-app/"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.zanoshky.firstflow"
MAIL = "support@zanoski.com"
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("changelog.html", "What's new"), ("report.html", "Report a bug")]

CSS = "\n".join((D / f).read_text() for f in ("tokens.css", "style.css"))
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "\n", CSS).strip()


def shot(img, alt, name, line, lazy=True):
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    stem = img.rsplit(".", 1)[0]
    # The jpg stays for the README on GitHub; pages pick a small webp, about half the bytes.
    src = f'srcset="img/{stem}-300.webp 300w, img/{stem}-540.webp 540w" sizes="(min-width: 840px) 260px, 45vw"'
    return (f'<figure><img src="img/{img}" {src} alt="{alt}" width="540" height="1200" {load}>'
            f'<figcaption>{name}<span>{line}</span></figcaption></figure>')


def page(name, title, desc, body, full_title=None, ld=None):
    for bad in ("\u2014", "\u2013", " - "):
        if bad in body:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    ld_tag = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + "</script>\n" if ld else ""
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "Home"), ("guide.html", "User guide"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("faq.html", "Questions"), ("changelog.html", "What's new"),
                    ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title or title + " · First Flow user guide"}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE if name == "index.html" else BASE + name}">
<meta name="theme-color" content="#fbf5f3" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#120a0e" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{full_title or title + " · First Flow user guide"}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE if name == "index.html" else BASE + name}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/jetbrains-mono-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
{ld_tag}<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="" width="34" height="34"><span>First Flow</span></a>
    <nav aria-label="Guide pages">{nav}<a class="key" href="{PLAY}">Get the app</a></nav>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>First Flow by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer">{foot}</nav>
    <p class="lic">CC BY 4.0 covers the guide text and images. The First Flow app is proprietary.</p>
  </div>
</footer>
</body>
</html>
"""
    (D / name).write_text(html)
    print(name)


HOME_ALT = "First Flow Home in Dusk. It shows Good evening, A gentle evening and How long do you have?. Warrior II is the pose of the day in its arch. Below are the 5 min, 10 min and Full flow lengths, the Steady, Slow and Calm paces and a big Begin key. The bar has Home, Poses, Science and Settings."
FLOW_ALT = "The flow in Blush, paused before Mountain, pose 1 of 20, with 21:57 left. The figure stands in its arch. The breath ring shows 2. Under it are Paused, Tap play when you are ready, and the previous, play and next keys."
POSE_ALT = "The Mountain pose page in Blush, 01 of 20. The figure stands tall. Tadasana is under the name. A Hold 5 breaths chip has five breath dots. The How to steps are below."
POSES_ALT = "Poses in Dusk: 20 gentle poses, in the order you flow them. Tap one to learn it. Cards for Mountain, Tree, Chair and Standing Forward Fold each show a number, a Sanskrit name and a hold."
SCIENCE_ALT = "Science page 1 of 4 in Dusk: Slow breathing, 10 or fewer breaths a minute. A chart marks Steady, Slow and Calm. A short summary of the research is below."
DONE_ALT = "The done screen in Blush. Corpse Pose is in its arch. The text says Flow complete, Well done. and Stay in the quiet a little longer, then rise slowly. The screen shows 20 poses, 22 minutes and 141 breaths. Then comes the card A little ritual, Shall I remind you tomorrow?"
WIDGET_ALT = "An Android home screen with the First Flow widget. It shows the pose of the day, Standing Forward Fold, the line 5 min, Steady, Done today, and a Begin key."
SETTINGS_ALT = "Settings in the light look: Look says Follow the phone and Language says English. Practice has How a flow works, Breath pace, Get ready time, Sound and Daily reminder. Each row is a title and one short line."
SOUND_ALT = "The Sound page in Dusk: Singing bowls and Voice guide are on. Under the flow, the choice is Calm music. The other choices are Singing bowl bath and Silence."
PRIVACY_ALT = "Privacy in Dusk: red ban chips show No ads, No tracking, No analytics, No crash reports, No error reports, No account, No AI and No internet. The page then lists the Notifications and Run at start up permissions. By design, the app denies internet, location, contacts, camera and microphone."
LOOK_ALT = "The Look page in Dusk: Follow the phone, Blush, Dusk and Black tiles. Dusk is the choice."

HOME_LD = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": "First Flow",
           "operatingSystem": "Android 10 or later", "applicationCategory": "HealthApplication",
           "description": "Free beginner yoga app for Android with 20 gentle poses, a breath ring, singing bowls and a voice. Five poses are free. It works offline, with no ads and no account.",
           "url": PLAY_URL,
           "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR",
                      "description": "Free download with five free poses. Optional one time Pro purchase, 2.49 EUR (1.99 EUR in countries with lower prices). No subscription."},
           "publisher": {"@type": "Person", "name": "Marko Zanoški", "url": "https://zanoski.com"}}

page("index.html", "Home", "First Flow is a free beginner yoga app for Android 10 and up. Five poses are free and a one time Pro adds the rest. Offline, no ads, no account.", f"""
    <p class="lbl">User guide</p>
    <h1>First Flow</h1>
    <p class="lede">First Flow (on Google Play as Beginner Yoga: First Flow, by Marko Zanoski) is a free beginner yoga app for Android 10 and up. It is for people who are new to yoga. It has 20 gentle poses in one guided flow, with a breath ring, singing bowls and a voice. Five poses are free. Pro is one payment of 2.49 EUR, or 1.99 EUR in countries with lower prices, and adds the other 15 poses and the 5 and 10 minute flows. There is no subscription. The app has no ads, no account and no internet permission, so it works offline. <a href="{PLAY}">Get it on Google Play</a>.</p>
    <p class="lede">Are you new to yoga? Press Begin. First Flow guides you through 20 gentle beginner poses, one breath at a time. It has a breath ring, soft singing bowls and a warm voice.</p>
    <p class="lede">First Flow is free with five gentle poses. Pro is one payment and adds the other 15 poses and the 5 and 10 minute flows. There are no ads and no account. The app works fully offline. It runs on phones and tablets.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="cookbook.html">Short recipes</a>
      <a class="key tonal" href="runbook.html">Something not working?</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <ul class="shots">
      <li>{shot("home.jpg", HOME_ALT, "Home", "Pick a length and a pace.", lazy=False)}</li>
      <li>{shot("flow.jpg", FLOW_ALT, "The flow", "Breathe one breath at a time.")}</li>
      <li>{shot("pose.jpg", POSE_ALT, "A pose", "Read the steps and find an easier way in.")}</li>
      <li>{shot("done.jpg", DONE_ALT, "Well done", "See your poses, minutes and breaths.")}</li>
    </ul>
""", full_title="First Flow: free beginner yoga app for Android, offline, no ads", ld=HOME_LD)

page("guide.html", "Guide", "How to use First Flow: Home, the guided flow, Poses, Science and Settings, the widget, the reminder and the done screen.", f"""
    <p class="lbl">Guide</p>
    <h1>How First Flow works</h1>

    <div class="with-shot">
      <div class="doc">
        <h2>Start in one tap</h2>
        <p>First Flow opens on Home. Home greets you by the time of day. It shows the pose of the day in its arch and asks how long you have. Pick a length and a pace. Then press Begin.</p>
        <dl class="rows plate">
          <div><dt>5 min and 10 min</dt><dd>Each flow has a new mix of standing, floor and seated poses. These two lengths are part of Pro.</dd></div>
          <div><dt>Full flow</dt><dd>With Pro, the flow has all 20 poses in order and takes approximately 20 minutes. Without Pro, it has the five free poses and takes approximately 6 minutes.</dd></div>
          <div><dt>Steady</dt><dd>You breathe in for 4 and out for 4.</dd></div>
          <div><dt>Slow</dt><dd>You breathe in for 5 and out for 5.</dd></div>
          <div><dt>Calm</dt><dd>You breathe in for 4 and out for 6. The longer out breath helps you settle.</dd></div>
        </dl>
        <p style="margin-top:16px">To read about the pose of the day, tap it.</p>

        <h2>Four sections in the bar</h2>
        <p>The bar at the bottom of the screen has Home, Poses, Science and Settings. Tap an item to go there. To go to the top of the screen you are on, tap its item. The three dots at the top right open More, with Add the widget.</p>
      </div>
      {shot("home.jpg", HOME_ALT, "Home", "Pick a length and a pace, then press Begin.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>The flow</h2>
        <p>Each pose starts with a short Get ready time. Use it to move into the pose. It is 5, 7 or 10 seconds. Set it in Settings. Then hold the pose for a few slow breaths.</p>
        <p>The breath ring fills when you breathe in. It empties when you breathe out. Its number shows the seconds left in this breath. The words say Breathe in or Breathe out. They also say which breath of the hold you are on.</p>
        <p>Some poses work one side at a time. Each side has its turn: Hold, first side, then Switch sides, then the second side. Near the end of a pose, you see what is up next.</p>
        <dl class="rows plate">
          <div><dt>Pause and play</dt><dd>Use the big round key in the middle.</dd></div>
          <div><dt>Previous and next</dt><dd>The keys on each side go back one pose or skip ahead.</dd></div>
          <div><dt>End the flow</dt><dd>Use the cross at the top left.</dd></div>
        </dl>
        <p style="margin-top:16px">A speaker key on the flow screen (Mute this flow) mutes the music, the bowls and the voice for this flow. Tap it again (Turn the sound back on) to bring the sound back. The screen stays on while the flow runs. A call pauses the flow. Another app that plays sound also pauses it. If you pull out the headphones, the flow also pauses. When you are ready, press play.</p>
      </div>
      {shot("flow.jpg", FLOW_ALT, "The flow", "The ring follows your breath.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Well done</h2>
        <p>At the end, you see how many poses, minutes and breaths you gave yourself. After a short flow, Another mix starts a fresh flow. After the full flow, Flow again starts over.</p>
        <p>On a phone, First Flow can ask once: Shall I remind you tomorrow? Pick Morning, Midday, Evening or another time. Then tap Yes, remind me, or tap Not now. After two taps on Not now, it does not ask again.</p>
      </div>
      {shot("done.jpg", DONE_ALT, "Well done", "A gentle reminder, if you like.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Poses</h2>
        <p>Poses lists all 20 poses in the order you flow them: Mountain, Tree, Chair, Standing Forward Fold, Warrior I, Warrior II, Triangle, Low Lunge, Plank, Downward Facing Dog, Cobra, Cat, Cow, Child's Pose, Easy Seat, Butterfly, Seated Forward Fold, Bridge, Knees to Chest and Corpse Pose.</p>
        <p>Tap a pose to open its page. The page shows its Sanskrit name and how long you hold it. It has three short How to steps in plain words. It also has an easier option, so you can go at your own pace. Start the flow here starts the flow from that pose. Previous and next go to the poses around it. Without Pro, a pose that is part of Pro shows a lock. Tap it, or Previous or Next toward it, to open the Pro sheet.</p>
      </div>
      {shot("poses.jpg", POSES_ALT, "Poses", "All 20, in flow order.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Science</h2>
        <p>Science has four short pages. Each page has one finding and a clear chart. The first page is about slow breathing at 10 or fewer breaths a minute. The second is about heart and breath at 6 a minute. The third is about the long out breath. The fourth is about a little every day. Its bar shows the minutes of the flow that you can play.</p>
        <p>The charts mark the pace you chose. To turn the pages, use Previous and Next, or swipe.</p>
        <p>First Flow is a gentle practice. It is not a treatment. Stop if anything hurts. If you are not sure, ask a doctor.</p>
      </div>
      {shot("science.jpg", SCIENCE_ALT, "Science", "Four findings, four charts.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>The widget</h2>
        <p>The home screen widget shows the pose of the day. It starts your flow in one tap. It changes with its size, from a slim bar to the large pose with its Sanskrit name. To add it, go to Settings, Widget, or use More. Or touch and hold your home screen. Then pick Widgets, then First Flow.</p>

        <h2>The daily reminder</h2>
        <p>The reminder is off until you turn it on. Turn it on from the done screen or in Settings, Daily reminder. It sends one gentle note a day at the time you choose. It sends no note on days when you already flowed. On Android 13 and newer, Android asks for permission to send notifications only after you say yes.</p>
      </div>
      {shot("widget.jpg", WIDGET_ALT, "The widget", "Begin from your home screen.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Settings</h2>
        <p>Settings is the last item in the bar. It has cards of rows. Each row is a title and one short line, such as what is set now. A row opens its own small page. Choices open in a drawer, so pages are short. Back takes you to the hub where you left it. Privacy, Help, More apps and About are at the end.</p>
        <p><strong>New in 1.33:</strong> Pro shows on every screen as soon as you buy it. A locked pose opens the Pro sheet, also from Previous and Next. The widget plays only the poses that you have. The Language page stays visible when you pick the language of the phone. The Pro page keeps its place when Google Play answers.</p>
        <p><strong>New in 1.32:</strong> Every row in Settings is a title and one short line, in every language. Sound shows what plays under the flow.</p>
        <p><strong>New in 1.31:</strong> A new light look in soft rose and white, easier to read. Done is rose everywhere.</p>
        <p><strong>New in 1.30:</strong> Help has Self check and Share debug bundle. Credits are bullets. The Pro row says Unlocked. Thank you.</p>
        <p><strong>New in 1.29:</strong> Each group in Settings can show a short question. Tap it to read the answer. Choices open in a drawer. A new page, How a flow works, shows with a picture what happens in a flow.</p>
        <p><strong>New in 1.24:</strong> Nothing shows through the buttons at the bottom of the screen any more. Icons and marks stay readable in dark mode on every phone.</p>
        <p><strong>New in 1.23:</strong> More apps is one row in Settings. It opens the list of our apps on its own page. Hints, next step marks and live dots pulse a few times, then rest. Ambient looks draw at 30 frames a second. The app uses less battery and stays smooth.</p>
        <p><strong>New in 1.21:</strong> Chosen options show a rose border, not a tick. Choices in Settings open in a drawer, so pages are shorter. More apps lists all our apps. Home shows your new breath pace as soon as you return from Settings.</p>
        <p><strong>New in 1.17:</strong> Pose names, the Language page and the widget fit better. Science is tidier.</p>
        <p><strong>New in 1.14:</strong> Text sizes are simpler and easier to read.</p>
        <p><strong>New in 1.13:</strong> Page titles are smaller. More of each page fits on the screen.</p>
        <p><strong>New in 1.12:</strong> Settings is tidier. About and the widget have pages of their own. Privacy, Help and About are at the end.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>Opens a drawer. Follow the phone shows Blush by day and Dusk at night. Blush is soft rose and white. Dusk is deep plum, nearly black, with rose. Black is true black for OLED, with rose.</dd></div>
          <div><dt>Language</dt><dd>Pick the language of First Flow, or follow the phone. The page lists every language that the app has words for. Each language shows its own name. Pose names and cues follow your pick. The voice guide stays in English.</dd></div>
          <div><dt>How a flow works</dt><dd>A page with a picture of four poses in a row, a voice and a bowl. Two questions answer what happens in a flow and why you breathe slowly.</dd></div>
          <div><dt>Breath pace</dt><dd>Pick Steady, Slow or Calm. Every pace is under ten breaths a minute. The research studies this slow breathing.</dd></div>
          <div><dt>Get ready time</dt><dd>Pick 5, 7 or 10 seconds before each pose. Use the time to find your shape.</dd></div>
          <div><dt>Sound</dt><dd>The row shows what plays under the flow. The page has Singing bowls: A soft ring marks each new step. Voice guide: A warm voice reads each pose and its cues. Under the flow: Pick Calm music, a Singing bowl bath, or Silence.</dd></div>
          <div><dt>Daily reminder</dt><dd>The app sends a gentle note each day. Set its time here.</dd></div>
          <div><dt>Widget</dt><dd>This row opens its own page. Add the widget to your home screen there.</dd></div>
          <div><dt>Pro</dt><dd>The row says See what Pro adds. If you have Pro, it says Pro and Unlocked. Thank you. The page shows what you get, the price in your country and Restore purchase. If you had First Flow before 20 December 2026 at 20:00 Vienna time, it says so, and all 20 poses are yours.</dd></div>
          <div><dt>Privacy</dt><dd>The row says Three permissions. The page shows the promises as red ban chips. It also shows the three permissions and why the app needs them. It shows where the app keeps your practice. It has the full privacy policy.</dd></div>
          <div><dt>Self check</dt><dd>Reads your setup and changes nothing. It shows each thing with a mark and a word: OK, Note or Needs a look. Check again reads it once more. Copy result copies it for a support mail. It holds settings as on or off and no more.</dd></div>
          <div><dt>Help</dt><dd>Help has this guide, Report a bug or idea, and the privacy policy.</dd></div>
          <div><dt>Share debug bundle</dt><dd>Under the question What is in the debug bundle? One button makes a text file with the app version, the phone model, which settings are on or off and the last events. It holds no names, titles or typed text. The share sheet opens, and the file goes where you send it.</dd></div>
          <div><dt>More apps</dt><dd>Other apps by Zanoshky, each with its icon, its name and one short line.</dd></div>
          <div><dt>About</dt><dd>This row opens its own page, last in the list. It shows the version and the credits. Every pose, voice clip and track is inside the app, so the app does not fetch or send anything.</dd></div>
        </dl>
      </div>
      {shot("settings.jpg", SETTINGS_ALT, "Settings", "Look, practice, privacy and help.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Sound</h2>
        <p>Soft singing bowls mark each step, not each breath. The voice guide is a warm recorded voice. It is not the robot voice of the phone. It never says the same line twice in a row. Music gets quieter while the voice speaks. Every sound is inside the app.</p>
      </div>
      {shot("sound.jpg", SOUND_ALT, "Sound", "Bowls, voice and what plays under the flow.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Privacy</h2>
        <p>First Flow has no ads, no tracking, no analytics, no crash reports, no account, no AI and no internet. It does not ask for internet access. So Android does not let it reach the network.</p>
        <p>It asks for three permissions. Two are for the reminder. The first is notifications. It asks only after you say yes to the reminder. The second is Run at start up. It sets the reminder again after a restart or an update. The third is Google Play purchases. It lets First Flow ask the Play Store app on your phone whether Pro is bought. First Flow itself still has no internet access.</p>
        <p>The app keeps your look, pace, sounds and reminder time in its own storage on your phone. See the <a href="privacy.html">privacy policy</a>.</p>

        <h2>Accessibility</h2>
        <p>First Flow works with TalkBack and large text. Every figure has a spoken description. The flow says each step aloud. The voice guide stays quiet while TalkBack runs, so you never hear two voices.</p>
        <p>Touch targets are at least 48 dp. Words keep a contrast of 7 to 1. If you turn off the animations of Android, the art of the breath stays still.</p>

        <h2>Go easy</h2>
        <p>Yoga must never hurt. Stop if you feel pain. If you have a health condition, are pregnant, have an injury or are recovering, ask your doctor first. First Flow is not a medical device. It does not diagnose, treat, cure, or prevent any medical condition.</p>
      </div>
      {shot("privacy.jpg", PRIVACY_ALT, "Privacy", "Every promise and permission.")}
    </div>
""")

page("faq.html", "Questions", "Answers to common questions about First Flow, and what to try when something does not work.", f"""
    <div class="doc">
    <p class="lbl">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>I hear no sound</h2>
    <p>First Flow plays through your media volume, so turn it up. Then check Settings, Sound. The Singing bowls and Voice guide settings are switches. If you choose Silence under the flow, you hear only the bowls and the voice.</p>
    <p>A call or another app that plays sound pauses the flow. If you pull out the headphones, the flow also pauses. To continue, press play.</p>

    <h2>The voice is quiet</h2>
    <p>The voice guide can be off in Settings, Sound. It also stays quiet while TalkBack runs, so you never hear two voices. TalkBack still says each step.</p>

    <h2>The screen turns off</h2>
    <p>First Flow keeps the screen on while the flow runs. When you pause, the phone can turn the screen off as usual.</p>

    <h2>My reminder does not come</h2>
    <p>The reminder is off until you turn it on. If the Android notifications for First Flow are off, the switch stays off. Settings says so. Turn them on in the settings of your phone.</p>
    <p>There is no reminder on days when you already flowed. It can come a few minutes after the time you set. The app sets it again after a restart or an update.</p>

    <h2>How do I add the widget?</h2>
    <p>Go to Settings, Widget, and tap the card with the widget. Or tap the three dots at the top, then Add the widget. Or touch and hold your home screen, pick Widgets, then First Flow. Some home screens do not hold widgets.</p>

    <h2>Does it need the internet?</h2>
    <p>No. It works fully offline and cannot connect at all. Every pose, voice clip and track is inside the app.</p>

    <h2>Will my settings move to a new phone?</h2>
    <p>Your settings move only through the backup of Android, if you use it. Then Android can copy your settings to your own Google account. We never see that copy.</p>

    <h2>The look does not change at night</h2>
    <p>Only Follow the phone switches between Blush by day and Dusk at night, as your phone does. Pick it in Settings, Look.</p>

    <h2>A pose feels too hard</h2>
    <p>Every pose has an easier option on its page. Go easy and listen to your body. Stop if anything hurts. If you have a health condition or are pregnant, ask your doctor before you start. You can also pick a slower pace or a longer get ready time in Settings.</p>

    <h2>Is it a medical app?</h2>
    <p>No. First Flow is not a medical device. It does not diagnose, treat, cure, or prevent any medical condition.</p>

    <h2>Is First Flow free?</h2>
    <p>Yes. The app is free. Mountain, Cat, Cow, Child's Pose and Corpse Pose are free for good, with the voice guide, music, breath sync, the Science pages, the reminder, the widget and every look.</p>

    <h2>What does Pro add?</h2>
    <p>Pro adds the other 15 poses and the 5 and 10 minute flows. Pro is one payment on Google Play. There is no subscription and no account. A pose or a length with a padlock opens Pro. You also find Pro in Settings.</p>

    <h2>I bought First Flow before it was free. Do I pay again?</h2>
    <p>No. If you installed First Flow before 20 December 2026 at 20:00 Vienna time, Pro is yours on that phone with nothing to pay. Settings shows Included with your copy. If you install it again or move to a new phone, write to <span class="mail">{MAIL}</span> and we send you a code for Pro.</p>

    <h2>Refunds</h2>
    <p>Google Play sells Pro, so refunds follow the refund policy of Google Play.</p>
    </div>
""")

page("cookbook.html", "Cookbook", "Short recipes for First Flow. Each one takes a few taps.", f"""
    <div class="doc">
    <p class="lbl">Cookbook</p>
    <h1>Short recipes</h1>
    <p class="lede">Each recipe takes only a few taps. The words in the recipes are the words on the screens of the app. The bar at the bottom has Home, Poses, Science and Settings.</p>

    <h2>Do a short flow</h2>
    <ol>
      <li>Open Home. Under How long do you have?, tap 5 min or 10 min.</li>
      <li>Pick Steady, Slow or Calm.</li>
      <li>Tap Begin.</li>
    </ol>
    <p>A short flow has a new mix of poses each time. Full flow has all 20 poses in order. The short flows are part of Pro.</p>

    <h2>Get Pro</h2>
    <ol>
      <li>Open Settings. Tap See what Pro adds.</li>
      <li>Tap Get Pro and pay in the Google Play sheet.</li>
    </ol>
    <p>All 20 poses and the short flows open at once. A pose or a length with a padlock opens the same sheet.</p>

    <h2>Get Pro back on a new phone</h2>
    <ol>
      <li>Sign in to Google Play with the account that bought Pro.</li>
      <li>Open Settings. Tap See what Pro adds, then Restore purchase.</li>
    </ol>

    <h2>Change the breath pace</h2>
    <ol>
      <li>Open Settings. Tap Breath pace.</li>
      <li>Pick Steady, Slow or Calm in the drawer.</li>
    </ol>
    <p>Home shows the new pace when you come back.</p>

    <h2>Get more time to move into a pose</h2>
    <ol>
      <li>Open Settings. Tap Get ready time.</li>
      <li>Pick 5 s, 7 s or 10 s.</li>
    </ol>

    <h2>Use only the breath, with no sound</h2>
    <ol>
      <li>Open Settings. Tap Sound.</li>
      <li>Turn off Singing bowls and Voice guide.</li>
      <li>Under the flow, pick Silence.</li>
    </ol>
    <p>To mute only one flow, tap the speaker key on the flow screen (Mute this flow). Tap it again (Turn the sound back on) to hear the sound again.</p>

    <h2>Start from one pose</h2>
    <ol>
      <li>Open Poses and tap the pose.</li>
      <li>Read its How to steps and its easier option.</li>
      <li>Tap Start the flow here.</li>
    </ol>

    <h2>Get a daily reminder</h2>
    <ol>
      <li>Open Settings. Tap Daily reminder.</li>
      <li>Turn on A gentle note each day.</li>
      <li>When Android asks to send notifications, tap Allow.</li>
      <li>Set the time.</li>
    </ol>
    <p>You can also answer Shall I remind you tomorrow? on the done screen. The reminder does not come on days when you already flowed.</p>

    <h2>Add the widget</h2>
    <ol>
      <li>Open Settings. Tap Widget.</li>
      <li>Tap the card with the widget. Android asks you to confirm.</li>
    </ol>
    <p>You can also tap the three dots at the top right of Home, then Add the widget. Or touch and hold your home screen, pick Widgets, then First Flow.</p>

    <h2>Change the look</h2>
    <ol>
      <li>Open Settings. Tap Look.</li>
      <li>Pick Follow the phone, Blush, Dusk or Black.</li>
    </ol>
    <p>Follow the phone shows Blush by day and Dusk at night.</p>

    <h2>Change the language</h2>
    <ol>
      <li>Open Settings. Tap Language.</li>
      <li>Pick a language, or follow the phone.</li>
    </ol>
    <p>The voice guide stays in English.</p>

    <h2>Read why slow breathing helps</h2>
    <ol>
      <li>Open Science.</li>
      <li>Tap Next, or swipe, to turn the four pages.</li>
    </ol>
    <p>First Flow is a gentle practice. It is not a treatment. Stop if anything hurts.</p>
    </div>
""")

page("runbook.html", "Runbook", "What to do when something does not work in First Flow: the problem, the cause and the taps that fix it.", f"""
    <div class="doc">
    <p class="lbl">Runbook</p>
    <h1>When something goes wrong</h1>
    <p class="lede">Find the problem that you see. Read the cause. Then follow the taps. You can find more answers in the <a href="faq.html">questions</a>.</p>

    <h2>I hear no sound</h2>
    <p><strong>Cause:</strong> First Flow plays through the media volume of your phone. Or the sound is off in Settings. Or you muted this flow.</p>
    <p><strong>Fix:</strong> Turn up the media volume. Open Settings, Sound and check Singing bowls, Voice guide and Under the flow. On the flow screen, check the speaker key. If it says Turn the sound back on, tap it.</p>

    <h2>The flow paused by itself</h2>
    <p><strong>Cause:</strong> A call or another app that plays sound pauses the flow. Pulling out the headphones also pauses it.</p>
    <p><strong>Fix:</strong> Tap play when you are ready.</p>

    <h2>The voice is quiet</h2>
    <p><strong>Cause:</strong> The voice guide stays quiet while TalkBack runs, so you never hear two voices. Or Voice guide is off.</p>
    <p><strong>Fix:</strong> Open Settings, Sound and turn on Voice guide. With TalkBack on, TalkBack says each step.</p>

    <h2>The reminder does not come</h2>
    <p><strong>Cause:</strong> The reminder is off until you turn it on. Or Android notifications are off for First Flow. Settings then says that notifications are off. There is no reminder on days when you already flowed.</p>
    <p><strong>Fix:</strong> Open Settings, Daily reminder and turn on A gentle note each day. Turn on notifications for First Flow in the settings of your phone. The note can come a few minutes after the time that you set.</p>

    <h2>I cannot add the widget</h2>
    <p><strong>Cause:</strong> Some home screens do not hold widgets.</p>
    <p><strong>Fix:</strong> Open Settings, Widget and tap the card with the widget. If your phone cannot add it that way, the page shows how to do it by hand: touch and hold your home screen, pick Widgets, then First Flow.</p>

    <h2>A link does not open</h2>
    <p><strong>Cause:</strong> The phone has no browser app.</p>
    <p><strong>Fix:</strong> First Flow shows the address of the page in a note under the row that you tapped. Open that address in a browser on another device.</p>

    <h2>The look does not change at night</h2>
    <p><strong>Cause:</strong> Only Follow the phone changes between Blush and Dusk.</p>
    <p><strong>Fix:</strong> Open Settings, Look and pick Follow the phone.</p>

    <h2>The words are in the wrong language</h2>
    <p><strong>Cause:</strong> You picked a language for First Flow. The voice guide is always in English.</p>
    <p><strong>Fix:</strong> Open Settings, Language and pick Follow the phone, or the language that you want.</p>

    <h2>A pose feels too hard</h2>
    <p><strong>Cause:</strong> Every body is different.</p>
    <p><strong>Fix:</strong> Stop if anything hurts. Open Poses, tap the pose and read its easier option. In Settings, pick a slower pace or a longer Get ready time. If you have a health condition or are pregnant, ask your doctor first.</p>

    <h2>The app is on a new phone and my settings are gone</h2>
    <p><strong>Cause:</strong> First Flow keeps your look, pace, sounds and reminder time only on your phone. They move only through the backup of Android, if you use it.</p>
    <p><strong>Fix:</strong> Install First Flow from Google Play with the same Google account. Then pick your settings again. Turn the reminder on again.</p>

    <h2>Purchases and refunds</h2>
    <p><strong>Cause:</strong> Pro is one payment on Google Play. Google Play keeps the purchase with your Google account. The app asks Google Play for it each time it starts.</p>
    <p><strong>Fix:</strong> On a new phone, sign in to Google Play with the account that bought Pro and install First Flow. Then open Settings, Pro and tap Restore purchase. If you had First Flow before it was free and Pro is gone after a new install, write to us for a code. For a refund, use the refund policy of Google Play. If you need help, write to <span class="mail">{MAIL}</span> (<a href="mailto:{MAIL}">write an email</a>).</p>
    </div>
""")

page("report.html", "Report a bug", "How to report a First Flow bug or ask for a feature on GitHub.", f"""
    <div class="doc" style="max-width:none">
    <p class="lbl">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p style="margin-top:16px">Did you find a fault, or do you have an idea? Tell us on GitHub. You need only a free GitHub account.</p>
    <div class="cards">
      <div class="card plate"><h2 class="h3">Bug report</h2><p>Use this if something does not work, sounds wrong, or stops.</p><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card plate"><h2 class="h3">Feature request</h2><p>Ask for a pose, a sound or something else that you want First Flow to do.</p><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    </div>
    <div class="doc">
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Check the <a href="faq.html">questions and fixes</a> page.</li>
      <li>Report one problem in each report. This makes the fix faster.</li>
    </ul>

    <h2>What helps</h2>
    <dl class="rows plate">
      <div><dt>App version</dt><dd>Open Settings, About, or Android settings, Apps, First Flow.</dd></div>
      <div><dt>Device and Android version</dt><dd>Open Android settings, About phone.</dd></div>
      <div><dt>Which screen</dt><dd>Say which screen you used: Home, the flow, the done screen, Poses, a pose by name, Science, Settings, the widget or the reminder.</dd></div>
      <div><dt>Steps</dt><dd>Write what you did. Write one step on each line, so that we can do the same.</dd></div>
      <div><dt>Expected and actual</dt><dd>Write what you expected, and what happened.</dd></div>
      <div><dt>A picture or a recording</dt><dd>Add a screenshot or a short screen recording. Drag it into the form.</dd></div>
    </dl>
    <p style="margin-top:16px">Issues on GitHub are public. Before you attach a screenshot, crop or cover all private data.</p>

    <h2>Other ways</h2>
    <p>If you do not want to use GitHub, write to <span class="mail">{MAIL}</span> (<a href="mailto:{MAIL}">write an email</a>).</p>
    </div>
""")

# sitemap.xml: every page of the guide with an absolute URL.
_pages = sorted(p.name for p in D.glob("*.html"))
(D / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE if n == 'index.html' else BASE + n}</loc></url>\n" for n in _pages) + "</urlset>\n")
