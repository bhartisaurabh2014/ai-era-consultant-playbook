---
name: workshop-prep
description: Prepares a Dynamics 365 discovery or requirements workshop from what the customer has already shared. Builds a Context Pack with a source for every fact, a Day-0 hypothesis of the to-be process with confidence levels, a hypothesis-led question bank with ten must-ask questions, and a one-page pre-read email. Use before a discovery workshop when you have customer emails, an RFP, a statement of work, presales notes or a company profile.
---

# Workshop prep

Turns the documents a customer has already shared into everything a functional consultant needs before a discovery workshop. The consultant reviews every output before it reaches the customer.

## Inputs

Ask for anything missing before you start.

| Input | Required | Example |
| --- | --- | --- |
| Customer documents | Yes | Emails, RFP extract, statement of work, presales notes |
| Company information | Yes | Website "About us" text, annual report extract |
| Stream | Yes | Procure to pay |
| Workshop details | Yes | ID, date, duration, attendees and roles |
| Existing Context Pack | No | Update it instead of starting again |

## Steps

### 1. Build the Context Pack
Fill [templates/context-pack.md](templates/context-pack.md) from the documents only.
- Put the source in brackets after every fact: `[CFO email, 24 Nov]`.
- List existing requirement IDs and the next new ID.
- Where documents disagree or something is missing, add it to Open questions. Don't resolve it.

### 2. Write the industry notes
Add a short industry brief to the end of the Context Pack.
- Label each point **From sources** or **Typical for the industry**.
- Cover how the business makes money, the KPIs leadership watches, rules that touch the stream, and the processes that usually hurt.

### 3. Build the Day-0 hypothesis
Describe the most likely to-be process in Dynamics 365, step by step, using business process catalog names where you can. For each step give the assumptions and a confidence level: High, Medium or Low. End with the ten questions whose answers would most change the design, each with why it matters.

### 4. Write the question bank
Use [templates/question-bank.md](templates/question-bank.md).
- Group by business process, not by Dynamics 365 module or menu.
- Each question has a type (Confirm, Quantify, Explore, Future), a person to ask, and why it matters.
- Start hypothesis-led questions with "We think…".
- Mark no more than ten must-ask questions with ★.
- Ask leaders about cost, control and risk. Ask process owners about steps, volumes and exceptions.

### 5. Write the pre-read email
Use [templates/pre-read-email.md](templates/pre-read-email.md): purpose, agenda with timings, the hypothesis in three to five bullets, what to bring (named documents and examples), and a transcription note that matches the project's AI working agreement. Under 300 words, no product jargon.

## Rules

- **Sources only.** Never add a fact, name or number that isn't in the inputs. Typical industry patterns are allowed only when labelled.
- **No invented figures.** If a number is missing, ask for it in the question bank.
- **Write for correction.** The hypothesis and pre-read invite the customer to correct you.
- **Customer data.** Process documents only in tools the customer has agreed to. If the inputs include an AI working agreement, follow it.

## Before you return the outputs

Check each item. Fix anything that fails.

- [ ] Every Context Pack fact has a source in brackets
- [ ] Every hypothesis step has a confidence level
- [ ] Exactly ten hypothesis questions, each with why it matters
- [ ] No more than ten ★ questions in the question bank
- [ ] Every question names a person who is on the attendee list
- [ ] The pre-read is under 300 words
- [ ] Every number in the outputs appears in the inputs

## Output

Return four sections, in order: **Context Pack**, **Day-0 hypothesis**, **Question bank**, **Pre-read email**. Then a short list of anything you couldn't find in the inputs.

## Example

See [examples/fabrikam-p2p-01.md](examples/fabrikam-p2p-01.md) for a full run on the Fabrikam sample data.
