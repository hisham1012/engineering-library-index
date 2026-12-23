# Engineering and design library index

A working index of the free libraries worth using, kept so nothing has to be re-sent and a later run can refresh it without starting over. Each row says what the library is, its licence, its last release, and the job it is the right answer for.

The same set is organised on this account as starred repositories in named lists: **UI and liquid glass**, **3D and landing pages**, **Engineering and construction**, **Charts and data**, **Media and AI tools**.

## How to refresh

`repos.txt` is the source of truth: one `owner/repo` per line, grouped by list. The tables below are derived from it, so edit `repos.txt` first and never the tables.

Every field comes from two GitHub API endpoints:

```
GET https://api.github.com/repos/{owner}/{repo}                  -> description, license.spdx_id, archived, pushed_at
GET https://api.github.com/repos/{owner}/{repo}/releases/latest   -> tag_name (404 means no GitHub release)
```

This runs itself. `.github/workflows/main.yml` calls `refresh.py` every day at 03:17 UTC (06:17 in Riyadh), rewrites the tables from the API, and commits whatever changed. The workflow uses the repository's own token, so no credential is stored in this repo or anywhere else. To run it now: **Actions** -> **Refresh library index** -> **Run workflow**. The job prints how many rows it touched.

By hand, if the workflow is ever unavailable: read `repos.txt`, request the two endpoints for each line, and replace the licence and last-release cells for that row. If a call comes back 403 the request rate is too high: space the calls a few seconds apart and continue from where it stopped.

To add a library: add the line to `repos.txt` under its group, star the repository, and add it to the same list on the account.

## Not on this list, by design

The paid products stay off GitHub: the RC Design Tool, the Concrete & Rebar Takeoff / BBS workbook and the EC2 design sheets are sold on Payhip, and publishing them here would give them away.

## UI and liquid glass

| Library | What it is | Licence | Last release | Use this when |
| --- | --- | --- | --- | --- |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | Composable, accessible components with thoughtful defaults. Build your own component library with code you... | MIT | shadcn@4.24.1 | Components you copy into your own code, so the design stays yours to change. |
| [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) | A utility-first CSS framework for rapid UI development. | MIT | v4.3.5 | Utility CSS. The base every page here is built on. |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | An AI skill that provides design intelligence for building professional UI/UX across multiple platforms. | MIT | v2.15.0 | A worked UI/UX brief to hand an agent before it designs a page. |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Agent skills that give coding agents taste: art direction, reference images and a browser check instead of... | MIT | v2.6.0 | A taste check on a design before it ships. |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | The design vocabulary for your coding agent. Steer with polish and bolder, review with critique and audit,... | Apache-2.0 | skill-v4.13.20 | Type, spacing and layout reviewed against a written standard. |
| [nexu-io/open-design](https://github.com/nexu-io/open-design) | The 1st Collaborative AI Design Agent Workspace. Local-first and open source. Create motion, prototypes, we... | Apache-2.0 | open-design-v0.27.4 | Design-system pieces for a page that should look like a product. |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | Editorial diagram design for Claude Code, Codex, GitHub Copilot, Cursor, Factory Droid, Qoder, and Pi. 54 d... | MIT | no GitHub release | Diagrams that explain a system, drawn without a design tool. |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | Create beautiful slides on the web using a coding agent's frontend skills | MIT | v2.1.0 | A deck built as a web page, when it has to move or embed. |
| [JCodesMore/ai-website-cloner-template](https://github.com/JCodesMore/ai-website-cloner-template) | Clone any website with one command using AI coding agents | MIT | v0.6.2 | Start from a working layout instead of a blank page. |

## 3D and landing pages

| Library | What it is | Licence | Last release | Use this when |
| --- | --- | --- | --- | --- |
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | JavaScript 3D Library. | MIT | r188 | Anything 3D in the browser: models, scenes, a building you can orbit. |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | 🇨🇭 A React renderer for Three.js | MIT | v9.8.2 | The same 3D inside a React page, in components. |
| [Alchemist0823/three.quarks](https://github.com/Alchemist0823/three.quarks) | Three.quarks is a general purpose particle system /  VFX engine for three.js | MIT | no GitHub release | Particles: dust, sparks, debris, smoke. |
| [remotion-dev/remotion](https://github.com/remotion-dev/remotion) | 🎥      Make videos programmatically with React | NOASSERTION | v4.0.551 | Video rendered from React, when the video is data or repeats. |
| [LottieFiles/motion-design-skill](https://github.com/LottieFiles/motion-design-skill) | Universal motion design principles for AI agents — timing, easing, choreography, and Disney animation princ... | MIT | no GitHub release | Small UI motion (loading, success, icons) without hand-animating. |
| [NiazMorshed2007/reanimate](https://github.com/NiazMorshed2007/reanimate) | A Claude Code skill that reverse-engineers any animation frame by frame, then proves the copy moves the same. | MIT | no GitHub release | Rebuild a motion reference from a video or GIF. |
| [Tejashmakwana/motionmaxxing](https://github.com/Tejashmakwana/motionmaxxing) | Looksmaxxing for motion graphics. An agent skill that turns AI slop videos into films that look made by a m... | Apache-2.0 | no GitHub release | Add motion to a landing page that feels static. |
| [alchaincyf/huashu-motion](https://github.com/alchaincyf/huashu-motion) | 让你的agent一键直出商业级产品宣传片：会作曲，能指着画面改。Commercial-grade launch films by your coding agent — point at the frame to... | MIT | v0.6.1 | Scroll-driven motion for landing pages. |
| [alchaincyf/huashu-art-motion](https://github.com/alchaincyf/huashu-art-motion) | 艺术动画skill：35种艺术风格、9种解说语法，用代码让画动起来。 | MIT | v1.3.2 | Art-directed motion for a hero or a poster-like page. |
| [storytold/effectcraft](https://github.com/storytold/effectcraft) | EffectCraft: An open-source motion graphics and compositing tool written from scratch in pure Rust | Apache-2.0 | v0.27.0 | Transitions and effects as a library, not hand-written CSS. |
| [alexgreensh/anidoodle](https://github.com/alexgreensh/anidoodle) | Art and animation, written as code. Illustrations, loops, interactive web art, launch-videos and scored fil... | Apache-2.0 | v0.10.2 | Doodle-style animation for an explainer. |
| [feitangyuan/onetake](https://github.com/feitangyuan/onetake) | Motion films that never cut to the next slide: every beat grows out of the one before, one continuous camer... | NOASSERTION | v1.1.0-lite | A short clip generated in one pass. |
| [Vincentwei1021/anything2explainer](https://github.com/Vincentwei1021/anything2explainer) | Topic in, narrated explainer video out. A Claude Code / Codex skill that turns any topic into a black-canva... | NOASSERTION | no GitHub release | Turn a document or a topic into an explainer. |

## Engineering and construction

| Library | What it is | Licence | Last release | Use this when |
| --- | --- | --- | --- | --- |
| [ladybug-tools/ladybug](https://github.com/ladybug-tools/ladybug) | 🐞 Core ladybug library for weather data analysis and visualization | AGPL-3.0 | v0.45.8 | Sun, daylight and weather before a facade or roof is fixed. |
| [datadrivenconstruction/OpenConstructionDesign](https://github.com/datadrivenconstruction/OpenConstructionDesign) | Open-source CAD-BIM editor where you and your AI build the same model with the same 144 tools: desktop, bro... | AGPL-3.0 | v2.1.0 | Open data schemas for construction quantities and models. |
| [manycore-research/SpatialLM](https://github.com/manycore-research/SpatialLM) | [NeurIPS 2025] SpatialLM: Training Large Language Models for Structured Indoor Modeling | NOASSERTION | v0.1.1 | Turn a point cloud or a scan into a spatial layout. |
| [mhyrr/sketchup-mcp](https://github.com/mhyrr/sketchup-mcp) | Sketchup Model Context Protocol | none detected | no GitHub release | Drive SketchUp from an agent when the model must be real geometry. |
| [Rumeasiyan/roomsmith](https://github.com/Rumeasiyan/roomsmith) | Open-source AI interior design agent. Turn room photos into scaled floor plans, wall elevations, photoreal... | MIT | no GitHub release | Room layouts to test a plan quickly. |
| [ChanMeng666/archlang](https://github.com/ChanMeng666/archlang) | Floor plans as code. Your AI writes ArchLang; the compiler draws a precise, dimensioned plan (SVG, DXF, PDF... | MIT | v1.75.0 | Architectural intent in a form a model can act on. |
| [yunfanye/openhouse-3d](https://github.com/yunfanye/openhouse-3d) | Turn real-estate listing photos into a 3D house model and a cinematic walkthrough video. Photo camera solvi... | MIT | v0.1.0 | A 3D house walkthrough for a sample or a portfolio page. |
| [pascalorg/editor](https://github.com/pascalorg/editor) | Open-source 3D architecture software for AECO, scan-to-BIM. Agent-friendly, browser-first, MCP, CLI. | MIT | @pascal-app/cli@1.1.6 | A 3D editor in the browser when a client needs to move around a model. |

## Charts and data

| Library | What it is | Licence | Last release | Use this when |
| --- | --- | --- | --- | --- |
| [recharts/recharts](https://github.com/recharts/recharts) | Redefined chart library built with React and D3 | MIT | v3.11.3 | Charts in a React dashboard with sensible defaults. |
| [chartjs/Chart.js](https://github.com/chartjs/Chart.js) | Simple HTML5 Charts using the <canvas> tag | MIT | v4.6.3 | A chart on a plain HTML page, no framework. |
| [d3/d3](https://github.com/d3/d3) | Bring data to life with SVG, Canvas and HTML. :bar_chart::chart_with_upwards_trend::tada: | ISC | v7.9.2 | Custom visuals where the shape of the chart is the point. |

## Media and AI tools

| Library | What it is | Licence | Last release | Use this when |
| --- | --- | --- | --- | --- |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | WhisperX:  Automatic Speech Recognition with Word-level Timestamps (& Diarization) | BSD-2-Clause | v3.8.6 | Transcribe a voice note or a call with word-level timing. |
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | Mirror of https://git.ffmpeg.org/ffmpeg.git | NOASSERTION | no GitHub release | Cut, encode and assemble video and audio. |
| [anthropics/skills](https://github.com/anthropics/skills) | Public repository for Agent Skills | none detected | no GitHub release | Reference skill files for agent workflows. |
| [joeblau/broski](https://github.com/joeblau/broski) | see repository | none detected | no GitHub release | A starting skeleton for an agent-built app. |
| [brianlee0113/hire-your-mck](https://github.com/brianlee0113/hire-your-mck) | Brief it like a partner. Get the deck in minutes. McKinsey-style decks with editable charts and a source fo... | MIT | v1.5.0 | A deck or a pitch page with editable charts and a source per number. |
| [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | Professional Blender 5.3 workflows as Agent Skills for Claude Code, Codex, Gemini CLI, Copilot and Cursor:... | MIT | v2.1.2 | Blender recipes for rendering a model properly. |
| [lemomo-ai/lemo-opuscar](https://github.com/lemomo-ai/lemo-opuscar) | A toolbox of film styles made in code for Claude Code: 99 ready to use, and your own. Each style is a style... | NOASSERTION | v2.0.0 | Film and image styles written as code, for generated visuals. |
