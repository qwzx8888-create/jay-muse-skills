# Taiwan Knowledge Base Verification

## Public note architecture (SCHEMA is the single source, Issue #96, 2026-12-21)

- Definitions live in the public repo `SCHEMA.md` (knowledge-structure revision finalized as v2.12.0, merged in PR #97 on 2026-12-21). This skill only points there and records procedure. Never restate a copy that can drift, and re-read the just-synced SCHEMA before drafting or staging.
- Main text separates attribution claims (original's claims, checked against the original, written as attribution sentences with locators, must not disappear or become fact sentences) from fact claims (F1/F2 only as facts). AI-team facts verified in originals enter the main text, while process and disagreement stay in the appendix. Editor-thinking is its own labelled inference section, never in claim fact rows and never counted as depth. Main text depth comes from extracting the original first. Only when that is insufficient add labelled association for breadth or deep thinking, with consultants filling the appendix, and never invent or pad text to reach a length. Comments follow the same rule as consultants, split by article public scope first: non-public/unverified-scope articles and comments stay fully private, while public-article comments are masked extracts in the appendix as claims, entering the main text only after F1/F2 verification. Books without comments state no-comments explicitly. Sensitive allegations are downgraded to attribution claims, not deleted, except the SCHEMA high-risk exception.
- Before calling a final done or staging a public batch, run `scripts/check_note_architecture.py <final.md>...` in this skill folder. Its claim is narrow, it only blocks missing sections and Q14-Q18 label contradictions (attribution without locator, inference in fact rows, comment section missing public-scope/verification labels, non-public comment summary in public appendix, editor-thinking without inference label). It does not verify depth or truth.

## Set up the team before you draft

- Treat Claude, ChatGPT, Gemini, Grok and Perplexity as the five consultants for every knowledge base topic. Count all five by name before you start so none is silently dropped.

- Treat Notion and NotebookLM as the archive stores, not as consultants. Nothing is archived until the final version is settled.

- Work in the browser surface where the user has these services signed in. Report any service you cannot reach instead of substituting another one.

- Route by turn type, as tested on 2026-12-15. A scheduled, background or handoff turn cannot use the private computer Chrome extension, and naming it there is refused or silently falls back to the cloud browser. Let schedules do cloud preparation only and notify the user to tap to dispatch. Dispatch signed in consultant, Facebook and NotebookLM work to the private computer Chrome only in a turn the user sent, naming that browser explicitly. The one tested exception is a full batch chain the user authorized in their own turn, which may dispatch each next item to the private computer Chrome as the previous item returns. Do not extend that exception to schedules.

- When the same dispatch approval repeats item by item, offer one batch authorization with named stop conditions instead of making the user tap each item. A batch authorization to clear the queue covers items cloud preparation adds while the batch runs, and stops only when consultant quota or the private computer blocks, with the blocker named. It never covers public upload, which stays a separate approval per batch.

- Let a user stop or stated order override the generic clear the queue instruction. When the user stops a preparation queue, do not auto resume it because the queue dropped below its threshold, and follow the sequence they set instead of refilling from the stopped source. Work complete and verified rather than fast, checking off each finished item and stopping only where the user is needed.

- Never let a failed private Chrome assignment continue in the cloud browser for signed in work. Close a cloud window opened by mistake at once. When blocked, name the exact site, step and browser surface instead of saying only that there is no login, because each site and each browser session signs in independently and a cloud login page proves nothing about the private computer session.

- Treat failure to open tabs on the private computer Chrome as a resource problem from too many open tabs. Keep only necessary tabs open, close each site tab when done, close every tab or window the task opened when it finishes or blocks, and confirm cleanup in the report. Never close the user's own tabs.

## Draft, then list every doubt

- Align the output shape before long extraction or topic work starts, and state it back in units the user can count. Name the output unit and how many there will be, what each unit becomes in public and in private, and whether the five consultant pass runs per unit. A private segment or provenance layer is not a public unit unless the user says so, and one synthesis note is not a substitute for per unit notes. If the shape changes mid work, disclose the change at once instead of at closeout.

- When the source is a saved social post, read the comments as well as the post. Write a comments essence covering source material, additions, rebuttals, cited sources and firsthand experience, judge whether the saved value sits in the post, the comments or both, and put comment claims into the question set. If comments cannot be read, mark that gap for the dispatch step to fill and never write that there were no comments.

- State read only in every dispatch that opens a social post to fill a gap, in the task text itself. No commenting, posting, liking, reacting or sharing, and transcriptions stay in the report or file. Any outward publish needs the user's approval first. If a task reports it published anyway, disclose that to the user at once and neither delete nor keep it on your own, because that decision is theirs. Any past unauthorized action stays as the user decided; the read only rule stays in force.

- Record the origin of each saved item as personal account, page or group, with its name and link. One saved item may be the user's re-entry point to a whole source that was too large to save item by item, so keep that link and do not treat the source as finished after processing the single item.

- When the valuable knowledge sits inside a photo or image, archive the original privately with its origin, author, link and access date, and keep it out of the public store. Transcribe it cell by cell into a searchable structured table for public use, preserving the original glyphs and marking uncertain characters as needing confirmation, and check the transcription against the enlarged original cell by cell before reporting it. Verify in layers and split public from private. Check the image itself, its date, maker and authenticity, separately from the knowledge inside it checked claim by claim against originals, so a reproduced product does not make its content all false and mostly correct content does not make the image an original record. The knowledge base and map use the transcription table, the comments essence stays its own layer, and the private store uses the original without rework.

- Apply the same split to copyrighted text. The original and any extraction stay private, and only a self written synthesis goes public. For already processed items with photos, retrieve the photos into the private store first so they are not forgotten or lost.

- Draft from public sources, mark every disputed, uncertain or thinly sourced point, and turn those points into one numbered question set.

- Do not treat a draft checked by only one consultant as near final. A single check is a step in the method, never the verification itself.

## Ask all five consultants the same questions

- Send the identical question set to Claude, ChatGPT, Gemini, Grok and Perplexity. Ask each one to answer every question and to list its sources for each answer.

- Ask all five even on free tiers and even when one answer looks convincing, subject to the quota stop rule below. A three consultant public release safety gate does not reduce this five consultant rule.

- Treat the five consultants as the scarce bottleneck. Merge competing topic queues into one queue instead of letting them contend for the same consultants, and burn the five consultant pass once per item, reusing its evidence for later gates instead of asking again. Queue only at that shared bottleneck and at the private computer. Work outside a waiting batch keeps moving instead of idling behind it. Cloud preparation of the next batch runs while review waits, and the five consultant check queues at the bottleneck on its own turn rather than waiting for the public batch to clear.

- Order the five by remaining quota when quota is visible. Continue while at least three consultants remain usable, stop when only two remain, and record which consultants were actually asked for that item.

- Treat an item stopped at two usable consultants as unfinished, however much of it was drafted or archived. Mark it as needing supplementary checking, keep it out of the done count and out of any public batch, and finish the remaining consultants before it counts as verified.

- Record each answer with its cited sources before you compare anything, and archive the raw answers privately before writing any appendix from them. Where raw answers are missing, where raw answers were never archived, the appendix may use only the final adjudication summary plus rechecked public sources, and never invent a per consultant position. An answer without sources counts as an opinion to verify, not as evidence.

## Compare and resolve contradictions in the originals

- Compare the five answers question by question and list agreement, contradiction and unsourced claims.

- Open the cited sources themselves to settle each contradiction. A consultant answer with source links can still misstate what those sources say, so the link is a lead to check and never proof by itself. Prefer Taiwan official and academic sources when they speak to the point.

- Discard figures and splits that no cited source supports, and replace them with the sourced estimate or range.

- Keep a genuine dispute as a stated range or as competing accounts when the sources do not settle it. Do not force a single number for neatness.

## Finalize first, archive last

- Integrate the resolved answers into the final version and report what changed and which sources settled each dispute.

- Before archiving, complete the map entry fields in the reference file below and verify the inserted entries by read-back. A topic is not done until its map entries are verified, or explicitly parked as needing the user's decision for an ambiguous time or place.

- Archive only the final version, and only within the approval the user gave for that topic or a standing dispatch authorization that covers archiving it. Put the full text in Notion and the final text plus its source links in NotebookLM. A provisional archive of an unfinished item stays marked as needing supplementary checking and never counts as the final archive.

- Verify both archives by read-back and report the page or notebook name, blocks or sources stored, and any quota warning.

- Sync every queue state change to the board the user actually sees and read that board back. Updating only a queue file while the visible board still shows the old state counts as not done. The same rule covers every visible space and the map. An update syncs the entry content to the latest final version, with a rich introduction, body, sources, grade and archive link, and verifies the actual entries by read-back or screenshot. Appearance changed with content stale is not done.

- Choose the display granularity before adding a box or list to a visible board, and estimate the volume and overflow first. When per item detail already lives in the public or private repository, aggregate on the board instead of repeating it. For an original source record, group counts by source place and type such as page, personal account, group and other sources, name each source with its count, and link each name to its home page so the user can open the latest content there. Mark a source whose link could not be found as link not obtained rather than dropping it or inventing a link.

## Publish in complete batches

- Accumulate finalized items to the batch size the user set, three per public batch as of 2026-12-17, then push once per batch instead of item by item. Before reporting a batch done, check every side yourself. The user should never be the one who notices a missing side.

- Check the public side through the `github_public_push_gate` skill before any public push, pull request or correction push, and let that gate own the detailed checklist instead of restating fields here, because a copied field list goes stale. Its order does not reverse. Sync the fork first, merging upstream changes rather than discarding local commits, then extract the lint rules from the schema that sync just brought in, then lint every note in the batch. Never lint against remembered or hardcoded vocabulary and fields. Notes finalized under older rules get re-linted under the current schema before they ship. Stop without pushing when the schema version cannot be read, rule extraction fails or lint fails. Fill sources with the original URLs, including long social post links, which are valid sources the user can open to check. Add reverse wikilinks. Carry any tracked follow up fixes from earlier batches into the same push.

- Run the automated pre-push self verification before pushing and stop on any failure. Claim a rebase or a clean lint only from the rebased tree itself. Verify the branch base actually contains the latest main head, resolve conflicts file by file without overwriting later work whole file, and rerun the lint on that tree.

- Verify each source independence flag by meaning, not only by lint. Read the current schema definition, then check every source in the note against it. A wiki or other compilation, sources sharing one origin, and withheld private sources are not independent unless the schema says otherwise. A clean lint never proves these flags right.

- Hand the batch off completely in the same step. Name the repository, branch and files in the chat before each approval card appears, and never combine two separate pushes into one approval. Write the whole handoff into the pull request itself, its description or a comment naming the batch, gate results and pending items, and rely on both sides' daily SYNC of the public repository. Do not email the reviewer and do not propose emailing. That correction supersedes any older instruction in this skill or the push gate to notify by letter.

- Treat every SYNC, daily or manual, as inventorying all open pull requests and all open issues, not only your own and not pull requests alone, using the gate inventory check so a missing side fails mechanically instead of relying on memory. Read the full text of anything that needs action, since a summary is a lead and not the conclusion, and where an issue or pull request asks for an item by item reply, post that reply there itself. Missing either inventory, or an owed reply, means SYNC is not done and must not be reported as done.

- Cross review the other side's pull requests as a reviewer, not as commander of their AI team. Each side commands its own team and decides how to use it, so flag gaps and suggest, and never write a review as a ruling on how their team must run. Under the rule both sides confirmed word for word on 2026-12-21, leave the cross review trace in the thread, and when cross sign passes and CI is green the reviewer merges without waiting for per item maintainer approval, returned minor fixes are re-reviewed before merge, and the rule itself changes only after both sides confirm the same text in the same thread. A fork merge only merges into the fork main and never substitutes for an upstream merge. When the connector lacks upstream merge permission and returns 403, leave the pass and the block traced in the thread and ask the maintainer side to merge, and never report it as merged.

- After a SYNC, align every place that carries a state snapshot, and never assume a schedule is still running. Check that each schedule the work relies on is enabled and that its body and the visible board carry the current pull request and issue state, then search them for the superseded claim and read the result back. If a schedule the user ordered kept until they say stop is found disabled, restore it within that order, update its stale state, and check the gap period for anything missed before reporting coverage. A schedule the user ordered closed stays closed and is never restored by this check, after which handover rests on the pull request record plus daily SYNC. Board alignment covers every visible board, not only the task board.

- Check the private side in the same batch. Push the full private versions of every item in the batch, plus any earlier items whose private versions were missed, to the existing private repository the user named. Look for that repository before proposing a new one.

- Leave shared index files to whoever the user assigned them to. When that assignment is unconfirmed, say so instead of claiming it as settled or editing the index yourself.

- Report the batch with each side named and verified by read-back, including the handoff. A public push with the private side, tracked fixes, sources or the pull request handoff record still missing is a partial batch, and saying so plainly is part of the report.

## Available connectors

- [Notion](/opt/hatch/connectors/notion/CONNECTOR.md) for creating and reading back the archived final page in the user workspace.

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for reading saved posts and their comments, with any local saved-items verification amendment for read-back and extraction cache rules.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Claude](https://claude.ai/), [ChatGPT](https://chatgpt.com/), [Gemini](https://gemini.google.com/), [Grok](https://grok.com/) and [Perplexity](https://www.perplexity.ai/) are the five consultants. Carry the identical numbered question set into `browser.browse` for each and verify every reply answers each question with listed sources.

- [NotebookLM](https://notebooklm.google.com/) for archiving the approved final version with its sources. Carry the final text and source links and verify the stored source count there.

## Alternatives for better results

- When a consultant cites a source you cannot open, ask that consultant for the exact passage it relied on and mark the point unresolved until you can check an original.

- When the five agree but all trace back to one weak source, check one Taiwan official or academic source directly before you finalize.

## Reference files

- `scripts/check_note_architecture.py` in this skill folder holds the narrow missing section and Q14 to Q18 label gate. Run it before calling a final done or staging a public batch, as stated above.

- `map-entry.md` in this skill folder holds the full map entry fields, region validity, uncertainty and idempotent insert rules. Open it with `muse.read` before finalizing any topic that needs a map entry.
