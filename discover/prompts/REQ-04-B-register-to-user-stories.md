# REQ-04-B · Turn requirements into user stories

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-04 Turn the workshop into requirements |
| **When** | Thursday afternoon, after you've reviewed the register |
| **You need** | The reviewed requirements register |
| **You get** | A user story with acceptance criteria for each requirement |
| **Level** | 1 (any AI chat) |

## Prompt

```text
You are a Dynamics 365 functional consultant. Use the attached requirements
register for workshop {workshop ID}.

For every requirement except those flagged as Wish or Out of scope, write:
- ID and a short title
- Story: As a {role}, I want {capability}, so that {benefit}.
- Acceptance criteria: two to four, in Given / When / Then form.
- Notes: open questions or conflicts carried over from the register.

Rules:
- Use the roles, thresholds and numbers from the register. Do not invent any.
- If a requirement is flagged as a conflict or not testable, still write the
  story, but start Notes with "Blocked:" and the reason, and don't make up
  the missing number.
- Someone who wasn't in the workshop must be able to test each criterion.
```

## Check the output

- [ ] One story per requirement, apart from wishes and out-of-scope items
- [ ] Every story has at least two Given / When / Then criteria
- [ ] Every number in a criterion is one the customer said
- [ ] Conflicts and untestable items are marked Blocked, not guessed

**Tested on:** the Fabrikam register · **Expected output:** [answer key](../lab/answer-key/07-user-stories.md)
