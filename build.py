"""Writes the three pages. Run: python build.py"""
from pathlib import Path

ISSUES = "https://github.com/gabriellampertmoisi-netizen/jarvis-site/issues"
CONTACT = f'Ask on the <a href="{ISSUES}">contact page</a>. It is public, so leave out private information.'
PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{about}">
<meta name="google-site-verification" content="wS5ghx-h4FKd2zJXVgihtysFiT9tE7HQZ_aybPjhAXI" />
<link rel="stylesheet" href="style.css">
</head>
<body>
<header><nav><a href="./">Jarvis</a><a href="privacy.html">Privacy policy</a><a href="terms.html">Terms of service</a></nav></header>
<main>
{body}
</main>
<footer class="quiet">Jarvis is a personal project. It is not made or approved by Google.</footer>
</body>
</html>
"""

HOME = """<h1>Jarvis</h1>
<p>Jarvis is a personal assistant for Windows. You talk or type to it, and it helps with your day and your PC. It runs on your own computer.</p>
<h2>What it does with your Google account</h2>
<p>Connecting Google is optional, and you choose what to allow. Jarvis can then:</p>
<ul>
<li><b>Calendar:</b> show, add, change and delete events, and remind you before they start</li>
<li><b>Drive and Docs:</b> find, read and download your files, and create or upload new ones</li>
<li><b>Gmail:</b> search and read your email, and send email for you</li>
<li><b>Tasks:</b> show, add and complete tasks</li>
<li><b>Contacts:</b> look up an email address or phone number</li>
<li><b>Google Assistant:</b> send commands to your smart home devices</li>
</ul>
<p>Jarvis asks you before it sends an email, uploads a file, invites people, or changes or deletes an event.</p>
<h2>What else it does</h2>
<p>It answers questions, keeps notes and reminders, runs focus timers, makes flashcards, writes meeting notes, converts files, shows 3D models and controls apps on your PC.</p>
<h2>Your data</h2>
<p>There is no Jarvis server and no Jarvis account. What Jarvis reads for you is sent to Google Gemini, the AI that writes its answers. The <a href="privacy.html">privacy policy</a> explains this in full.</p>
<h2>Questions</h2>
<p>""" + CONTACT + """</p>"""

PRIVACY = """<h1>Privacy policy</h1>
<p class="quiet">Last updated: 29 December 2026</p>
<p>Jarvis is a program that runs on your own Windows PC. There is no Jarvis server. The people who make or share Jarvis do not receive your data and cannot see it.</p>

<h2>Google data that Jarvis uses</h2>
<p>If you connect your Google account, Jarvis uses only what you allow, and only to do what you ask or to show it to you in the app.</p>
<div class="table"><table>
<tr><th>Data</th><th>What Jarvis does with it</th></tr>
<tr><td>Your email address</td><td>Shows which account is connected</td></tr>
<tr><td>Calendar events</td><td>Shows, adds, changes and deletes events; checks for events that start soon and reminds you; lists today's events in your daily briefing</td></tr>
<tr><td>Google Drive files</td><td>Finds, reads and downloads files; creates and uploads new files. It can only change files that it made</td></tr>
<tr><td>Gmail</td><td>Searches and reads messages; sends messages after you approve them</td></tr>
<tr><td>Google Tasks</td><td>Shows, adds and completes tasks</td></tr>
<tr><td>Contacts</td><td>Looks up contact details. It cannot change them</td></tr>
<tr><td>Google Assistant</td><td>Sends your smart home commands and reads the reply</td></tr>
</table></div>

<h2>What is sent to Google Gemini</h2>
<p>Jarvis uses Google Gemini to understand you and to write its answers. When you ask about your email, files, events, tasks or contacts, the parts Jarvis reads to answer are sent to Gemini, along with your conversation. This also covers the replies from Google Assistant.</p>
<p>It is sent with your own Gemini key, under <a href="https://ai.google.dev/gemini-api/terms">Google's Gemini API terms</a>. <b>If you use Gemini for free, those terms let Google use what is sent to improve its products, and people may read it.</b> Google has different terms for paid use. If you do not want this, do not connect the services you want to keep private.</p>

<h2>Where your data is kept</h2>
<ul>
<li><b>Google sign-in:</b> kept on your PC, encrypted for your Windows account. Jarvis never sees your Google password.</li>
<li><b>Chats, memories and the action log:</b> kept in the Jarvis folder on your PC. They can contain Google data, such as an answer about an email. They are not encrypted by Jarvis.</li>
<li><b>Files from Drive:</b> saved in your Downloads folder when you ask for them.</li>
</ul>

<h2>Who else gets data</h2>
<p>Your Google data is not sold, not used for advertising, and not shared with anyone except Google, as described above, and the people you choose, for example when you send an email or invite someone.</p>
<p>Some features that do not use your Google account contact other services, such as weather, web search and 3D model libraries. They receive what is needed for the request, such as a place name or your search words.</p>
<p>Jarvis's use and transfer of information received from Google APIs is meant to follow the <a href="https://developers.google.com/terms/api-services-user-data-policy">Google API Services User Data Policy</a>, including the Limited Use requirements.</p>

<h2>How to delete your data</h2>
<ul>
<li><b>Disconnect Google:</b> in Jarvis, open Apps, then Google, and press Disconnect. This deletes the sign-in from your PC and asks Google to cancel the access. You can also remove Jarvis in <a href="https://myaccount.google.com/connections">your Google account</a>.</li>
<li><b>Delete chats, memories and logs:</b> in Jarvis, open Settings, then Privacy. You can also have old chats and logs deleted automatically.</li>
<li><b>Delete everything:</b> delete the Jarvis folder, and any files Jarvis saved elsewhere, such as in Downloads.</li>
</ul>

<h2>Changes</h2>
<p>If Jarvis starts to use data in another way, this page and the date at the top will change first.</p>
<h2>Questions</h2>
<p>""" + CONTACT + """</p>"""

TERMS = """<h1>Terms of service</h1>
<p class="quiet">Last updated: 29 December 2026</p>
<p>By using Jarvis, you agree to these terms.</p>
<h2>What Jarvis is</h2>
<p>Jarvis is a free personal project that runs on your own PC. It comes without support, and it can change or stop at any time.</p>
<h2>What you are responsible for</h2>
<ul>
<li>Use Jarvis only with accounts, files and PCs you are allowed to use.</li>
<li>Read what Jarvis asks before you approve it. Actions such as sending an email or deleting a file cannot always be undone.</li>
<li>Get consent before you record a meeting or call.</li>
<li>Keep your Gemini key private. You are responsible for its use and any costs.</li>
<li>Do not use Jarvis to break the law, harm others or send spam.</li>
</ul>
<h2>Mistakes</h2>
<p>Jarvis uses AI, which can be wrong. Check anything important, and do not rely on it for medical, legal, financial or safety decisions.</p>
<h2>Other services</h2>
<p>Jarvis works with services such as Google and Gemini. Their own terms apply when you use them through Jarvis, and they can change or stop.</p>
<h2>No warranty</h2>
<p>Jarvis is provided as it is, without any warranty. As far as the law allows, the people who make or share it are not liable for damage or loss caused by using it. Nothing here limits rights that the law does not allow to be limited.</p>
<h2>Ending your use</h2>
<p>You can stop at any time: disconnect your Google account and delete the Jarvis folder.</p>
<h2>Privacy</h2>
<p>The <a href="privacy.html">privacy policy</a> explains how your data is used.</p>
<h2>Questions</h2>
<p>""" + CONTACT + """</p>"""

for name, title, about, body in (
    ("index", "Jarvis: a personal assistant for Windows", "What Jarvis does and how it uses your Google account.", HOME),
    ("privacy", "Privacy policy - Jarvis", "How Jarvis uses, stores and shares your data.", PRIVACY),
    ("terms", "Terms of service - Jarvis", "The terms for using Jarvis.", TERMS),
):
    Path(__file__).with_name(f"{name}.html").write_text(PAGE.format(title=title, about=about, body=body), encoding="utf-8", newline="\n")
