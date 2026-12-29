---
name: workshop-to-requirements
description: Turns a discovery workshop transcript into a requirements register with quality flags, user stories with Given/When/Then acceptance criteria, two confirmation emails and, optionally, Azure DevOps work items created only after the consultant approves a dry run. Flags conflicts, untestable requirements, wishes, possible duplicates and out-of-scope items for review. Use after a Dynamics 365 or other ERP requirements workshop when you have the transcript and a Context Pack.
---

# Workshop to requirements

Turns what was said in a workshop into confirmed, testable requirements the same day. The skill drafts; the consultant reviews; only then does anything reach the customer or their backlog.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Workshop transcript | Yes | With speaker names and timestamps |
| Context Pack | Yes | Must list existing requirement IDs and the next new ID |
| Workshop ID | Yes | For example P2P-01 |
| Azure DevOps project and parent work items | Only for step 6 | Needs the Azure DevOps MCP Server, or use CSV |

If the transcript has no speaker names or timestamps, say so and ask whether to continue. The register is much weaker without them.

## Steps

### 1. Read the context
From the Context Pack, note the existing requirement IDs, the next new ID, the people and roles, and what's in and out of scope.

### 2. Extract every item
Read the whole transcript. For each item record the exact timestamp and the speaker.
- **Requirement:** something the system or process must do.
- **Decision:** something agreed, with who made it.
- **Action:** something someone will do, with an owner and a due date if given.
- **Parking lot:** a topic that belongs to another stream.

Ignore anything inside a paused section. Don't infer what was said there.

### 3. Classify and write each requirement
- If it refines a requirement already in the register, reuse that ID and mark it **Refines**.
- Otherwise give it the next new ID and mark it **New**. A related but new capability is New; mention the related ID.
- **Raised by** is the customer who stated the need, not the consultant who logged it.
- Write it as one testable sentence: who, what, and a result you can observe. Keep the customer's numbers exactly as said.

### 4. Check quality
Apply [references/quality-rules.md](references/quality-rules.md). Flag each problem with a follow-up question. **Never merge, delete or resolve an item yourself.** Flag it for the consultant.

### 5. Write the outputs
- **Register:** use [templates/register.md](templates/register.md). Also produce it as CSV with the same columns.
- **User stories:** use [templates/user-story.md](templates/user-story.md) for every requirement that isn't a Wish or Out of scope. Two to four Given / When / Then criteria each. If a requirement has a Conflict or Not testable flag, start Notes with `Blocked:` and the reason, and don't invent the missing value.
- **Emails:** use [templates/confirmation-emails.md](templates/confirmation-emails.md). One detailed email for the process owner, one email of five lines or fewer for the executive.

Stop here and present the outputs for review. Say clearly which flags need a decision.

### 6. Optional: Azure DevOps
Only when the consultant asks, and only after they've reviewed the stories. Follow [references/azure-devops.md](references/azure-devops.md):
1. **Dry run:** list the work items you would create. Create nothing.
2. **Wait** for the consultant to reply "create".
3. **Create** the items with the Azure DevOps MCP Server, link each to its parent, add the transcript source as a comment, and report the IDs.

Without the MCP Server, produce the dry run as a CSV for Azure Boards import instead.

## Rules

- **Only what was said.** No assumptions, no invented numbers, no invented people.
- **Every row has a source:** a timestamp that exists in the transcript.
- **Flag, don't fix.** Conflicts, duplicates and vague items go to the consultant.
- **Nothing reaches the customer or the backlog without review.**

## Before you return the outputs

- [ ] Every row's timestamp exists in the transcript
- [ ] Refinements reuse existing IDs; new IDs carry on from the next new ID
- [ ] No timestamp falls inside a paused section
- [ ] Every number in the register and stories appears in the transcript or Context Pack
- [ ] Every flag has a follow-up question
- [ ] Every story has at least two Given / When / Then criteria
- [ ] Blocked stories carry no made-up values
- [ ] The executive email is under 100 words and has no requirement IDs

## Example

See [examples/fabrikam-p2p-01.md](examples/fabrikam-p2p-01.md) for a run on the Fabrikam sample transcript, and [tests/test-cases.md](tests/test-cases.md) for what that run must catch.
