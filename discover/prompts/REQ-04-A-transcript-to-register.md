# REQ-04-A · Turn the transcript into a requirements register

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-04 Turn the workshop into requirements, REQ-06 Check requirement quality |
| **When** | Thursday, straight after the workshop |
| **You need** | The workshop transcript and the Context Pack (with existing requirement IDs) |
| **You get** | A register of requirements, decisions and actions, with quality flags for your review |
| **Level** | 1 (any AI chat). Level 3: the [workshop-to-requirements](../skills/workshop-to-requirements) skill does this and the next three steps in one go. |

## Prompt

```text
You are a Dynamics 365 functional consultant writing up workshop
{workshop ID}. Use the attached transcript and Context Pack. The Context Pack
lists the requirement IDs already in the register.

Produce five sections:

1. Requirements: a table with columns
   ID | Requirement | Business process | Raised by | Source | New or refines | Status
   - Write each requirement as one testable sentence: who, what, and a
     result you can observe.
   - If it refines a requirement already in the register, reuse that ID and
     put "Refines" in New or refines. New requirements continue from the
     last ID.
   - A related but new capability gets a new ID; mention the related ID.
   - Raised by is the customer who stated the need, not the person who
     logged it.
   - Source is the transcript timestamp. Status is Draft.
2. Decisions: Decision | Made by | Source
3. Actions: Action | Owner | Due | Source
4. Quality flags: Item | Problem | Follow-up question
   Problem is one of: Conflict, Not testable, Wish, Possible duplicate,
   Out of scope, Missing information.
5. Parking lot: topics for other streams, with the stream name.

Rules:
- Use only what was said. Do not fill gaps or invent numbers.
- Every row must have a timestamp that exists in the transcript.
- Do not merge or delete anything. Flag possible duplicates for me to decide.
- If transcription was paused, nothing from the pause appears.
```

## Check the output

- [ ] Every row has a real timestamp you can find in the transcript
- [ ] Refinements reuse existing IDs; new IDs carry on from the last one
- [ ] Numbers match what people said
- [ ] The flags caught the conflicts, wishes and vague requirements you heard in the room
- [ ] Nothing from a paused section

## Tips

- **This is a draft.** Spend your twenty minutes on the quality flags. That's where your judgement goes.
- **Long transcripts:** if your tool truncates, split the transcript at a natural break and run it in two halves, then ask it to combine the registers.

**Tested on:** Fabrikam transcript P2P-01 · **Expected output:** [answer key](../lab/answer-key/06-requirements-register.md)
