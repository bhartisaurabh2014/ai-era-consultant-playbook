# MOB-01-A · Gather what you have and build the Context Pack

| | |
| --- | --- |
| **Stage · activity** | Mobilise · MOB-01 Set up the Context Pack |
| **When** | Monday: as soon as the workshop is confirmed |
| **You need** | Everything the customer has shared: emails, RFP extract, statement of work, presales notes |
| **You get** | A one-page Context Pack with a source for every fact |
| **Level** | 1 (any AI chat). With Microsoft 365 Copilot and Work IQ, see the tip below. |

## Prompt

```text
You are a Dynamics 365 functional consultant setting up the {stream} stream
for {customer}.

I've attached the documents {customer} has shared so far: {list them}.

Build a Context Pack for the {stream} stream with these ten sections:
1. Company  2. Scope (in and out)  3. People (name, role, what they care about)
4. Goals and how they're measured  5. Known pains  6. Existing requirements
(IDs, and where the next new ID starts)  7. Decisions so far
8. Constraints and working rules (including any AI or recording rules)
9. The customer's words (terms and what they mean)  10. Open questions

Rules:
- Put the source in brackets after every fact, for example [CFO email, 24 Nov].
- Use only what is in the documents. Do not add assumptions or typical facts.
- Where documents disagree or something is missing, list it under Open questions.
- Keep it to about one page.
```

## Check the output

- [ ] Every fact has a source in brackets
- [ ] Nothing appears that isn't in your documents
- [ ] Existing requirement IDs are listed, and the next new ID is stated
- [ ] Disagreements are in Open questions, not silently resolved

## Tips

- **Microsoft 365 Copilot with Work IQ:** instead of attaching files, start with *"Use my emails, meetings and files about {customer}"*. Work IQ uses only what you already have access to.
- **Customer data:** use only the AI tools your customer has agreed for their documents. Write that rule into section 8.
- **Template:** [../templates/context-pack-template.md](../templates/context-pack-template.md)

**Tested on:** Fabrikam sample files 01 to 07 · **Expected output:** [answer key](../lab/answer-key/01-context-pack.md)
