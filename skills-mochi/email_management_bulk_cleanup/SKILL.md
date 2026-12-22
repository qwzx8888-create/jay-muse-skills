# Bulk Mailbox Cleanup

## Inventory the inbox before you move anything

- Count messages by sender and date span before you propose categories.

- Propose categories from the largest senders and get the user approval before you move any mail.

- Hold personal correspondence and any message whose category is uncertain in the inbox and say you held it.

- Leave senders with only a few messages in the inbox unless the user asks you to move them.

## Move in phases and verify each phase

- Move one category or sender group at a time and prefer a bulk per sender move in webmail over small batches when the connector cannot create folders or move mail.

- If the cloud browser is blocked or asks for a login in webmail, close the cloud browser task first and continue in the user's private computer Chrome with the Muse extension, in a turn the user sent.

- Do not ask the user to log in through the cloud browser after it is blocked or asks for a login.

- Name the exact browser surface, site and step in every report, and never report only that there is no login. The cloud browser session and the private computer Chrome session sign in independently, and each site signs in independently, so a login page in one proves nothing about the other. Say which surface actually did the work instead of implying the private computer was used.

- A scheduled or background turn cannot use the private computer Chrome extension, as tested on 2026-12-15. Let a schedule prepare counts and categories in the cloud and notify the user, and run the private computer webmail step only in a turn the user sent. Close the tabs the task opened on that computer when the phase finishes or blocks.

- Never delete mail during a cleanup and use a move the user can undo.

- After each phase recount the inbox and search again for the senders you moved and report the moved count and the inbox count before you start the next phase.

- Stop and ask the user when a recheck finds mail left behind or a count does not match.

## Available connectors

- [Outlook Mail](/opt/hatch/connectors/outlook_mail/CONNECTOR.md) for searching and counting the user's Outlook mail before you move it.

- [Gmail](/opt/hatch/connectors/gmail/CONNECTOR.md) for searching and counting the user's Gmail before you move it.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Outlook on the web](https://outlook.office.com/) for work or school mailboxes and [Outlook.com](https://outlook.live.com/) for personal ones, to create folders and move mail in bulk when the Outlook Mail connector cannot do it. Carry the approved categories and the sender list into `browser.browse` and verify the moved counts and the inbox count there.

## Alternatives for better results

- When a category is still unclear after inventory, ask the user for one example message before you move the whole sender group.

- When the inbox is too large for one session, finish one phase cleanly and record the remaining senders for the next session instead of starting another phase.
