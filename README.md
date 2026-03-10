# Monday.com Business Intelligence Agent

## Overview
This project implements a Business Intelligence Agent that connects to Monday.com boards and answers founder-level business questions.

The agent analyzes data from:
- Deals board (sales pipeline)
- Work Orders board (operations data)

It provides insights such as:
- Pipeline size
- Estimated revenue
- Pipeline health
- Operational metrics

## Features

### Monday.com Integration
The system connects directly to the Monday.com API and dynamically retrieves board data.

### Data Resilience
The agent handles messy real-world data including:
- missing values
- inconsistent numeric formats
- incomplete records

### Query Understanding
The agent interprets user questions such as:
- How many deals are in the pipeline?
- What is the pipeline value?
- How many work orders are completed?

### Business Intelligence
The system provides insights including:
- total pipeline value
- number of deals
- operational status
- pipeline health indicator

## Tech Stack

- Python
- Streamlit
- Monday.com API

## Running Locally

Install dependencies
pip install -r requirements.txt
Run the application
streamlit run app.py
---

## Deployment

This application can be deployed using Streamlit Community Cloud.

Steps:
1. Push the project to a GitHub repository.
2. Login to https://share.streamlit.io
3. Select the repository.
4. Choose `app.py` as the main file.
5. Click Deploy.

The deployed app will generate a public URL accessible to users.

---

## Architecture

User → Streamlit Interface → Monday API → Data Processing → Business Insights
