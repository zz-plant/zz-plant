<div align="center">

# Kanav Jain

Independent product builder and researcher. I build healthcare technology that makes better care require less work, and I study why better tools can still add work. I spent 14 years in healthcare technology, at Epic, Doximity, CancerCompass, Transcarent and Andwise. Since 2024 I've been building the projects below on my own.

<p>
  <a href="https://kanav.net">kanav.net</a> ·
  <a href="https://thecrumple.zone">The Crumple Zone</a> ·
  <a href="https://ethotechnics.org">Ethotechnics</a> ·
  <a href="https://nextconsensus.com">NextConsensus</a> ·
  <a href="https://joinandwise.com">Andwise</a> ·
  <a href="https://x.com/kanavjain">X</a>
</p>

</div>

## NextConsensus

<a href="https://nextconsensus.com/forecast/ff-001/"><img src="docs/assets/nextconsensus.png" alt="Forecast FF-001 on nextconsensus.com, with three numbered marks. 1: We say 75%. 2: three simpler guesses, a base rate of 62%, the calendar alone at 40%, and the same evidence without the method at 80%. 3: a timeline from August 17, 2026, when it was registered, to the July 31, 2027 deadline" width="720"></a>

<sub><b>1</b> The number, registered before the deadline. <b>2</b> Simpler guesses to score it against. <b>3</b> The day it has to be right by.</sub>

NextConsensus puts a number on whether the FDA, NICE, a guideline committee or a payer will act by a set date. Each forecast is registered and hashed before its deadline, so you can check that nothing was edited, and the result is posted next to it afterward. It's for market access, HEOR and regulatory teams working to a date.

It also answers the question in reverse: what was public about a drug on a given day, and what only came out later. [Refract](https://github.com/zz-plant/refract), listed below, is the open-source engine behind part of that record.

[nextconsensus.com](https://nextconsensus.com) · [All forecasts](https://nextconsensus.com/forecast/) · [How they turned out](https://nextconsensus.com/track-record/)

---

## Ambit

<a href="https://ambit.kanav.net/?demo=1"><img src="docs/assets/ambit.gif" alt="Ambit's capability map for one developer setup: simulating a next step highlights the two capabilities it would unlock, and switching off Shell Execution turns the nine capabilities that depend on it red" width="720"></a>

Reads the MCP configs of 16 AI agents, Claude Code, Cursor and Codex among them, into one local map. It shows which servers answer their checks (`ambit verify`), where configs have drifted apart, how much context each server uses, and what stops working if one piece fails. Nothing is uploaded.

Ambit is also an MCP server. An agent can ask what it can do before it tries, and when it hits a limit, propose a config change that waits for your approval.

`npx ambit-cli` or `brew install zz-plant/tap/ambit`

[**Live demo**](https://ambit.kanav.net/?demo=1) · [zz-plant/ambit](https://github.com/zz-plant/ambit) · MIT

---

## Governance and infrastructure

- **Ethotechnics**: draft standards and tools for correcting automated systems after deployment. [ethotechnics.org](https://ethotechnics.org) · [zz-plant/ethotechnics.org](https://github.com/zz-plant/ethotechnics.org)
- **tear-health**: tests what a clinical AI agent does when the patient's chart changes partway through a task. All patients are made up. [Replay a failure](https://zz-plant.github.io/tear-health/replay/) · [zz-plant/tear-health](https://github.com/zz-plant/tear-health) · MIT
- **Clinical Calculation Evidence**: a "show your work" record for medical math, so a dose or score can be replayed and checked offline. Early draft, not for clinical use. [zz-plant/clinical-calculation-evidence](https://github.com/zz-plant/clinical-calculation-evidence) · Apache-2.0
- **Cedar Never-Allow**: proves that a set of Cedar access policies can never allow a request you've ruled out, or shows you the exact request that gets through. [zz-plant/cedar-never-allow](https://github.com/zz-plant/cedar-never-allow) · Apache-2.0
- **Refract**: `git log` for public knowledge. Shows how a wiki page's sentences and citations changed, revision by revision, as data you can check. [zz-plant/refract](https://github.com/zz-plant/refract) · AGPL-3.0
- **Fast Harm, Slow Repair**: a draft protocol for testing whether a healthcare AI workflow really corrects itself after its record turns out to be wrong. [zz-plant/fast-harm-slow-repair](https://github.com/zz-plant/fast-harm-slow-repair)

---

## Lab and elsewhere

### Stims

<a href="https://toil.fyi"><img src="docs/assets/stims.webp" alt="Stims playing Shifter's Curlique: the live editor opens beside the visual, a spin equation is added while it plays, and a share link carrying the edit is copied" width="720"></a>

<sub>Play, edit, share. Shown at 2× speed.</sub>

Plays the original MilkDrop `.milk` presets in the browser, with no conversion step. The catalog has 1,790 presets, and audio can come from a browser tab, a YouTube link, the microphone, a local file or a built-in demo loop.

The editor opens a preset's source while it runs, with completions, compiler diagnostics, and sliders for zoom, warp, rotation and decay. The address bar holds the whole session, edits included, so a copied link opens the edited preset for anyone. Presets measured as frequent flashers carry a warning and can be hidden. For live sets there is WebMIDI controller mapping, a two-preset cue monitor and a projector window.

Three parts are on npm: `milkdrop-toolchain` (parser, EEL2 interpreter and JIT, shader translation to GLSL and WGSL), `eel-conformance` (83 portable test cases for the preset expression language) and `flash-guard` (WCAG 2.3.1 flash analysis).

[**toil.fyi**](https://toil.fyi) · [zz-plant/stims](https://github.com/zz-plant/stims) · Unlicense

### Other projects

- [Whether](https://whether.work): weekly hiring, spend and fundraising guidance from U.S. rate and credit data.
- [ism.wiki](https://ism.wiki): a dated, citable record of how Wikipedia defines things, free for anyone to question.
- [The Crumple Zone](https://thecrumple.zone): essays on who pays when institutions fail people, and how to make them change.
- [Tenant Tools](https://tenants.kanav.net): repair notices and shared records for renters, and the city's records for any Chicago building. [zz-plant/tenant-tools](https://github.com/zz-plant/tenant-tools)
- [Andwise](https://joinandwise.com): free tools for U.S. doctors on contracts, loans, pay and leave. They run in the browser and nothing is uploaded.
- [Video Night](https://vn.kanav.net): music videos with timed facts beside the player, each linked to its source.
- [channel.kanav.net](https://channel.kanav.net): live channels of music a computer writes while you listen, with visuals that know what's coming next.

Smaller tools: [bookkit](https://github.com/zz-plant/bookkit), [ci-guards](https://github.com/zz-plant/ci-guards), [cite-checker](https://github.com/zz-plant/cite-checker), [rendered-prose-lint](https://github.com/zz-plant/rendered-prose-lint) and [astro-git-revisions](https://github.com/zz-plant/astro-git-revisions).

---

## Background

- **Andwise** (2022–24): co-founder and CEO. Software that read a physician's employment contract and flagged the clauses worth negotiating, with a named reviewer behind every analysis. Raised $240K and reached 1,200+ physician users and a 700-member community; wound down in 2024.
- **Transcarent** (2021–22): Director of Product, Care Experiences. Directed four specialty-care programs: Surgery, Everyday Urgent Care, Behavioral Health and Oncology Care.
- **CancerCompass** (2019–21): first product and technical hire at a Cancer Treatment Centers of America venture; led a 14-person R&D team. The platform served 30MM annual visitors; cut bounce rate 25% and lifted chat conversions 267%.
- **NYU Stern** (2019): MBA.
- **Doximity** (2013–17): launched Doximity Dialer as founding PM. Dialer lets a physician call a patient from their own phone while the patient sees the office number, so the call is more likely to be answered and the physician's cell stays private. Clinicians still make 300,000+ calls on an average workday, years after I left in 2017. I left as Head of Mobile Products & Growth.
- **Epic** (2012–13): technical services engineer for eight client organizations after installation; worked a 477-bed cancellation risk back to a reference account, brought a 134-year-old health system online, and co-led the PQRS federal quality-reporting group.
- **Georgia Tech** (2009–12): RNA research; first author on an ACS Symposium Series chapter (Vol. 1082, 2011) on the thermodynamics of sRNA–mRNA interactions.

## Contact

[kanav@kanav.net](mailto:kanav@kanav.net). I especially want to hear from teams putting AI into healthcare workflows.
