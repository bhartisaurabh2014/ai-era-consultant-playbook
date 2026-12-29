# Azure DevOps dry run: P2P-01, Fabrikam

*Expected output of prompt REQ-04-C, step 1. Nothing has been created. Also available as [CSV for Azure Boards import](08-devops-import.csv).*

Parents are the business process work items in the project. The agent waits for "create" before doing anything.

| Type | Title | Parent | Tags | Acceptance criteria |
| --- | --- | --- | --- | --- |
| User Story | REQ-P2P-006 Block duplicate vendor invoices | Vendor invoices | P2P-01; REQ-P2P-006 | 3 criteria |
| User Story | REQ-P2P-007 Non-PO invoice approval in the system | Vendor invoices | P2P-01; REQ-P2P-007 | 4 criteria |
| User Story | REQ-P2P-008 India GST captured at invoice entry | Vendor invoices | P2P-01; REQ-P2P-008 | 3 criteria |
| User Story | REQ-P2P-009 Tax returns from the system | Purchase tax returns | P2P-01; REQ-P2P-009 | 2 criteria |
| User Story | REQ-P2P-010 Weekly payment proposals with bank files | Vendor payments | P2P-01; REQ-P2P-010 | 2 criteria |
| User Story | REQ-P2P-011 Supplier self-service for invoice status | Supplier enquiries | P2P-01; REQ-P2P-011 | 2 criteria |
| User Story | REQ-P2P-014 Touchless invoice matching | Vendor invoices | P2P-01; REQ-P2P-014; Blocked | 3 criteria |
| User Story | REQ-P2P-015 Receiving at the dock on a handheld | Product receipt | P2P-01; REQ-P2P-015 | 2 criteria |
| User Story | REQ-P2P-016 Hold reasons and buyer notification | Vendor invoices | P2P-01; REQ-P2P-016 | 2 criteria |
| User Story | REQ-P2P-017 Zero price tolerance for UK fixed-price contracts | Vendor invoices | P2P-01; REQ-P2P-017; Blocked | 2 criteria |

**Not included:** the wish ("easier than AX") and the out-of-scope item (capital purchases).

**Before creating:** the agent searches for existing work items tagged REQ-P2P-006 to 011, because those requirements came from the RFP and may already be in the backlog. Existing items are updated, not duplicated.

**Blocked items:** REQ-P2P-014 and REQ-P2P-017 get a comment: "Blocked: tolerance conflict for UK fixed-price contracts. Helen Carter to decide before the next workshop."
