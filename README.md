# Request to AI map

Turn a CSV of recurring team requests into a Markdown report of current workload.
Get one recommendation per request type based on rules, judgement, risk, and self-service.
Use the roadmap and baseline to choose a pilot and measure what changes.

## How to run it

From the repository folder, run this with Python 3. It uses only the Python standard library.

```text
python scripts/size_requests.py sample_data/people_ops_requests.csv
```

On Windows, use `py -3` in place of `python` if needed.

For Claude Code, copy the folder to `~/.claude/skills/request-to-ai-map/` so that `SKILL.md` is directly inside it. Open Claude Code and enter `/request-to-ai-map` to run the included sample. To use your own CSV, enter `/request-to-ai-map "C:/path/to/your.csv"`.

The columns are `request_type`, `monthly_volume`, `avg_minutes`, `rule_based`, `needs_judgement`, `risk_if_wrong`, and `self_service_possible`. Use a whole number for monthly volume and a number for average minutes. Both can be zero. Use `high`, `medium`, or `low` for rule-based work and risk, and `yes` or `no` for judgement and self-service.

## Example output

The sample uses invented People Ops request types. The script prints a workload table, the roadmap with first-version changes, later changes, and requests that stay with people, and instructions for comparing the before and after measures.

See the [full sample report](example_output.md).

## How I tested it

I ran the script on the invented People Ops CSV and compared the recommendations with my own judgement.

- I agree with moving leave balance questions to self-service. This low-risk request takes 20 hours per month today, so it has room for meaningful time savings.
- I disagreed with keeping policy acknowledgements with people. In the first sample, self-service was marked unavailable and the workload was below the threshold for full automation. I updated the sample to reflect my assumption that employees can acknowledge policies directly. The existing rule now recommends self-service.
- I raised the minimum workload for end-to-end AI from 10 to 20 hours per month to focus full automation on larger workloads. Employment certificates (20 hours per month) still qualify. For onboarding checklists (18 hours per month), the sample rules are clear and self-service is unavailable. The updated rule recommends AI drafting with human approval.

## Agent, MCP and skill in plain words

- **Agent** - An agent is a model that plans and uses tools in a loop to reach a goal. It can check the result of one step and decide what to do next.
- **MCP** - MCP is a standard plug that lets an AI app use another system's data or actions. For example, it can let the app look up a request in a ticketing system.
- **Skill** - A skill is a folder of instructions and scripts Claude loads when the task needs it. This skill tells Claude how to run the workload script and present the report.

## Where this came from

I built this around a pattern from operations work - moving managed requests to self-service and measuring the time saved.
