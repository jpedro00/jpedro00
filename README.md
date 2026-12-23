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
  <a href="https://portfolio-eosin-three-55.vercel.app/">Portfolio</a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/jo%C3%A3o-pedro-ferreira-matos-37ba8b348/">LinkedIn</a> &nbsp;·&nbsp;
  <a href="./resume.json">resume.json</a>
</p>

Nothing is swapped in that animation. The points stay the same and only your side of them changes. Software is like that too: a button on one side, a transaction on the other. I work on both, and on the bugs that live in between.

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

**Clube da Rifa** &nbsp; [`frontend`](https://github.com/jpedro00/siteRIFAfront) [`backend`](https://github.com/jpedro00/siteRIFAback)<br>
Community raffle platform: three React apps, an Express API, a background worker and PostgreSQL.

**SignGuard** &nbsp; [`site`](https://github.com/jpedro00/SignGuard-SITE)<br>
Reads a crypto wallet request before you sign it and explains what you are actually authorizing. This repository is its website.

**TironiTech** &nbsp; [`site`](https://github.com/jpedro00/tironitech) [`live`](https://tironitech.com/)<br>
The company website, in three languages, with Three.js scenes and conversion tracking.

**Portfolio** &nbsp; [`code`](https://github.com/jpedro00/PORTFOLIO_) [`live`](https://portfolio-eosin-three-55.vercel.app/)<br>
One animation loop drives color, light and type weight across the whole site. More case studies live there.

## The last year, from two sides

<picture>
  <source media="(prefers-color-scheme: light)" srcset="./assets-live/year-light.svg">
  <img src="./assets-live/year-dark.svg" width="100%" alt="Contributions from the last year as dots. From the front they form a calendar; from the side they stack into weekly totals.">
</picture>

<!-- year:start -->
Each dot is one contribution. From the front, the day it happened. From the side, how much that week took. **1,472** in the last year over **181** active days; the tallest week, starting June 21, holds **141**.
<!-- year:end -->

<sub>No GIFs and no JavaScript: 3D projection baked into plain SVG paths, redrawn weekly from public data. <a href="./engine/build.py">Read the engine</a>.</sub>
