# Portfolio Fieldwork

Four short assignments for creators, marketers, value engineers, designers and developers. Each one comes with source material, instructions for your agent, and a worked answer you can check. The people, products and numbers in these exercises are fictional.

| Start with | Make | Check the work |
| --- | --- | --- |
| [An interview transcript](skills/interview-to-story/SKILL.md) | A clip cut sheet and a newsletter passage from a repair-café interview | [Which words did the speaker actually say?](skills/interview-to-story/references/example.md) |
| [A value discovery workshop](skills/value-baseline-workshop/SKILL.md) | A baseline, a capacity estimate and a pilot measurement plan | [Can 160 handoffs support an annual savings claim?](skills/value-baseline-workshop/references/example.md) |
| [A UX task walkthrough](skills/task-flow-review/SKILL.md) | Two implementation tickets with steps to reproduce and retest | [Where does exporting a festival schedule break?](skills/task-flow-review/references/example.md) |
| [A documented API operation](skills/api-handoff/SKILL.md) | A read-only MCP tool contract and acceptance cases | [What should the agent receive when a record is missing?](skills/api-handoff/references/example.md) |

## Try a case in chat

Open a guide and its example from the table. Give your assistant the guide and the **Input** section. Ask it to work the case, then compare the result to **Worked output**. A different conclusion can be defensible when the evidence and reasoning support it.

For example, ask it to compute the handoff desk’s minutes per packet and show the denominator. Then ask what would have to be true before Finance could put a dollar figure on the change.

To make a single ready-to-paste brief offline, clone this repository and use Python 3. No packages or keys are required.

```sh
git clone https://github.com/erickdronski/portfolio-fieldwork.git
cd portfolio-fieldwork
python3 bundle.py value-baseline-workshop > practice.md
python3 bundle.py value-baseline-workshop --answer-key > comparison.md
```

## Use the skills in your own work

Each folder under [skills](skills) follows the [Agent Skills format](https://agentskills.io/specification). Copy the complete folder into the skills directory your client uses. Replace the fictional input with your own approved transcript, workshop notes, task observations or API contract. The guides say which details matter when evidence is missing.

For a portfolio review, pick one case and trace a decision to its input. The value example is a good place to ask how a consultant would distinguish recovered staff time from a budget saving. For a real shipped product or a published experiment, see the [resource library](https://erickdronski.com/resources).

## Read through MCP

Connect a compatible agent to `https://erickdronski.com/mcp`. Ask it to find the value baseline workshop and fetch the entry. The portfolio serves the full guide and example from a pinned revision, so a connected agent can read the case in one fetch. [Connection guide](https://erickdronski.com/ask)

The [JSON index](https://erickdronski.com/resources.json) also lists the portfolio’s public resources, starter prompts, sources and examples. It works with an ordinary HTTP GET.

## License

The original guides, examples and bundler are [MIT licensed](LICENSE). Each guide links to the primary references behind its method.
