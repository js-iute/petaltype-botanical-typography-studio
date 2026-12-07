# SEO Improvements Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Improve PetalType's organic discoverability for people looking for floral text and botanical typography tools, without changing how the studio works.

**Architecture:** Keep the static, zero-build site. Improve the homepage's query-aligned metadata and semantic application description, expand the existing About page with concise, useful explanations and FAQs, and keep the sitemap accurate. Do not add keyword-only pages or promise ranking outcomes.

**Tech Stack:** Static HTML, JSON-LD, XML sitemap, Vercel static deployment.

**Spec:** User-authorized SEO work; live query research (Dec 2026) and Google Search Central guidance. Primary query cluster: floral text generator / flower text generator; secondary: botanical typography, floral lettering, animated flower text art.

## Global Constraints

- Preserve the existing interactive studio, exports, mobile/desktop behavior, and current canonical URLs.
- Use accurate language: PetalType draws animated botanical lettering and exports artwork; it is not a font file, Unicode copy/paste tool, or AI image generator.
- Keep page copy useful to visitors; no hidden keyword blocks, invented search-volume claims, or unsupported SEO guarantees.
- Preserve unrelated local user changes by implementing in the clean isolated worktree and committing only intended files.

## File Map

- `index.html`: homepage title, description/social metadata, and `WebApplication` JSON-LD.
- `about.html`: query-relevant page title/description, descriptive H1, concise how-to and accurate FAQs; page-specific social metadata.
- `sitemap.xml`: update `<lastmod>` to the actual content update date for both changed pages.
- This plan: record the implementation scope and verification steps.

## Tasks

### 1. Update homepage search metadata and application semantics

- [x] Set a concise title and meta description centered on floral text generation and botanical typography.
- [x] Align Open Graph title/description and add valid `WebApplication` JSON-LD with only verified facts (browser-based, design application, PNG/SVG/MP4/frame sequence outputs).
- [x] Confirm canonical URL remains the current homepage and the interactive controls/export markup is untouched.
- [x] Parse JSON-LD and check HTML structure/metadata locally.

### 2. Improve the About landing content

- [x] Write unique title and meta description for the About page, distinct from the home page.
- [x] Replace the poetic-only H1 with a plain-language heading about making floral lettering from text.
- [x] Add concise sections describing how to use Grow and Compose, supported outputs, desktop/mobile browser access, and what the artwork is (and is not).
- [x] Add a small visible FAQ addressing whether it is free/no-signup, what downloads contain, and whether output is an installable font or Unicode text; keep every answer accurate.
- [x] Ensure natural links lead back to the live studio; validate HTML and copy.

### 3. Refresh crawl discovery and release

- [x] Set sitemap `<lastmod>` for the homepage and About page to the date actually updated.
- [x] Confirm `robots.txt`, canonical URLs, and sitemap URLs agree and remain accessible.
- [x] Run static HTML/metadata, JSON-LD, sitemap, robots-reference, and diff-scope checks; app/export logic is unchanged.
- [x] Commit the SEO-only changes and push to `main`; inspect the Vercel production deployment and verify live metadata/content.

## Review Focus

- Search terms are relevant but may be ambiguous (e.g. “flower text” can mean Unicode decoration). Copy must distinguish PetalType's animated, downloadable artwork.
- Metadata describes actual user-facing functionality and does not assert ranking or output guarantees.
- No claims about keyword search volume or ranking position absent Search Console/keyword-planner data.


## Release record

- Commit `0307362` deployed to the `petaltype.vercel.app` production alias with Vercel status Ready.
- Live homepage, About page, `robots.txt`, and `sitemap.xml` returned HTTP 200; page metadata, content, structured data, and sitemap date matched the intended release.
- Desktop and mobile layouts were reviewed in the browser before release; no app/export logic changed.
