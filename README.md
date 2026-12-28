<p align="center">
  <a href="https://portfolio-eosin-three-55.vercel.app/">
    <picture>
      <source media="(prefers-color-scheme: light)" srcset="./assets-live/hero-light.svg">
      <img src="./assets-live/hero-dark.svg" width="100%" alt="A cloud of points spells João Pedro. It turns a quarter and the same points spell Front End, then Back End, then Full Stack.">
    </picture>
  </a>
</p>

<p align="center">
  <b>Full-stack developer at <a href="https://tironitech.com/">TironiTech</a></b>, Brazil<br>
  <a href="#nexoria"><b>NEXORIA</b></a> &nbsp;·&nbsp;
  <a href="https://portfolio-eosin-three-55.vercel.app/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/jo%C3%A3o-pedro-ferreira-matos-37ba8b348/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="./resume.json">resume.json</a> &nbsp;·&nbsp;
  <a href="#take-a-number"><b>Put your avatar on this page</b></a>
</p>

Nothing is swapped in that animation. The points stay the same and only your side of them changes. Software is like that too: a button on one side, a transaction on the other. I work on both, and on the bugs that live in between.

## NEXORIA

<img src="./assets-live/nexoria.svg" width="100%" alt="NEXORIA, a game by TironiTech. In a pixel-art valley, villagers drink at the river, raise a cabin, flee a wolf at night, build a town and launch a rocket to a base on the Moon.">

**The biggest thing here: a valley where people live their own lives.** Its people get thirsty, make plans, hold grudges, fall in love and remember the wolf. You can talk to them, but you can't order them around. Leave the server running and the world goes on without you. Your own character can die while you're away.

<table>
<tr>
<td align="center" width="25%"><h3>473</h3>things to build</td>
<td align="center" width="25%"><h3>204,800</h3>map tiles</td>
<td align="center" width="25%"><h3>96</h3>people in one valley</td>
<td align="center" width="25%"><h3>125</h3>Rust tests</td>
</tr>
</table>

<img src="./assets-live/nexoria-clip.webp" width="100%" alt="Trailer footage: a hooded traveler at night, villagers by the river, a conversation with Bia about where to find water, a cabin going up, the wolf attack, and the title at sunset.">

### Nobody tells them what to do

Nine wants compete inside every villager. Personality, skills, fear, hunger and memory push each one up or down, and the strongest wins. It runs without any external model. An LLM can suggest a priority, but the engine still checks every action.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/mind-light.svg">
  <img src="./assets-live/mind-dark.svg" width="100%" alt="Three villagers decide in turn. Nine bars compete until one wins: the curious one explores, the ambitious one builds, the sociable one goes to meet someone.">
</picture>

<sub>The nine wants and the reasons come from the game's code. The bar lengths are an example.</sub>

### Three pieces of its soundtrack

I direct the music. These are the real recordings, drawn as sound.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/score-light.svg">
  <img src="./assets-live/score-dark.svg" width="100%" alt="Waveforms of three tracks: Um novo começo, Onde os morcegos cantam and Moinhos de vento.">
</picture>

<details>
<summary><b>How it's built</b></summary>
<br>

- **The server owns the truth.** A Rust process simulates the valley, checks every action and saves it to SQLite. If a write fails, the world pauses instead of losing history.
- **The client only draws and asks.** Godot talks to the server over WebSocket, on desktop and in the browser.
- **People know what they've seen.** Ask Bia for water and she names the map cells where she saw the river. She can't tell you about places she's never been.
- **Progress is a chain, not a menu.** Two ores and one firewood make one metal. Follow the chain far enough and it ends in a base on the Moon.

</details>

### Your turn: one day in the valley

You wake up by the river. Your thirst is at 59% and someone is chopping wood nearby.

<details>
<summary><b>Drink first</b></summary>
<br>

The water is cold. Bia is on the bank and says she saw tracks to the north. It'll be dark soon.

<details>
<summary>Ask Bia about the tracks</summary>
<br>

"Wolf," she says. "It came last night too." She's afraid, but she trusts you a little more now.

<details>
<summary>Light a fire together</summary>
<br>

Three stones, two firewood, one splinter. The wolf circles until dawn and leaves. In the morning Bia tells everyone what you did.

**You lived, and the valley remembers.** 🔥

</details>
<details>
<summary>Go looking for the wolf</summary>
<br>

You find it. You didn't bring a spear.

**You died brave.** Your story stays in Bia's memory. Scroll up and wake again.

</details>
</details>
<details>
<summary>Follow the tracks alone</summary>
<br>

They lead to a cave. Inside there's ore, enough for your first metal. Outside, something growls.

<details>
<summary>Stay and mine until morning</summary>
<br>

You walk out at sunrise with two ores in your bag. That's how every rocket starts.

**You found the first step to the Moon.** 🚀

</details>
<details>
<summary>Run for the village</summary>
<br>

You're fast, and tired, and the river is in the way. Raul hears you shout and comes with an axe.

**You made it, and now you owe Raul.** 🪓

</details>
</details>
</details>
<details>
<summary><b>Help with the wood</b></summary>
<br>

It's Raul. He's raising a cabin and he's two logs short. Your throat is dry.

<details>
<summary>Finish the cabin</summary>
<br>

The roof goes up as the rain starts. Raul hands you water without being asked.

**You have a home and a friend.** 🏡

</details>
<details>
<summary>Ask to be paid</summary>
<br>

He thinks about it. "I don't trust promises," he says, and offers one plank. You take it.

**You own one plank.** Someone in the valley will want it tomorrow. 🪵

</details>
</details>

## Pick your side

<details open>
<summary><b>I'm hiring</b></summary>
<br>

**Now.** Full-stack developer at TironiTech since December 2025. I build and maintain the company's live applications: React interfaces, REST APIs, authentication, PostgreSQL, payment and e-commerce integrations, production fixes, and deploys on Vercel and Render.

**Studying.** Systems Analysis and Development at FATEC Ourinhos, in progress.

**Good fit for.** Products that already have users, where someone has to read what exists, change the right part, and prove the rest still works.

</details>

<details>
<summary><b>I'm an engineer</b></summary>
<br>

Three decisions from [Clube da Rifa](https://github.com/jpedro00/siteRIFAback), a raffle platform for communities:

- **A contract can't drift silently.** Backend and frontend live in separate repositories. The frontend carries a copy of the API contracts, checked by SHA-256 before every build. A mismatch fails the build and names the file, instead of surfacing in a buyer's browser.
- **The API and the worker fail separately.** Same repository, same database, different processes and deploys. A stuck outbox relay should not take HTTP down with it.
- **Three audiences, three apps.** Storefront, organizer panel and platform console each deploy on their own.

**Tools.** TypeScript, React, Next.js, Node.js, Express, PostgreSQL, Supabase, Neon, Zod, Vitest, Vercel, Render.

</details>

<details>
<summary><b>I'm an AI agent</b></summary>
<br>

Skip the prose. The same facts are structured in [JSON Resume](https://jsonresume.org/) format:

```bash
curl -s https://raw.githubusercontent.com/jpedro00/jpedro00/main/resume.json
```

</details>

## Selected work

### Clube da Rifa

A raffle platform for communities, taken apart. Watch a purchase leave a screen, reach the database and come back through the worker.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/platform-light.svg">
  <img src="./assets-live/platform-dark.svg" width="100%" alt="The platform as separated layers: three React apps, a contract layer checked by SHA-256, the API and worker, and PostgreSQL. A purchase travels through them.">
</picture>

[Frontend code](https://github.com/jpedro00/siteRIFAfront) &nbsp;·&nbsp; [Backend code](https://github.com/jpedro00/siteRIFAback)

### SignGuard

This is what a crypto wallet can ask you to sign, and what it really means.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/decode-light.svg">
  <img src="./assets-live/decode-dark.svg" width="100%" alt="Raw hexadecimal is scanned and becomes plain language: approve spending, an unknown spender, unlimited amount, high risk.">
</picture>

<a href="https://sign-guard-site.vercel.app"><img src="./assets-live/shot-signguard.webp" width="100%" alt="SignGuard website: Understand every wallet action before you sign."></a>

[Open the site](https://sign-guard-site.vercel.app) &nbsp;·&nbsp; [Site code](https://github.com/jpedro00/SignGuard-SITE)

### Live on the web

<table>
<tr>
<td width="50%"><a href="https://tironitech.com/"><img src="./assets-live/shot-tironitech.webp" width="100%" alt="TironiTech website home page"></a></td>
<td width="50%"><a href="https://portfolio-eosin-three-55.vercel.app/"><img src="./assets-live/shot-portfolio.webp" width="100%" alt="João Pedro's portfolio website"></a></td>
</tr>
<tr>
<td valign="top"><b><a href="https://tironitech.com/">TironiTech</a></b><br>The company website, in three languages, with Three.js and conversion tracking. <a href="https://github.com/jpedro00/tironitech">Code</a></td>
<td valign="top"><b><a href="https://portfolio-eosin-three-55.vercel.app/">Portfolio</a></b><br>One animation loop drives color, light and type weight. More case studies live there. <a href="https://github.com/jpedro00/PORTFOLIO_">Code</a></td>
</tr>
</table>

### Also on the bench

<a href="https://agrogestor-front.vercel.app"><img src="./assets-live/shot-agrogestor.webp" width="100%" alt="AgroGestor home page: Seu campo. Seus negócios. Novas possibilidades."></a>

**[AgroGestor](https://agrogestor-front.vercel.app)** is a prototype for running a farm and trading what it produces, on web and mobile from one Expo codebase. Sign-in is real, the business data is still demo. [Code](https://github.com/jpedro00/AgrogestorFRONT)

**[PromptMaster](https://github.com/jpedro00/promptmaster)** is a prompt library with a scroll-driven 3D landing page, built with Next.js.

**[DNA Analyzer](https://github.com/jpedro00/TRABALHO_ALECAO_ADS2)** registers, sorts and compares DNA sequences in plain C. A team project at FATEC.

## How I fix things

Most of my work happens inside systems that already exist, so the smallest correct change wins.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/debug-light.svg">
  <img src="./assets-live/debug-dark.svg" width="100%" alt="A scan crosses a field of dots, finds the broken one, fixes only that dot, then verifies all the others.">
</picture>

## What I build with

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/orbit-light.svg">
  <img src="./assets-live/orbit-dark.svg" width="100%" alt="A dotted globe turns with sixteen tools in orbit, front end in orange and back end in blue: React, TypeScript, Next.js, CSS, Three.js, GSAP, Vite, Vercel, PostgreSQL, Node.js, Express, Supabase, REST APIs, Webhooks, Neon and Render.">
</picture>

## The last year, from two sides

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/year-light.svg">
  <img src="./assets-live/year-dark.svg" width="100%" alt="Contributions from the last year as dots. From the front they form a calendar; from the side they stack into weekly totals.">
</picture>

<!-- year:start -->
Each dot is 2 contributions. From the front, the day it happened. From the side, how much that week took. **1,600** in the last year over **186** active days; the tallest week, starting December 20, holds **210**.
<!-- year:end -->

## When the work happens

One dot per commit, 206 of them, from 11 of my public repositories. Mornings win: 10 and 11 o'clock hold a third of everything.

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/clock-light.svg">
  <img src="./assets-live/clock-dark.svg" width="100%" alt="A 24-hour dial with one dot per commit. The longest spokes are at 10 and 11 in the morning.">
</picture>

## Take a number

This part is a real system, and you can use it. Pick a free number and press **Create** on the page that opens. A workflow settles who got there first, puts your avatar here and answers you.

<!-- wall:start -->
<table>
<tr><td align="center" width="84"><a href="https://github.com/jpedro00"><img src="https://github.com/jpedro00.png?size=72" width="36" height="36" alt="00, taken by jpedro00"></a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+01&body=Press+Create+to+take+this+number.">01</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+02&body=Press+Create+to+take+this+number.">02</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+03&body=Press+Create+to+take+this+number.">03</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+04&body=Press+Create+to+take+this+number.">04</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+05&body=Press+Create+to+take+this+number.">05</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+06&body=Press+Create+to+take+this+number.">06</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+07&body=Press+Create+to+take+this+number.">07</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+08&body=Press+Create+to+take+this+number.">08</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+09&body=Press+Create+to+take+this+number.">09</a></td></tr>
<tr><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+10&body=Press+Create+to+take+this+number.">10</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+11&body=Press+Create+to+take+this+number.">11</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+12&body=Press+Create+to+take+this+number.">12</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+13&body=Press+Create+to+take+this+number.">13</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+14&body=Press+Create+to+take+this+number.">14</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+15&body=Press+Create+to+take+this+number.">15</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+16&body=Press+Create+to+take+this+number.">16</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+17&body=Press+Create+to+take+this+number.">17</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+18&body=Press+Create+to+take+this+number.">18</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+19&body=Press+Create+to+take+this+number.">19</a></td></tr>
<tr><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+20&body=Press+Create+to+take+this+number.">20</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+21&body=Press+Create+to+take+this+number.">21</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+22&body=Press+Create+to+take+this+number.">22</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+23&body=Press+Create+to+take+this+number.">23</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+24&body=Press+Create+to+take+this+number.">24</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+25&body=Press+Create+to+take+this+number.">25</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+26&body=Press+Create+to+take+this+number.">26</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+27&body=Press+Create+to+take+this+number.">27</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+28&body=Press+Create+to+take+this+number.">28</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+29&body=Press+Create+to+take+this+number.">29</a></td></tr>
<tr><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+30&body=Press+Create+to+take+this+number.">30</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+31&body=Press+Create+to+take+this+number.">31</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+32&body=Press+Create+to+take+this+number.">32</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+33&body=Press+Create+to+take+this+number.">33</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+34&body=Press+Create+to+take+this+number.">34</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+35&body=Press+Create+to+take+this+number.">35</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+36&body=Press+Create+to+take+this+number.">36</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+37&body=Press+Create+to+take+this+number.">37</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+38&body=Press+Create+to+take+this+number.">38</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+39&body=Press+Create+to+take+this+number.">39</a></td></tr>
<tr><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+40&body=Press+Create+to+take+this+number.">40</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+41&body=Press+Create+to+take+this+number.">41</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+42&body=Press+Create+to+take+this+number.">42</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+43&body=Press+Create+to+take+this+number.">43</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+44&body=Press+Create+to+take+this+number.">44</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+45&body=Press+Create+to+take+this+number.">45</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+46&body=Press+Create+to+take+this+number.">46</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+47&body=Press+Create+to+take+this+number.">47</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+48&body=Press+Create+to+take+this+number.">48</a></td><td align="center" width="84"><a href="https://github.com/jpedro00/jpedro00/issues/new?title=claim+49&body=Press+Create+to+take+this+number.">49</a></td></tr>
</table>

**49** of 50 still free.
<!-- wall:end -->

<sub>No GIFs and no JavaScript: 3D projection drawn as plain SVG. The year redraws itself every week. <a href="./engine">Read the engine</a>.</sub>
