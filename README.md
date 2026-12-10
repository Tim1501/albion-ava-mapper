<p align="center">
  <img src="app/static/icon.png" width="96" alt="Albion Ava Mapper icon">
</p>

<h1 align="center">Albion Ava Mapper - by ChanaMasala</h1>

<p align="center">Roads of Avalon zone finder and portal overlay for <b>Albion Online</b> on PC</p>

<p align="center">
  <a href="https://github.com/Tim1501/albion-ava-mapper/releases/latest"><b>Download the latest version</b></a>
  &nbsp;·&nbsp;
  <a href="https://youtu.be/2yMGWnGu_BQ"><b>Watch the video</b></a>
</p>

![Albion Ava Mapper](app/docs/screenshot.png)

## Video guide

New here? This video explains what the app does and how to use it.
Click the picture to watch it on YouTube.

<p align="center">
  <a href="https://youtu.be/2yMGWnGu_BQ">
    <img src="https://img.youtube.com/vi/2yMGWnGu_BQ/maxresdefault.jpg" width="640"
         alt="Albion Ava Mapper - video guide on YouTube">
  </a>
</p>

## What it does

Found a Roads of Avalon portal and want to know if the zone behind it is worth it?
Hover the portal on the map, press **F8**, and a small overlay shows what's inside:
chests, gathering spots, dungeons, where it connects, and how long the portal stays open.

- **All 400 Avalonian zones** with their chests (green, blue, gold, small and big), gathering spots (type and size), solo/group/elite dungeons and connection (Royal, Black zone, Hideout, Deeper)
- **F8 reads the portal tooltip** under your mouse and shows that zone on the overlay, with a countdown until the portal closes
- **Overlay in three sizes**: **Big** fits the black bars around an ultrawide (21:9) game; **Medium** and **Small** show only the important bits, for normal screens. It's click-through, so it never gets in the way, and it shows up in your screenshots
- **Search** type part of a name: `ce av` finds *Cetitos - Avixnum*
- **Filter and sort** by tier, connection, gold or blue chests, best loot first
- **Copy for Discord** a short summary of a zone, with a Discord timer for when the portal closes
- **Overview** with the best zones on the roads, top picks and what's new
- **Portal times in UTC**, the same clock the game uses
- **Saved zones**, **minimize to tray**, an **update notice** when a new version is out, and a one-click **bug report**

Everything comes from Albion's own game files (via [ao-bin-dumps](https://github.com/ao-data/ao-bin-dumps)), not from other sites.

![Overlay](app/docs/overlay.png)

## Before you start

> **English only.** F8 reads the text on your screen, so the game must be set to **English**.
> Searching zones works in any language.

> **"Windows protected your PC" / antivirus warning.** The app is free and not code-signed
> (signing costs money), so Windows SmartScreen and some antivirus programs warn about it.
> This is common for small, unsigned apps. If you trust it, click **More info > Run anyway**.
> The full source code is in this repository.

## Install

1. Download **Albion-Ava-Mapper-vX.Y.Z.zip** from the
   [latest release](https://github.com/Tim1501/albion-ava-mapper/releases/latest).
2. Right-click the zip > **Extract All**, and put the folder anywhere (e.g. your Documents).
3. Open the folder and double-click **Albion Ava Mapper.exe**. The first start also adds
   **Albion Ava Mapper - by ChanaMasala** to your Start menu and your desktop.

Everything stays in that one folder: the app (one file, **Albion Ava Mapper.exe**), and a `data`
folder with your settings, saved zones and logs. To remove it, delete the folder and the two shortcuts. If you move the folder,
use **Data > Make shortcuts** in the app to fix the shortcuts.

Needs Windows 10 or 11 with Microsoft Edge (already installed on almost every PC).
Nothing else to install.

**Updating:** when a new version is out, an **Update** button shows in the app's header.
Download the new zip and extract it over the old folder; your saved zones and settings stay.

## How to use it

1. Start the app. The main window and the overlay open.
2. In Albion, open the map and **hover a Roads of Avalon portal** so its tooltip shows
   (*Road of Avalon to …*, *Closes in …*).
3. Press **F8**. The overlay shows that zone and the portal's countdown: green while over an
   hour is left, orange under an hour, red in the last 15 minutes.

| Key | What it does |
|---|---|
| **F8** | Read the portal tooltip under the mouse |
| **F9** | Unlock the overlay to drag it somewhere else; press again to lock it |

**Overlay size** (Overlay page, or right-click the tray icon):

| Size | Pixels | Shows |
|---|---|---|
| **Big** (default) | 1000 × 96 | Everything: chests, gathering with names, dungeons, portal timer, last read |
| **Medium** | 600 × 64 | Zone, connection, chest and gathering icons with counts, portal timer |
| **Small** | 380 × 46 | Just the zone, its chests, what it connects to and its resources (no timer) |

Both keys can be changed on the **Overlay** page. That page also has show/hide, reset
position, a test read, and **What it read**: if a read misses, it shows exactly what the app saw.

Closing the main window (**X**) quits the app, overlay included. To keep the overlay while you
play without the main window, use the **⤓** button: it minimizes the app to the tray (the
"show hidden icons" area by the clock). Click the tray icon to open the window again.

**Safe to use:** the app only looks at the pixels around your mouse when you press F8, like a
screenshot, and keeps that image in memory only. It never touches the game's memory, network
traffic or input.

## Troubleshooting

- **Something's broken.** Open **Report a bug** in the app, write what happened and press
  **Create bug report**. A zip is saved on your Desktop; send it to **@ChanaMasala** on Discord.
- **Only the tray icon shows up, no window or overlay** (the log says *Failed to resolve
  Python.Runtime.Loader.Initialize*). Windows blocked the downloaded files. Quit the app from its
  tray icon, delete the folder, then right-click the downloaded zip, choose **Properties**, tick
  **Unblock**, press **OK** and unzip it again. Version 1.0.4 and newer fix this by themselves,
  and 1.0.6 and newer are a single exe that isn't affected.
- **F8 / F9 do nothing.** The app shows an orange warning when it can't use a key. Usually an
  older copy of the app is still running (quit it from its tray icon, or end it in Task Manager),
  or another program uses the same key (pick a different one on the Overlay page). If it still
  doesn't work, right-click **Albion Ava Mapper.exe** and choose **Run as administrator**.
- **F8 finds no zone.** The game must be in English, and the portal's tooltip must be showing
  next to the mouse. The Overlay page's **What it read** shows what the app saw.
- **The overlay is somewhere odd.** Use **Reset position** on the Overlay page or in the tray menu.

## Where the numbers come from

| What | Game file |
|---|---|
| Zone names, tier, type, resources, dungeon and gathering markers | `cluster/world.xml` |
| Which camps each zone places | `cluster/TNL-*.cluster.xml` |
| Chests inside each camp | `templates/*PVE*.template.xml` |

Chest colours follow the game's own chest names: plain = **green**, *Veteran* = **blue**,
*Elite* = **gold**; *Small* / *Medium* = **small** / **big**. After an Albion patch, use
**Data > Update zone data** in the app.

## Run from source (personal use)

Install [Python 3.10+](https://www.python.org/downloads/) and double-click
**app\Start from source.bat**.

Project folder: **Albion Ava Mapper.exe** (the 1-click app, built by `python app/release.py X.Y.Z --build`),
`app\` (all the code, icon, docs and license) and `data\` (made on first start).

## Support

I make this app as a hobby, in my free time. Bug fixes and new features can sometimes
take a while, thank you for your patience.

If the app helps you, please consider supporting it on PayPal:
**[paypal.me/DeepTak646](https://www.paypal.com/paypalme/DeepTak646)** (or the **Donate**
button in the app). Any amount is greatly appreciated. Supporters are listed on the app's
**Supporters** page; write the name and message you'd like in the PayPal note.

Found a bug or have an idea? Use **Report a bug** in the app, or message me on Discord: **@ChanaMasala**.

\- ChanaMasala

---

## License

**© 2026 ChanaMasala. All rights reserved.** The source code is public so you can see what the
app does, but it is **not** open source. In short (the full text is in [LICENSE](app/LICENSE)):

- **Free for personal use.** Use it, and change it on your own PC for yourself.
- **Ask first** (Discord: **@ChanaMasala**) before you share a copy or a changed version, reuse
  any part of it in another project, publish a fork or rebuild of it, or sell it.
- **No AI use without permission:** don't use this code to train an AI model, and don't have an
  AI copy, port or rebuild this app from it.

---

Not affiliated with Sandbox Interactive. Albion Online and its art are © Sandbox Interactive.
