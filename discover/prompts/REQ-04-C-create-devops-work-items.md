# REQ-04-C · Create the work items in Azure DevOps

| | |
| --- | --- |
| **Stage · activity** | Requirements · REQ-04 Turn the workshop into requirements |
| **When** | Thursday afternoon, after you've reviewed the stories |
| **You need** | The reviewed user stories, and either the Azure DevOps MCP Server connected or Azure Boards CSV import |
| **You get** | Work items in the customer's backlog, linked to their business process, with nothing created before you say so |
| **Level** | 3 (agent with the [Azure DevOps MCP Server](https://learn.microsoft.com/azure/devops/mcp-server/mcp-server-overview)). No MCP? Use the CSV option below. |

## Prompt

```text
You have access to the Azure DevOps MCP Server for project {project}.
Use the attached reviewed user stories from workshop {workshop ID}.
The parent business process work items are: {list of parent IDs and names}.

Step 1, dry run. Do not create anything yet. List the work items you would
create as a table:
Type | Title | Parent | Tags | Acceptance criteria
- Type is {User Story, or the requirement type your project uses}.
- Tags include the workshop ID and the requirement ID.

Step 2. Wait until I reply "create".

Step 3. Create each work item, link it to its parent, and add a comment with
the transcript source. Then list the IDs you created.

Rules:
- Never create an item flagged Wish or Out of scope.
- Create Blocked items with the tag "Blocked" and the reason as a comment, so the
  conflict is visible in the backlog.
- Before creating, search for an existing work item with the same requirement
  ID. If one exists, tell me and update it instead of creating a duplicate.
- Keep titles under 100 characters.
```

## No MCP? Use CSV import

Ask the same prompt for Step 1 only, as a CSV with these columns:

```text
Work Item Type,Title,Description,Acceptance Criteria,Tags
```

Then import it in Azure Boards (**Boards › Queries › Import work items**) and set the parents.

## Check the output

- [ ] The dry run lists only reviewed stories; no wishes or out-of-scope items
- [ ] Blocked stories carry the Blocked tag and their reason
- [ ] Every item has a parent and tags for the workshop and requirement ID
- [ ] Nothing was created until you said "create"

## Tips

- **Never let an agent write straight from a raw transcript into a customer's backlog.** You'll spend the next week deleting duplicates.
- **Permissions:** the MCP Server acts with your Azure DevOps permissions. Test it in a practice project first.

**Tested on:** the Fabrikam user stories, dry run only · **Expected output:** [answer key](../lab/answer-key/08-devops-dry-run.md)
