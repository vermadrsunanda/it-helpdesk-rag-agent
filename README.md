# IT Helpdesk RAG Agent

A Microsoft Foundry prototype by Dr. Sunanda Verma. The agent answers employee IT questions using sample operating procedures for VPN connectivity, account access, device troubleshooting, and security incident escalation. It cites the applicable SOP and directs the user to the relevant support team when needed.

## Architecture

```mermaid
flowchart LR
    Q["Employee question"] --> A["Foundry agent"]
    A --> F["File Search"]
    F --> D["Sample IT SOPs"]
    F -->|Relevant passages| A
    A --> R["Suggested steps and SOP citations"]
```

The agent uses GPT-4.1-mini and the Foundry File Search tool. For routine issues it gives the applicable SOP steps before requesting details needed to route the issue. For signs of compromise it prioritizes the incident procedure and Security escalation.

## Reproduce in Foundry

1. Create a prompt agent using a GPT-4.1-mini deployment and connect the sample PDFs in [docs](docs/) through File Search.
2. Paste the [reference agent instructions](agent-instructions.md) and save the agent. Try a VPN connectivity question and inspect the File Search trace.
3. Under **Evaluation**, create an agent evaluation for the saved version with **Individual turns**. Upload the [50-question CSV](evaluation/IT_Helpdesk_Foundry_Eval.csv) as the existing dataset. Use the `query` field for prompts and `ground_truth` as the reference answer. Keep the CSV in the evaluation dataset area.
4. Select **Task adherence** and **Response completeness**, set GPT-4.1-mini as judge, and run once.

## Evaluation results

| Metric | Version 4 | Final run |
|---|---:|---:|
| Response completeness | 49/50 (98%) | 50/50 (100%) |
| Task adherence | 50/50 (100%) | 50/50 (100%) |
| Median response latency | 7.9 s | 7.9 s |
| P95 response latency | 8.8 s | 8.5 s |

The pass counts come from the two configured Foundry evaluators on the same 50-question dataset. The final run took about 11 minutes.

Two cases drove the prompt revisions. For **IT-Q010**, the baseline asked for more information without calling File Search. The revision instructed the agent to retrieve the SOP and provide initial checks before asking a follow-up. For **IT-Q042**, the first revision suggested routine OneDrive troubleshooting for unexplained mass file renames. The final revision prioritized reporting possible compromise to Security and omitted the routine checks.

This repository documents a portfolio prototype evaluated in Microsoft Foundry.
