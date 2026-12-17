# Firecrawl Ambassador application packet

Status as of **17 December 2026**. This is a draft and checklist, not a
submission. Account details, acceptance of program terms and the application
form itself belong to the project owner.

Program page: <https://www.firecrawl.dev/ambassadors>

## What the program asks for

The current page describes the **Founding 100** Ambassador tier:

- apply with your Firecrawl email, X or GitHub profile, and what you want to build;
- accepted builders receive **250,000 credits / month** across Firecrawl and
  Alexandria, a numbered Founding Ambassador card and a private team channel;
- ship **one public contribution every 30 days** — a working build or skill,
  a real demo post, a technical guide or video, or a meetup with a public recap;
- renewals, upgrades and bonuses are reviewed by the Firecrawl team;
- applications are reviewed weekly, with a reply within 5 days.

The page says applications take about two minutes. No minimum follower count is
required.

## Technical proof already in the repo

| Proof | Link |
| --- | --- |
| Live, versioned dataset and app | <https://whobuildsafrica.pages.dev/> |
| Source and build scripts | <https://github.com/alfredshingai/who_builds_africa> |
| Working Firecrawl capture CLI | <https://github.com/alfredshingai/who_builds_africa/blob/main/scripts/firecrawl_ingest.py> |
| Public usage guide | <https://github.com/alfredshingai/who_builds_africa/blob/main/docs/FIRECRAWL.md> |
| Real capture demo, two exact quotes | <https://github.com/alfredshingai/who_builds_africa/blob/main/docs/FIRECRAWL_DEMO.md> |
| Public Write-up | <https://whobuildsafrica.pages.dev/blog/verifying-infrastructure-claims-with-firecrawl/> |
| Release `v0.9.21` | <https://whobuildsafrica.pages.dev/app/> |

What the build does today:

- captures public sources with Firecrawl and stores the returned markdown and
  metadata in an ignored evidence file;
- loads every curated quote for a source and rejects any quotation that is not
  present verbatim in the captured text;
- runs an offline self-test and can replay markdown already returned by a
  Firecrawl MCP tool without another API call;
- publishes a reproducible, source-linked dataset with versioned releases and
  validation checks.

A recorded run against PPC's Harare commissioning release verified both quotes,
one for the $82 million plant and one for Sinoma International Engineering's
role:

```text
quotes: 2 verified, 0 missing
```

## Application fields

### Firecrawl account email

`[your Firecrawl account email]`

Use the email tied to the account that should receive credits and program mail.

### X or GitHub profile

`https://github.com/alfredshingai`

Add the X profile instead if that is the better public builder account.

### Link to your work

`https://github.com/alfredshingai/who_builds_africa`

Supporting links:

- `https://whobuildsafrica.pages.dev/`
- `https://whobuildsafrica.pages.dev/blog/verifying-infrastructure-claims-with-firecrawl/`
- `https://github.com/alfredshingai/who_builds_africa/blob/main/docs/FIRECRAWL_DEMO.md`

### What do you want to build?

Copy-ready long answer:

> I want to grow Africa Contract Footprints, an open, source-checked database
> of who is building African infrastructure. The live app and repository already
> publish 324 documented projects with exact quotations and source links. I have
> built a Firecrawl capture CLI that stores page evidence and rejects any quote
> that is not present verbatim in the captured markdown; a real run against
> PPC's Harare commissioning release verified both quotes. With the Ambassador
> program I would expand the source-intake pipeline into more country batches,
> add an agent skill/MCP workflow for reviewers, and publish repeatable guides
> showing how Firecrawl turns public announcements into checkable datasets.

Short version, if the form limits length:

> I am building Africa Contract Footprints, an open, source-checked database of
> African infrastructure projects. The live repo includes a working Firecrawl
> capture CLI and exact-quote verification gate. I want to expand it to more
> country batches and publish guides and agent workflows for verifiable
> public-interest data.

### Anything else the team should know?

> The project is public and reproducible: the app, release data, capture tool,
> demo evidence and validation commands are all linked from the repository.
> Every curated claim points to a source URL and a verbatim quotation, and
> missing facts remain blank rather than inferred. I am applying for the
> Founding 100 because the monthly credits would let me run more source captures
> and publish new country batches on a regular cadence.

## First 30-day contribution plan

Choose one of these after acceptance and post it in the Ambassador channel:

1. **Working build:** add a new source-backed country batch to
   `data/releases/`, with a short changelog and verified sources.
2. **Demo post:** publish a screen recording or thread showing one Firecrawl
   capture moving from URL to verified quote to published claim.
3. **Technical guide:** write a walkthrough for using Firecrawl with a
   deterministic quote gate and an MCP-captured markdown replay.
4. **Meetup:** host a local builder session on verifiable public-interest data,
   with a public event page and recap.

Keep the 30-day cadence realistic. One finished, inspectable contribution is
better than several announcements.

## Before submitting

- [ ] Replace `[your Firecrawl account email]` with the account email.
- [ ] Confirm the GitHub and optional X links are the profiles to show.
- [ ] Read the current program terms and confirm the 30-day commitment.
- [ ] Submit at <https://www.firecrawl.dev/ambassadors#apply>.
- [ ] Do not claim credits, acceptance or Ambassador status before Firecrawl
      confirms it.

## After acceptance

- [ ] Save the acceptance email, numbered card and private-channel invite.
- [ ] Put the next contribution date on the calendar.
- [ ] Publish one qualifying contribution and post it in the Ambassador channel.
- [ ] Keep the repo and demo links current.
