# Discover: from first email to confirmed requirements

The kit for **Part 2** of The AI-Era Consultant Playbook. One workshop, one week: you walk into the first workshop prepared like you've already met the customer, and walk out with requirements confirmed the same day, as user stories in Azure DevOps.

The running example is Fabrikam, a fictional UK and India manufacturer moving from Dynamics AX 2012 to Dynamics 365.

## The week

| Day | What you do | Prompt | Skill | Fabrikam answer key |
| --- | --- | --- | --- | --- |
| Monday | Gather what the customer has shared; build the Context Pack | [MOB-01-A](prompts/MOB-01-A-gather-and-build-context-pack.md) | workshop-prep | [01](lab/answer-key/01-context-pack.md) |
| Monday | Learn the business and industry | [PRE-01-A](prompts/PRE-01-A-customer-and-industry-brief.md) | workshop-prep | [02](lab/answer-key/02-industry-brief.md) |
| Tuesday | Build the Day-0 hypothesis | [REQ-01-A](prompts/REQ-01-A-day-0-hypothesis.md) | workshop-prep | [03](lab/answer-key/03-day-0-hypothesis.md) |
| Tuesday | Write the questionnaire | [REQ-02-A](prompts/REQ-02-A-question-bank.md) | workshop-prep | [04](lab/answer-key/04-question-bank.md) |
| Tuesday | Send the pre-read | [REQ-02-B](prompts/REQ-02-B-pre-read-email.md) | workshop-prep | [05](lab/answer-key/05-pre-read-email.md) |
| Thursday | Record well and ask why | [Recording checklist](templates/recording-checklist.md) | | [Transcript](sample-data/fabrikam/08-workshop-transcript-p2p-01.md) |
| Thursday | Transcript to requirements register | [REQ-04-A](prompts/REQ-04-A-transcript-to-register.md) | workshop-to-requirements | [06](lab/answer-key/06-requirements-register.md) |
| Thursday | Requirements to user stories | [REQ-04-B](prompts/REQ-04-B-register-to-user-stories.md) | workshop-to-requirements | [07](lab/answer-key/07-user-stories.md) |
| Thursday | Work items in Azure DevOps | [REQ-04-C](prompts/REQ-04-C-create-devops-work-items.md) | workshop-to-requirements | [08](lab/answer-key/08-devops-dry-run.md) |
| Thursday | Confirm with two audiences | [REQ-04-D](prompts/REQ-04-D-confirmation-emails.md) | workshop-to-requirements | [09](lab/answer-key/09-confirmation-emails.md) |

Prefer a checklist? [One workshop, one week](templates/discover-week-checklist.md).

## What you leave Discover with

- A requirements register, confirmed by the process owners and mapped to the business process catalog
- As-is and to-be process flows for your stream
- Every requirement as a user story with acceptance criteria, in Azure DevOps
- A fit-gap with an approach for each gap (Part 3)
- Your input to the solution blueprint

## In this folder

| Folder | What's in it |
| --- | --- |
| [prompts](prompts) | Nine prompts, each with a checklist and a tested example |
| [skills](skills) | Two agent skills that run the week's steps in one go |
| [templates](templates) | Context Pack, recording checklist, weekly checklist |
| [sample-data](sample-data) | Fabrikam emails, RFP extract, statement of work, notes, company profile, transcript |
| [lab](lab) | The Word lab and the answer key |
| [tests](tests) | The checker script and the [test report](tests/test-report.md) |
