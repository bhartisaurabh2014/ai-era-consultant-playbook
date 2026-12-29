# Discover skills

Two agent skills in the open Agent Skills format: a folder with a `SKILL.md` file of instructions, plus templates, references, an example run and test cases.

| Skill | Use it | It returns |
| --- | --- | --- |
| [workshop-prep](workshop-prep) | Before a discovery workshop | Context Pack, Day-0 hypothesis, question bank, pre-read email |
| [workshop-to-requirements](workshop-to-requirements) | After the workshop | Register with quality flags, user stories, confirmation emails, optional Azure DevOps work items |

## How to use them

- **In a tool that supports agent skills:** add the skill folder as it is. The tool reads `SKILL.md` and uses the templates when it needs them.
- **In any other AI chat:** paste the contents of `SKILL.md` as your first message, attach the templates and your inputs, then ask it to follow the steps.
- **For Azure DevOps:** connect the [Azure DevOps MCP Server](https://learn.microsoft.com/azure/devops/mcp-server/mcp-server-overview). Without it, the skill gives you a CSV for Azure Boards import.

## Tested

Both skills were run on the [Fabrikam sample data](../sample-data). See each skill's `tests/test-cases.md` and the [test report](../tests/test-report.md).
