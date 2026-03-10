# Decision Log

## 1. Assumptions

- The Deals board represents the sales pipeline.
- The Work Orders board represents operational execution data.
- Numeric fields inside deal records represent pipeline value.
- Status fields indicate whether work orders are completed or ongoing.

## 2. Trade-offs

Due to the limited 6-hour development time, the system uses a rule-based query interpretation approach rather than a full large language model.

This decision ensured:
- faster implementation
- predictable responses
- reduced system complexity

A more advanced system could integrate an LLM for deeper query understanding.

## 3. Data Resilience

The provided dataset contains messy real-world data such as:

- missing values
- inconsistent numeric formatting
- incomplete records

The system handles this by:

- ignoring invalid numeric values
- cleaning commas in numbers
- using try/except blocks to prevent crashes

This ensures that the agent still provides meaningful insights even when data quality is imperfect.

## 4. Leadership Updates Interpretation

The requirement "prepare data for leadership updates" was interpreted as providing high-level business summaries.

The agent generates leadership-level insights such as:

- total pipeline value
- number of deals
- pipeline health
- operational execution metrics

These insights help founders quickly understand business performance.

## 5. Future Improvements

With more development time, the system could be extended to include:

- natural language understanding using LLMs
- sector-based analysis
- automated leadership dashboards
- visual analytics charts