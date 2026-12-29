# Quality rules

Check every requirement against these rules. Flag each problem with a follow-up question that would resolve it. Don't fix it yourself.

| Problem | What it looks like | Example | Follow-up question |
| --- | --- | --- | --- |
| **Conflict** | Two requirements can't both be true | "2% price tolerance" and "zero price tolerance for UK fixed-price contracts" | Which rule applies, and to which suppliers? Who decides? |
| **Not testable** | No result you could observe or measure | "Approvals should be faster" | What target, for example approved within how many working days? |
| **Wish** | A goal or feeling, not something the system does | "The system should be easier than AX" | Is there a specific task that is hard today? |
| **Possible duplicate** | The same need said again in other words | "If PO, receipt and invoice agree, nobody should touch it" | Is this the same as REQ-x? |
| **Out of scope** | Belongs to another stream or isn't in the statement of work | "Invoices for capital purchases" in a P2P workshop | Which stream owns it? |
| **Missing information** | Needs a value, owner or rule nobody gave | A threshold with no currency | Who can give us the value, and by when? |

## A testable requirement names

1. **Who:** the role or system.
2. **What:** the action or rule.
3. **A result you can observe:** a value, a state or an outcome someone could check.

> Not testable: "Invoices should be processed faster."
> Testable: "Invoices that match the PO and product receipt within tolerance post without manual review."
