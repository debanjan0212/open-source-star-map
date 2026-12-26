# How it works

Four pictures, from far to near. If you only read one, read the first.

## 1. Who talks to whom

```mermaid
flowchart LR
  you(["You, in a browser"]) -->|open the page| map["Star map<br/>one web page"]
  gh["GitHub<br/>projects and people counts"] -->|once a day| map
  map -->|the real link, no form| repo["The project you wanted"]
```

Your browser never talks to GitHub's API. We ask once a day and everybody reads the same small files. So the page stays fast, and nobody hits a limit.

## 2. The parts

```mermaid
flowchart TB
  subgraph daily["Once a day, on GitHub Actions"]
    c["tools/collect.py<br/>counts projects and cities"]
    q["tools/find.py<br/>best projects for 26 kinds of work"]
  end
  subgraph site["GitHub Pages, plain files"]
    h["index.html<br/>the whole page"]
    d["data.json, find.json<br/>change every day"]
    f["maps, fonts, Earth pictures<br/>almost never change"]
  end
  c --> d
  q --> d
  d --> h
  f --> h
```

There is no server of ours. If the daily job fails, yesterday's files stay up. The page gets old, it does not go down.

## 3. Inside the page

```mermaid
flowchart LR
  t["The clock"] --> a["Where the Sun is<br/>worked out from date and time"]
  a --> e["The Earth<br/>three.js"]
  d["data.json"] --> l["Lists and bundles"]
  q["find.json"] --> r["The finder<br/>your own words, or filters"]
  r --> o["Links, prompt, CSV, saved list"]
  d --> e
  m["maps.json"] --> k["City map<br/>drawn on a canvas"]
  a -->|is it day there?| k
```

The page guesses your side of the world from your time zone. It never asks for your location.

## 4. What happens every morning

```mermaid
sequenceDiagram
  participant J as Daily job
  participant G as GitHub
  participant P as Live page
  J->>P: give me yesterday's data
  J->>G: what is new, how many stars, how many people
  J->>J: is it complete? does it look right?
  alt looks right
    J->>P: put up the new files
  else something is off
    J->>P: change nothing
  end
```

## Why we did it this way

| We chose | Instead of | Because |
| --- | --- | --- |
| One HTML file | React and a build | You can read it top to bottom, and it will still open in ten years. |
| Plain JSON files | A database | About 3,000 projects. A file is enough, and nobody has to log in. |
| Showing the city only | Showing people | Nobody agreed to be put on a map. |

## Where the numbers can be wrong

- GitHub search sometimes returns fewer results when it is busy. The job tries again three times, then stops.
- The line between day and night is worked out with a short formula. It can be off by a few minutes.
