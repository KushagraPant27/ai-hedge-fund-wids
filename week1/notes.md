# Week 1 Observations — Finance Agent

## What the LLM Got Right
- **Tool selection & NSE ticker formatting:** Given company names ("TCS" and "Infosys"), the agent accurately mapped them to their NSE symbols (`TCS.NS` and `INFY.NS`) and chose `get_ratios` instead of `get_price` for a profitability question.
- **Grounded arithmetic & structured output:** Rather than hallucinating financial figures, it waited for tool outputs (`18.22%` vs `16.22%` profit margin), computed the 2 percentage-point difference accurately, and formatted the final response strictly into the `Verdict` Pydantic schema.

## Where It Guessed or Fell Short
- **Single-metric definition of "profitability":** The agent relied solely on net profit margin (`profitMargins`) to judge profitability, without considering Return on Equity (ROE) or operating margins—mainly because `get_ratios` doesn't expose those metrics yet.