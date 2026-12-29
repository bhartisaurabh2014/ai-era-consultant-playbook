# Azure DevOps

## How the work items are built

| Work item field | Taken from |
| --- | --- |
| Work Item Type | User Story, or the requirement type the project uses |
| Title | Requirement ID and short title, under 100 characters |
| Description | The story: As a … I want … so that … |
| Acceptance Criteria | The Given / When / Then criteria |
| Parent | The business process work item the requirement belongs to |
| Tags | Workshop ID; requirement ID; Blocked, if the story is blocked |
| Comment | Transcript source: workshop ID and timestamp, and who raised it |

## Dry run format

```text
| Type | Title | Parent | Tags | Acceptance criteria |
```

Create nothing during the dry run. Leave out anything flagged Wish or Out of scope. Include Blocked stories with the Blocked tag, so the conflict is visible in the backlog.

## Creating with the Azure DevOps MCP Server

Only after the consultant replies "create":
1. Search for an existing work item tagged with the same requirement ID. If one exists, report it and update it instead.
2. Create the work item with the fields above.
3. Link it to its parent.
4. Add the source comment.
5. Report each created work item ID next to its requirement ID.

The MCP Server acts with the signed-in user's Azure DevOps permissions. See [Azure DevOps MCP Server](https://learn.microsoft.com/azure/devops/mcp-server/mcp-server-overview).

## Without MCP: CSV import

Produce the dry run as CSV:

```text
Work Item Type,Title,Description,Acceptance Criteria,Tags
```

The consultant imports it in Azure Boards (Boards › Queries › Import work items) and sets the parents.
