import os
import sys
from html import escape

ROOT = "/Volumes/NVME/repo/facet-launcher-site"
sys.path.insert(0, ROOT)
from site_config import TRADER, TERMS_LAST_UPDATED
with open(f"{ROOT}/assets/mark.svg.txt") as f:
    MARK_PATHS = f.read().strip()

def mark_svg(size):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 108 108" xmlns="http://www.w3.org/2000/svg">{MARK_PATHS}</svg>'

def nav(active):
    def link(href, full_label, short_label, key):
        cls = ' class="active"' if key == active else ''
        return f'<a href="{href}"{cls}><span class="full-label">{full_label}</span><span class="short-label">{short_label}</span></a>'
    return f'''<header class="site-nav">
  <div class="wrap">
    <a class="brand" href="index.html">{mark_svg(28)}<span class="brand-text">Facet Launcher</span></a>
    <nav class="links">
      {link("index.html", "Home", "Home", "home")}
      {link("features.html", "Features", "Features", "features")}
      {link("privacy-policy.html", "Privacy Policy", "Privacy", "privacy")}
      {link("terms.html", "Terms of Service", "Terms", "terms")}
    </nav>
  </div>
</header>'''

DISCORD_INVITE = "https://discord.gg/BRjwWZ23E"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.facetlauncher.app"
PLAY_BADGE = f'<a class="play-badge" href="{PLAY_URL}"><img src="assets/google-play-badge.svg" alt="Get it on Google Play"></a>'

CTA_SECTION = f'''<section class="closing-cta">
  <div class="wrap">
    <h2>Join the community</h2>
    <p>Facet Launcher is in active development. Come chat, share feedback, or follow along on Discord.</p>
    <div class="play-row">{PLAY_BADGE}</div>
    <div class="cta-row">
      <a class="btn btn-primary" href="{DISCORD_INVITE}">Join Discord</a>
    </div>
  </div>
</section>'''

FOOTER = f'''<footer class="site-footer">
  <div class="wrap">
    <span>&copy; 2026 Facet Launcher.</span>
    <div>
      <a href="{DISCORD_INVITE}">Discord</a>
      <a href="privacy-policy.html">Privacy Policy</a>
      <a href="terms.html">Terms of Service</a>
    </div>
  </div>
</footer>'''

def page(title, description, nav_key, body):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body>
{nav(nav_key)}
{body}
{FOOTER}
</body>
</html>
'''

# ---------- index.html ----------
highlights = [
    ("F", "#375381", "Facets", "Up to 10 full personas, each with its own apps, dock, clock, and calendar, switched with a swipe or by automatic rules."),
    ("C", "#2C6860", "30+ clock styles", "From minimal typography to shape-based faceted marks, each fully re-themeable."),
    ("A", "#2C7D52", "Smart app drawer", "List or grid, an alphabet rail, and search across apps and contacts."),
    ("W", "#22384F", "Widgets", "A dedicated space for widgets. Drag, resize, and arrange freely."),
]
highlight_html = "\n".join(f'''    <div class="highlight-card">
      <div class="dot" style="background:{color}">{letter}</div>
      <h3>{title}</h3>
      <p>{desc}</p>
    </div>''' for letter, color, title, desc in highlights)

index_body = f'''<section class="hero">
  <div class="wrap">
    <div class="mark" style="margin:0 auto 24px">{mark_svg(96)}</div>
    <h1>A launcher built around how you use your phone</h1>
    <p class="tagline">Facet Launcher is a fast, minimal Android home screen that adapts to how you actually use your phone - work, personal or focus, each its own facet.</p>
    <div class="play-row">{PLAY_BADGE}</div>
    <div class="cta-row">
      <a class="btn btn-primary" href="features.html">See features</a>
      <a class="btn btn-secondary" href="{DISCORD_INVITE}">Join Discord</a>
    </div>
  </div>
</section>
<section class="wrap">
  <div class="highlights">
{highlight_html}
  </div>
</section>
<section class="feature-section">
  <div class="wrap inner">
    <div class="feature-text">
      <span class="eyebrow">Facets</span>
      <h2>Your phone, on switch</h2>
      <p>Set up a Work facet with only the apps you need at your desk. A Personal facet with everything else. A Focus facet with almost nothing at all. Swipe to browse live previews of each, tap to switch instantly.</p>
      <p>Every facet can override its own apps list, dock, clock style and calendar, or simply inherit the defaults. Or let your phone switch for you: rules can change facet by schedule, Wi-Fi network, Bluetooth device, headphones or battery level.</p>
    </div>
    <div class="shots single">
      <div class="shot-frame"><img src="assets/screenshots/facets.png" alt="Facet Launcher's facet switcher showing two facets side by side"></div>
    </div>
  </div>
</section>
<section class="see-more">
  <div class="wrap">
    <a class="btn btn-primary" href="features.html">See all features</a>
  </div>
</section>'''

# ---------- features.html ----------
features_body = f'''<section class="hero" style="padding:56px 24px 24px">
  <div class="wrap">
    <h1 style="font-size:36px">Everything Facet Launcher does</h1>
    <p class="tagline" style="margin-bottom:0">A closer look at what's actually built and available today.</p>
  </div>
</section>

<section class="feature-section" id="facets" style="border-top:none">
  <div class="wrap inner">
    <div class="feature-text">
      <span class="eyebrow">Facets</span>
      <h2>Switch your whole setup in one tap</h2>
      <p>Up to ten facets, each a fully independent launcher configuration: its own favorites, list layout, clock style, and calendar settings. Swipe left on the home screen to browse live preview cards and switch instantly, or drop into Settings to reorder, rename, or fine-tune each one.</p>
      <ul>
        <li>Live preview cards render each facet's real clock, favorites, and calendar</li>
        <li>Per-facet override for apps list, dock content, clock &amp; calendar style</li>
        <li>Built-in automation: switch facets by schedule, Wi-Fi network, Bluetooth device, headphones or battery level, and choose what happens when a rule ends</li>
        <li>Every facet is also an app shortcut, so automation apps can switch it too</li>
      </ul>
    </div>
    <div class="shots single">
      <div class="shot-frame"><img src="assets/screenshots/facets.png" alt="Two facet preview cards side by side in the facet switcher"></div>
    </div>
  </div>
</section>

<section class="feature-section reverse" id="clock">
  <div class="wrap inner">
    <div class="feature-text">
      <span class="eyebrow">Home &amp; clock</span>
      <h2>30+ clock styles, fully re-themeable</h2>
      <p>From clean typographic layouts to shape-based marks, every clock template supports its own font, color, weight and alignment. Drag to resize and reposition, or hand-pick a style per facet.</p>
      <ul>
        <li>Upcoming calendar events under the clock, from today until noon tomorrow: show one to three, with an optional color bar per calendar</li>
        <li>An optional media player row with album art, song details, playback controls and a progress bar</li>
        <li>Swap the clock for any widget, per facet</li>
        <li>Lay your apps out as a single column, two columns or a grid, and pick squircle, rounded, circle or square icons</li>
      </ul>
    </div>
    <div class="shots">
      <div class="shot-frame"><img src="assets/screenshots/clock-gallery-2.png" alt="Clock style gallery showing Chip, Duotone Overlap, and Corner Frame templates"></div>
      <div class="shot-frame small"><img src="assets/screenshots/clock-resize.png" alt="Dragging to resize and reposition the clock on the home screen"></div>
    </div>
  </div>
</section>

<section class="feature-section" id="drawer">
  <div class="wrap inner">
    <div class="feature-text">
      <span class="eyebrow">App drawer</span>
      <h2>List or grid, your call</h2>
      <p>A letter-indexed list with an alphabet rail for easy navigation, or a dense grid if you prefer. Type to search across your apps and, optionally, your Settings and Contacts, with quick actions like call or message right from the result.</p>
    </div>
    <div class="shots">
      <div class="shot-frame"><img src="assets/screenshots/drawer-list.png" alt="App drawer in list view with the alphabet rail"></div>
      <div class="shot-frame"><img src="assets/screenshots/drawer-grid.png" alt="App drawer in grid view"></div>
    </div>
  </div>
</section>

<section class="feature-section reverse" id="widgets">
  <div class="wrap inner">
    <div class="feature-text">
      <span class="eyebrow">Widgets</span>
      <h2>Widgets have their own home</h2>
      <p>Widgets get their own dedicated surface a swipe away from your home screen, instead of crowding your app list. Add up to 20, drag to reposition, and resize freely.</p>
    </div>
    <div class="shots single">
      <div class="shot-frame"><img src="assets/screenshots/widgets.png" alt="The Widgets screen showing a calendar and music player widget"></div>
    </div>
  </div>
</section>

<section class="feature-section" id="privacy">
  <div class="wrap inner">
    <div class="feature-text">
      <span class="eyebrow">Privacy</span>
      <h2>Your data stays on your phone</h2>
      <p>There's no account, no analytics and no ads. Everything runs on your phone. The only optional exceptions are weather, if you turn it on (a forecast for an approximate location), and the wallpaper screen's Daily photos, if you open it (a list of photos and the pictures you choose). Nothing else leaves your device.</p>
      <p><a href="privacy-policy.html">Read the full privacy policy &rarr;</a></p>
    </div>
    <div class="shots single">
      <div class="shot-frame"><img src="assets/screenshots/permissions.png" alt="Permissions screen listing what each optional permission is used for"></div>
    </div>
  </div>
</section>'''

# ---------- privacy-policy.html ----------
policy_body = '''<main class="wrap policy policy-main">
  <h1>Facet Launcher Privacy Policy</h1>
  <p class="updated">Last updated: December 2, 2026</p>

  <div class="summary">
    <strong>In short:</strong> Facet Launcher has no accounts, no ads, no analytics, and no third-party tracking. Nothing you do in the app - your apps, contacts, calendar, usage patterns, notifications, or settings - ever leaves your device. The only exceptions are two optional features: weather, which is off until you turn it on and then sends a rounded, approximate location to a weather service to get your forecast (see "Weather" below), and Daily photos on the wallpaper screen, which asks photo services for photos when you open it (see "Daily photos" below).
  </div>

  <h2>What this app is</h2>
  <p>Facet Launcher is a home-screen launcher for Android. It replaces your phone's default home screen with app organization, a clock, and calendar widgets, all customizable through facets.</p>

  <h2>Data collection and transmission</h2>
  <p>Facet Launcher has no accounts and keeps none of your data on a server. It requests the <code>INTERNET</code> permission for two optional features only: weather, described under "Weather" below, and Daily photos, described under "Daily photos" below. While weather is off and you have not opened Daily photos or turned on Daily wallpaper, the app makes no network requests. Every other feature runs entirely on your device.</p>

  <h2>Permissions the app uses, and why</h2>
  <ul>
    <li><strong>Calendar</strong> (<code>READ_CALENDAR</code>) - lets the home screen show your upcoming events, if you turn this on in Settings. Calendar data is read directly from your device's calendar provider and displayed locally; it is never copied, stored separately, or transmitted.</li>
    <li><strong>Contacts</strong> (<code>READ_CONTACTS</code>) - powers an optional contact search feature in the app drawer, if you turn it on in Settings. Contact data is queried on-device at search time and never stored or transmitted.</li>
    <li><strong>Notification access</strong> - powers optional app-icon notification badges and the optional media player on the home screen. For badges, the app reads only which app a notification came from and how many are unread, never notification content. For the media player, it reads the title, artist, album art and playback state of the media that is playing, and whether that app has a media notification showing, so it can draw the player and its controls. None of this is stored beyond what's needed to draw the screen, or transmitted.</li>
    <li><strong>Uninstall shortcut</strong> (<code>REQUEST_DELETE_PACKAGES</code>) - lets you uninstall an app from its long-press menu. This opens Android's own uninstall confirmation dialog; the app never uninstalls anything without your explicit confirmation in that system dialog.</li>
    <li><strong>Expand notification shade</strong> (<code>EXPAND_STATUS_BAR</code>) - lets a swipe-down gesture on the home screen open your notification shade, the same way it would on any home screen.</li>
    <li><strong>Bluetooth</strong> (<code>BLUETOOTH_CONNECT</code>) - used only by the optional facet automation rules, to list your paired devices and to notice when a device you picked connects or disconnects. Android asks you when you choose a Bluetooth rule. The device you pick is saved on your device inside that rule and never transmitted.</li>
    <li><strong>Location</strong> (<code>ACCESS_FINE_LOCATION</code>) - used only by the optional facet automation rules, in two ways. Android requires it before an app can read the name of a Wi-Fi network, so a rule for a named Wi-Fi network uses it to list networks in range and to notice when you connect to the one you picked; for that rule the app does not read, store, or transmit your location. A location rule uses it to compare your approximate position with a place you saved. The app reads one position when your device wakes, when you press Home, or when you change a rule, and only while a location rule is on and the app is open. It never tracks you in the background. The place you save (a name, coordinates and a radius) is stored on your device inside the rule and included in backups you export, and your current position is never stored or transmitted. Android asks for approximate location alongside it. Approximate location (<code>ACCESS_COARSE_LOCATION</code>) is also used by the optional weather feature, as described under "Weather".</li>
    <li><strong>Network and Wi-Fi state</strong> (<code>ACCESS_NETWORK_STATE</code>, <code>ACCESS_WIFI_STATE</code>) - lets Wi-Fi automation rules tell whether you are connected to Wi-Fi. These do not give the app internet access.</li>
  </ul>

  <h2>Apps you open and search</h2>
  <p>To fill the optional Recents and Most used lists, the app drawer's suggestions and its search ranking, Facet Launcher keeps its own record on your device of which apps you open from it and which result you pick for a search. It needs no permission for this and does not see apps you open any other way, such as from a notification. Apps in Private Space are never recorded. The record stays in app-private storage, is never transmitted, is not included in backups, and is removed for an app when you uninstall it. Clearing the app's storage deletes all of it.</p>

  <h2>Facet Pro purchase</h2>
  <p>Facet Pro is an optional one-time purchase. It is handled entirely by Google Play: the app asks the Google Play Store app on your phone whether your Google account owns Pro, and Google handles payment, receipts and refunds under its own terms and privacy policy. Facet Launcher never sees your payment details and has no server of its own. The app remembers on your device only whether Pro is unlocked. The purchase itself does not use the app's internet access.</p>

  <h2>Weather</h2>
  <p>Weather on the clock is optional and off until you turn it on in the app's settings. When it is on:</p>
  <ul>
    <li><strong>Forecast.</strong> The app asks MET Norway (the Norwegian Meteorological Institute, <code>api.met.no</code>) for a forecast over HTTPS. The request contains a rounded location (about 1 km), the app's name and version, and, as with any web request, your device's IP address. There is no account, and the app sends no identifier of you or your device.</li>
    <li><strong>Your location.</strong> If you choose "Use current location", the app asks for approximate location (<code>ACCESS_COARSE_LOCATION</code>) and reads one position when you open the home screen and the forecast is out of date. It never tracks you in the background. If you choose a city by name instead, no location permission is needed.</li>
    <li><strong>Place names.</strong> To show a place name, the app asks your phone's built-in geocoding service (the Android Geocoder, usually provided by Google Play services) for the name of the rounded position, and when you search for a city, the text you type may go to the same service. If it is not available, the app uses a list of cities stored in the app itself. Facet Launcher does not receive these requests.</li>
    <li><strong>Stored on your device.</strong> The app keeps the last couple of days of forecast so it can work out today's high and low, your units and your chosen city. This is not sent anywhere and is cleared when your location changes. Your current location is not included in backups.</li>
    <li><strong>Turning it off</strong> in the app's settings stops all of the above.</li>
  </ul>
  <p>Weather data is provided by MET Norway under the CC BY 4.0 license.</p>

  <h2>Daily photos</h2>
  <p>On the wallpaper screen, "Daily photos" lets you pick a wallpaper from Bing's photo of the day, Windows Spotlight and Unsplash. It is optional and makes no request until you open it (or turn on Daily wallpaper). When you do:</p>
  <ul>
    <li><strong>Photo lists.</strong> The app asks Microsoft, over HTTPS, for the photo lists: Bing's from <code>www.bing.com</code> and Windows Spotlight's from <code>fd.api.iris.microsoft.com</code>. The request contains a two-letter country code and a language, both taken from your phone's region and language settings, the app's name and version, and, as with any web request, your device's IP address. There is no account, and the app sends no identifier of you or your device.</li>
    <li><strong>Pictures.</strong> Small previews of the photos come from the same Microsoft hosts (<code>www.bing.com</code> and <code>res.public.onecdn.static.microsoft</code>). The full-size photo is downloaded only when you tap it, or, if you turn on Daily wallpaper, once a day to set as your wallpaper.</li>
    <li><strong>Unsplash.</strong> The Unsplash tab shows photos from Unsplash, listed through a service we operate. When you set one as your wallpaper, the app confirms with Google Play that the request comes from the genuine app, and the photo's use is reported to Unsplash, as its terms require. None of these requests contains an account or an identifier of you, and, as with any web request, your device's IP address is visible to the services involved.</li>
    <li><strong>Daily wallpaper.</strong> If you turn it on, the first time you open Facet each day it makes the same requests and downloads one photo, over Wi-Fi only unless you allow mobile data, and not in Battery Saver. It never starts in the background.</li>
    <li><strong>Stored on your device.</strong> The lists and previews, and any full-size photo you open, are kept in the app's cache for as long as the photo is still in the current list (a full-size Unsplash photo is kept for the day you opened it), so reopening the screen or the same photo makes no new request. Photos belong to their photographers and agencies and are shown with their credit. Microsoft's, Unsplash's and Google's own terms and privacy statements apply to their services.</li>
    <li><strong>Turning it off:</strong> do not open Daily photos, or turn Daily wallpaper off, and none of the above happens.</li>
  </ul>

  <h2>Data storage</h2>
  <p>Your settings, facets, dock and favorites layout, widget placements, and facet automation rules are stored in a local database on your device, using Android's standard app-private storage. This data is not accessible to other apps and is not transmitted anywhere. The weather feature's stored forecast lives in the same place, and the Daily photos lists, previews and any full-size photo you opened are kept in the app's cache while the photo is in the current list (a full-size Unsplash photo for the day you opened it). Uninstalling Facet Launcher removes it, following normal Android behavior.</p>

  <h2>App Vault</h2>
  <p>The App Vault is an optional list of apps you hide behind a 4-digit PIN. The list of hidden apps and a scrambled (salted, hashed) form of your PIN are kept in app-private storage on your phone, with the hash made using a key held by Android's secure hardware where the phone has it. They are never transmitted, and they are left out of Android's own backups, device transfers and the app's backup file, so a restored phone starts with no vault. The PIN only hides apps inside Facet Launcher: the apps stay installed and can still be opened from other launchers.</p>

  <h2>Backup and restore</h2>
  <p>If you use the app's backup feature, it creates a JSON file containing your settings and layout, which you choose where to save using Android's own file picker (for example, to your device storage or a cloud storage app you've installed). Facet Launcher does not upload this file anywhere itself. Where it ends up is entirely controlled by you, through the system file picker.</p>

  <h2>Third parties</h2>
  <p>Facet Launcher does not integrate any third-party analytics, advertising, or crash-reporting services. The outside services involved are Google Play, if you choose to buy Facet Pro, only if you turn weather on, MET Norway for the forecast and your phone's own geocoding service for place names, and only if you open Daily photos, Microsoft and Unsplash for the photos, and Google Play to confirm the app is genuine when you set an Unsplash photo. Nothing else leaves your device, so no other data is shared with any third party.</p>
  <p>If a search in the app drawer finds nothing and you tap "Search Play Store", the words you typed are handed to the Play Store app to search with (or to another app store, or your browser for Google Play's website, if there is no Play Store). That app handles the search under its own privacy policy. Facet Launcher sends nothing itself.</p>

  <h2>Children's privacy</h2>
  <p>Facet Launcher does not knowingly collect personal data from anyone, including children. The only data that can leave the device is the optional weather request described above, which contains a rounded location, and the optional Daily photos request, which contains a country code and language; neither contains a personal identifier.</p>

  <h2>Changes to this policy</h2>
  <p>If this policy changes, an updated version will be posted at this same URL with a revised "Last updated" date.</p>

  <h2>Contact</h2>
  <p>Questions about this policy can be sent to the developer via the <a href="https://discord.gg/BRjwWZ23E">Facet Launcher Discord server</a>.</p>
</main>'''

# ---------- terms.html ----------
missing = []

def req(key):
    v = TRADER[key]
    if isinstance(v, list):
        v = ", ".join(v)
    if not v:
        missing.append(key)
        return "[NOT SET]"
    return escape(v)

def opt_row(label, key):
    v = TRADER[key]
    return f"<li><strong>{label}:</strong> {escape(v)}</li>" if v else ""

terms_body = f'''<main class="wrap policy policy-main">
  <h1>Facet Launcher Terms of Service</h1>
  <p class="updated">Last updated: {escape(TERMS_LAST_UPDATED)}</p>

  <div class="summary">
    <strong>In short:</strong> Facet Launcher is free to use. Facet Pro is an optional one-time purchase made through Google Play. You can keep using the app as long as you follow these terms, and your legal rights as a consumer are not affected.
  </div>

  <h2>Using the app</h2>
  <p>You are granted a personal, non-exclusive, non-transferable licence to install and use Facet Launcher on your own Android devices. You may not copy, resell, decompile or redistribute the app except where the law allows it regardless of this term. Facet Launcher is installed through Google Play, and Google Play's terms also apply to that installation.</p>

  <h2>Facet Pro purchase</h2>
  <p>Facet Pro is an optional one-time purchase that unlocks additional features. The price shown in Google Play at the time of purchase is the price you pay, including any taxes Google Play adds. Payment, receipts, refunds and any withdrawal rights are handled by Google Play under its own terms and refund policy. The developer does not receive your payment details. Facet Pro is tied to your Google account and can be restored on other devices signed in to the same account.</p>

  <h2>Your consumer rights</h2>
  <p>If you are a consumer in the European Union, the United Kingdom or elsewhere, you have legal rights that these terms do not remove. These include the right to digital content that matches its description and works as it should, and, where it applies, a right to withdraw from the purchase within the period set by law. Nothing in these terms limits any right that cannot be limited by contract.</p>

  <h2>Features that depend on other services</h2>
  <p>Some features rely on services we do not control, such as Google Play for purchases, MET Norway for the optional weather forecast, and Microsoft and Unsplash for Daily photos. They may change or be unavailable, and that can affect those features. See the <a href="privacy-policy.html">Privacy Policy</a> for how data is handled.</p>

  <h2>Changes to the app and to Facet Pro</h2>
  <p>The app is in active development. Features may be added, changed or removed. We will not remove a Facet Pro feature you have paid for without good reason, such as a legal requirement or a change in the Android platform that makes it unworkable.</p>

  <h2>Warranty and liability</h2>
  <p>The app is provided as it is, to the extent the law allows. The developer is not liable for loss that was not reasonably foreseeable, or for loss of data stored outside the app. Nothing in these terms limits liability for death or personal injury caused by negligence, for fraud, or for anything else that cannot be limited by law.</p>

  <h2>Governing law</h2>
  <p>These terms are governed by the laws of {req("governing_law_country")}. If you are a consumer, you also keep the protection of the mandatory consumer laws of the country where you live, and you may bring a claim in the courts of that country.</p>

  <h2>Changes to these terms</h2>
  <p>If these terms change, the updated version will be posted at this same URL with a revised "Last updated" date. Changes do not apply to purchases you made before the change.</p>

  <h2>Contact and who provides the app</h2>
  <p>Facet Launcher is offered by the trader below, who acts in a professional capacity when selling Facet Pro. The full trader details are also shown on the Facet Launcher page in Google Play. Questions about these terms can be sent to the email below or through the <a href="{DISCORD_INVITE}">Facet Launcher Discord server</a>.</p>
  <ul>
    <li><strong>Name:</strong> {req("legal_name")}</li>
    <li><strong>Email:</strong> {req("email")}</li>
    {opt_row("VAT number", "vat_number")}
    {opt_row("Business registration number", "business_registration_number")}
  </ul>
</main>'''

pages = {
    "terms.html": page("Terms of Service — Facet Launcher", "The terms for using Facet Launcher and buying Facet Pro, and who the trader is.", "terms", terms_body),
    "index.html": page("Facet Launcher", "A minimal Android launcher built around how you use your phone. Switch your whole setup in one tap.", "home", index_body + CTA_SECTION),
    "features.html": page("Features — Facet Launcher", "Facets, 30+ clock styles, a smart app drawer, and a dedicated widgets screen.", "features", features_body + CTA_SECTION),
    "privacy-policy.html": page("Privacy Policy — Facet Launcher", "Facet Launcher has no accounts, ads or analytics and keeps your data on your device. Read the full privacy policy.", "privacy", policy_body),
}

for name, content in pages.items():
    with open(f"{ROOT}/{name}", "w") as f:
        f.write(content)
    print("wrote", name)

if missing:
    print(f"WARNING: fill in site_config.py before publishing; not set: {', '.join(sorted(set(missing)))}")
