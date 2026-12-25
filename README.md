<div align="center">

# Open source star map

**Tell it your work. Get the right free tools, with the real links.**

[Open the page](https://debanjan0212.github.io/open-source-star-map/), from 1 January 2027 · [How it works](docs/architecture.md) · [The story](docs/story.md) · [What is next](docs/roadmap.md) · [Help out](CONTRIBUTING.md)

<img src="docs/img/tour.webp" width="920" alt="Someone picks film, Claude and skills, gets the best 20, and copies them as a prompt">

</div>

You have seen those reels. "Comment AI and I will send you the link." You comment, you wait, you get a form.

This is the other way. The link is right there. Open it, try it, close it.

## How to use it

1. **Pick your work.** 26 kinds, from film and factory to health, law and space.
2. **Pick your AI.** Claude, Codex, Cursor, Gemini, or none.
3. **Pick the kind.** Skills, MCP servers, agents, rules, or full apps.
4. **Take the best 20.** Open the links, copy them as a prompt for your AI, download a CSV, or save them. You can look at the whole list too.

Already have some? Paste their names and it skips them.

There is more when you have time: how to run a tool on Mac, Windows or Linux, what an AI model will cost you, what happens when a cloud goes down, and your own city on the map.

<p align="center">
<img src="docs/img/city.jpg" width="49%" alt="Bengaluru with its wards and how many developers say they live there">
<img src="docs/img/above.jpg" width="49%" alt="The night sky over India with star names and the Moon">
</p>

## Five workers, one of them human

| Worker | What it does | Today |
| --- | --- | --- |
| **Scout** | Finds what is taking off | Working |
| **Builder** | Tries it and shows a small proof | First proof done |
| **Reel maker** | Turns the proof into a short video | Getting ready |
| **Human** | Looks at it and says yes or no | Always |
| **Analyst** | Sees what people liked | Starts with the first reel |

The plan is simple. The agents do about 95 percent. The last 5 percent is a person, and that part is not optional.

**A human must say yes before** anything is posted, any money is spent, any code is merged, or a voice is used.

## What you need

| To do this | You need | Sign in |
| --- | --- | --- |
| Use the page | A browser | No |
| Run it on your laptop | Git and Python 3 | No |
| Refresh the numbers | The same, and about 25 minutes | No |
| Put up your own copy | A GitHub account | GitHub |
| Make reels like ours | A Mac with [Voicebox](https://github.com/jamiepine/voicebox) for your own voice, ffmpeg, and Claude to do the work | Claude, Instagram and Buffer |

No cloud account, no database and no AI key for the page itself. AI video is extra, it is paid, and you can skip it.

## Run it on your laptop

```bash
git clone https://github.com/debanjan0212/open-source-star-map.git
cd open-source-star-map/site
python3 -m http.server 8000
```

Open http://localhost:8000. You should see the Earth in a few seconds. A double click on the file will not work, because browsers stop a page from reading the files next to it.

<details>
<summary><b>Get fresh numbers</b></summary>

```bash
cd ..
python3 tools/collect.py site/data.json new.json && mv new.json site/data.json
python3 tools/nasa.py site/sky.json
python3 tools/find.py find.json && mv find.json site/find.json
```

The first one is slow because GitHub allows only so many questions a minute. If something looks wrong it stops and keeps your old file.
</details>

<details>
<summary><b>Put up your own copy</b></summary>

1. Fork this repo.
2. Go to Settings, Pages, and choose **GitHub Actions** as the source.
3. Go to Settings, Secrets and variables, Actions, Variables. Add one called `SITE` with the value `on`.
4. Open the Actions tab, allow workflows, and run **Site** once.

It then refreshes itself every morning.
</details>

## Please know this before you trust it

- **Best does not mean tested.** It means many stars, changed recently, and a clear licence. Stars can be bought. A skill or an MCP server can run commands on your computer, so read it first.
- **Nothing you pick or type is sent to us.** There is no login today. Your saved list stays in your browser.
- **City numbers are people who wrote that city in their profile.** Many write nothing, so the real number is higher.
- **The moving lines are only for the look.** They are not live traffic.
- **Most tools here are read about, not tested by me.** The ones I ran say so on the page.
- **The translations were made with AI.** If a line sounds odd in your language, please fix it.

## Thank you

One HTML file. No framework, no tracking, no cookies. The code is under the [MIT licence](LICENSE). The pictures, fonts and data belong to the people in [CREDITS.md](CREDITS.md). Found something unsafe? [Tell me privately](SECURITY.md).

Built by [Debanjan Das](https://github.com/debanjan0212) in Bengaluru, with Claude as the pair programmer.
