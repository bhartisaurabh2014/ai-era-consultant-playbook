# PRE-01-A · Customer and industry brief

| | |
| --- | --- |
| **Stage · activity** | Presales · PRE-01 Research the customer and industry |
| **When** | Monday, before you write any questions |
| **You need** | The company website text, annual report or news (pasted or attached) |
| **You get** | A one-page brief that separates facts from industry patterns |
| **Level** | 1 (any AI chat) |

## Prompt

```text
You are a senior Dynamics 365 Finance and Supply Chain consultant preparing
for discovery workshops with {customer} on the {stream} stream.

Use the company information I've attached.

Write a one-page brief, in this order:
1. The business in three sentences: what they sell, to whom, and where.
2. How they make money, and the KPIs leadership is likely to watch.
3. Rules and regulations that touch {stream} for this company.
4. The {stream} processes that usually hurt in this industry, and why.
5. Five things I must confirm in the first workshop.

Rules:
- Label every point "From sources" or "Typical for the industry".
- Use only numbers that appear in the sources. Do not invent figures.
- Keep it to one page.
```

## Check the output

- [ ] Every point is labelled "From sources" or "Typical for the industry"
- [ ] No number appears that isn't in your sources
- [ ] The five things to confirm are specific to this customer, not generic

## Tips

- **Read it, don't trust it.** The brief is a starting point. Check anything you'll repeat in front of the customer.
- **Different industries, different pains.** Pharma points to batch traceability and quality holds. Professional services points to project accounting and revenue recognition. If the brief reads the same for any industry, ask again with more detail.

**Tested on:** Fabrikam sample file 07, with 01 and 05 for context · **Expected output:** [answer key](../lab/answer-key/02-industry-brief.md)
