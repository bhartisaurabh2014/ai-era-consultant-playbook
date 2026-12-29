# Test report: Discover prompts and skills

**Date:** 29 December 2026 · **Data:** [Fabrikam sample data](../sample-data) · **Result:** 38 of 38 checks pass

## What was tested

| Item | How | Result |
| --- | --- | --- |
| 9 prompts | Each run in sequence on the Fabrikam files, each using only its prompt and its inputs. Outputs saved in [lab/answer-key](../lab/answer-key) | Pass |
| workshop-prep skill | Run end to end on files 01 to 07 for workshop P2P-01 | Pass (P1 to P11) |
| workshop-to-requirements skill | Run end to end on transcript P2P-01 and the Context Pack; Azure DevOps step as a dry run | Pass (T1 to T13) |
| Repo | Skill frontmatter, prompt structure, every relative link | Pass (S1 to S3) |

The skills run the same steps as the prompt chain, so they produced the same register, stories and emails. The [example runs](../skills) show the full outputs.

## The checks

[check_outputs.py](check_outputs.py) tests what can be tested mechanically. Run it yourself:

```text
cd discover
python3 tests/check_outputs.py                       # the answer key
python3 tests/check_outputs.py --outputs my-outputs  # your own outputs, same file names
```

| Area | What it checks |
| --- | --- |
| Sources | Every Context Pack fact has a source; every industry point is labelled |
| IDs | RFP refinements reuse REQ-P2P-006 to 011; new IDs run on from REQ-P2P-014 |
| Timestamps | Every timestamp exists in the transcript; nothing from the paused section |
| Numbers | Every number in the outputs appears in the inputs; £5,000, ₹5,00,000 and 2% kept exactly |
| Planted problems | Conflict, not testable, wish, possible duplicate and out-of-scope items all flagged |
| Stories | Every requirement has a story with at least two Given / When / Then criteria; conflicts marked Blocked |
| Emails | Executive email of five lines or fewer, under 100 words, no IDs; owner email lists every requirement |
| Azure DevOps | Dry run has every story, no wish or out-of-scope item, Blocked tags, titles under 100 characters |
| Limits | No more than ten must-ask questions; pre-read under 300 words |

**Does the checker catch mistakes?** Five errors were planted in a copy of the outputs: a dropped conflict flag, an invented tolerance, a timestamp inside the paused section, a conflicting story not marked Blocked, and a requirement ID in the executive email. The checker failed on all five.

## What testing changed

| Found | Change |
| --- | --- |
| The question bank stated "90 minutes", a figure worked out rather than given | Output uses the times from the inputs; the prompt takes duration as your input |
| Two stories began "As the …", breaking the story format | Fixed to "As a …"; the checker now tests the format |
| Blocked stories would have been kept out of Azure DevOps, hiding the conflict | Blocked stories are created with a **Blocked** tag and the reason as a comment |
| "Raised by" was unclear when the consultant logs a point on someone's behalf | Rule added: raised by is the customer who stated the need |
| "New or refines" was unclear for related capabilities | Rule added: a related but new capability gets a new ID and names the related one |

## What was not tested

- **Other tools.** The runs used Claude. Prompts are written to work in Microsoft 365 Copilot, ChatGPT and other AI chats, but wording and layout of outputs will differ. Use each prompt's "Check the output" list, or run the checker on your outputs.
- **Work IQ.** The "use my emails and files" option needs a Microsoft 365 tenant with Copilot.
- **Live Azure DevOps.** Only the dry run and the CSV were tested. Creating work items needs a real organisation and the Azure DevOps MCP Server.
- **Quality of judgement.** The checker can't tell whether a requirement is well phrased or a question is the right one. That's your review.
