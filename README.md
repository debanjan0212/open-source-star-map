# Open source star map

A living Earth that shows you which free software is taking off today, and how to run it.

![The Earth at noon in India, with lines between developer cities](docs/img/earth.jpg)

You have seen those reels. "Comment AI and I will send you the link." You comment, you wait, you get a form.

This page is the other way. The link is right there. Open it, try it, close it.

## What you can do here

| Page | What it is for |
| --- | --- |
| **World** | The Earth as it is right now. Day where it is day, night where it is night. |
| **Any of 30 cities** | Tap Bengaluru and you get only Bengaluru, with its wards and how many developers say they live there. |
| **Bundles** | Pick a goal, like "start a YouTube channel". You get the few free tools you need, not two hundred. |
| **New** | Projects born this month, sorted by stars a day. |
| **Run** | Steps for Mac, Windows, Linux and a virtual machine. |
| **Cost** | What an AI model will really cost you in a month. |
| **DR** | Switch off a cloud and watch what the backup does. |
| **Sky** | The stars over your head right now with their names, the planets where they really are, and the asteroids passing by. |

![The night sky over India with star names and the Moon](docs/img/above.jpg)

![The planets round the Sun, with their distance from us](docs/img/sky.jpg)

## Run it on your laptop

You need Python 3. Nothing to install.

```bash
git clone https://github.com/debanjan0212/open-source-star-map.git
cd open-source-star-map/site
python3 -m http.server 8000
```

Open http://localhost:8000. You should see the Earth in a few seconds.

Opening the file with a double click will not work, because browsers block a page from reading files next to it.

## Get fresh numbers

```bash
python3 tools/collect.py site/data.json new.json && mv new.json site/data.json
python3 tools/nasa.py site/sky.json
```

The first one takes about six minutes, because GitHub allows only so many questions a minute. If something looks wrong it stops and keeps your old file.

## Please know this before you trust it

- **Stars are noise, not quality.** They can also be bought. We show them because they show what people are looking at.
- **City numbers are people who wrote that city in their profile.** Many people write nothing. So the real number is higher.
- **The moving lines and the lights inside a city are only for the look.** They are not live traffic and not people's homes.
- **Most tools here are read about, not tested by me.** The ones I ran myself say so on the page.
- **The translations were made with AI.** If a line sounds odd in your language, please fix it. It is a one line change.

## How it is built

One HTML file. No framework, no build step, no database, no tracking, no cookies. Read [how it works](docs/architecture.md), it has pictures. Read [how we got here](docs/story.md) if you like stories, and the [notes](docs/notes.md) for what changed and why.

## Want to help?

Yes please. A better one line description or a fixed translation is as welcome as code. Start with [CONTRIBUTING.md](CONTRIBUTING.md).

The code is under the [MIT licence](LICENSE). The pictures, fonts and data belong to the people in [CREDITS.md](CREDITS.md).

Built by [Debanjan Das](https://github.com/debanjan0212) in Bengaluru, with Claude as the pair programmer.
