# REQ-04-D · Confirm the same day, for two audiences

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-04 Turn the workshop into requirements |
| **When** | Thursday, by the end of the day |
| **You need** | The reviewed register and user stories, and the Context Pack |
| **You get** | A detailed email for the process owner and a five-line email for the executive |
| **Level** | 1 (any AI chat) |

## Prompt

```text
You are a Dynamics 365 functional consultant. Write two emails after workshop
{workshop ID}, using the attached register and Context Pack.

Email 1, to {process owner}:
- Every requirement as a numbered list: ID and one line.
- Decisions, actions with owners and dates, and open questions.
- Ask them to reply by {date} to confirm or correct.

Email 2, to {executive}:
- No more than five lines: what was agreed, any decision that needs them,
  what it means for their goal ({goal}), and the next step.
- No requirement IDs and no system jargon.

Use the customer's own words where you can.
```

## Check the output

- [ ] Email 1 lists every item in the register
- [ ] Email 2 is five lines or fewer and under 100 words
- [ ] Email 2 names the one decision that needs the executive
- [ ] Both use the customer's words

**Tested on:** the Fabrikam register · **Expected output:** [answer key](../lab/answer-key/09-confirmation-emails.md)
