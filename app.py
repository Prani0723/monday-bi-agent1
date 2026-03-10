import streamlit as st
import requests
import urllib3

urllib3.disable_warnings()

API_KEY = "eyJhbGciOiJIUzI1NiJ9.eyJ0aWQiOjYzMTAwODE3NiwiYWFpIjoxMSwidWlkIjoxMDA4MTI4NDEsImlhZCI6IjIwMjYtMDMtMTBUMDU6NTY6MjQuMDAwWiIsInBlciI6Im1lOndyaXRlIiwiYWN0aWQiOjM0MTUzMzQ4LCJyZ24iOiJhcHNlMiJ9.XWdFvw5M1DiWaYO2RaziXgBccWIQ1TNGUP4bgT44u5M"

url = "https://api.monday.com/v2"

st.set_page_config(page_title="Monday BI Agent", page_icon="📊")

st.title("📊 Monday.com Business Intelligence Agent")

st.write("Ask founder-level business questions about pipeline or operations.")

question = st.text_input("Ask a business question")

query = """
{
  boards {
    name
    items_page(limit: 500) {
      items {
        name
        column_values {
          text
        }
      }
    }
  }
}
"""

headers = {"Authorization": API_KEY}

response = requests.post(
    url,
    json={"query": query},
    headers=headers,
    verify=False
)

data = response.json()

boards = data["data"]["boards"]

if question:

    question = question.lower()

    deal_count = 0
    pipeline_value = 0
    completed_orders = 0
    ongoing_orders = 0
    missing_values = 0

    for board in boards:

        board_name = (board.get("name") or "").lower()

        for item in board["items_page"]["items"]:

            # DEAL ANALYSIS
            if "deal" in board_name:

                deal_count += 1

                for col in item["column_values"]:

                    text_value = col.get("text")

                    if text_value is None:
                        missing_values += 1
                        continue

                    try:
                        value = text_value.replace(",", "")
                        value = float(value)

                        if value > 0:
                            pipeline_value += value

                    except:
                        pass

            # WORK ORDER ANALYSIS
            if "work" in board_name:

                for col in item["column_values"]:

                    text = (col.get("text") or "").lower()

                    if "completed" in text:
                        completed_orders += 1

                    if "ongoing" in text:
                        ongoing_orders += 1


    # PIPELINE QUESTIONS
    if "pipeline" in question or "deal" in question:

        st.subheader("📈 Pipeline Overview")

        st.metric("Total Deals", deal_count)
        st.metric("Estimated Pipeline Value", f"${pipeline_value:,.0f}")

        # Health indicator
        if deal_count > 100:
            st.success("Pipeline Health: Strong")
        elif deal_count > 30:
            st.warning("Pipeline Health: Moderate")
        else:
            st.error("Pipeline Health: Weak")

        # Founder insight
        st.info(
            "Founder Insight: A strong pipeline suggests good future revenue potential. "
            "Monitoring deal conversion and deal size distribution can further improve forecasting."
        )


    # OPERATIONS QUESTIONS
    elif "work order" in question or "operations" in question:

        st.subheader("⚙ Operations Overview")

        st.metric("Completed Work Orders", completed_orders)
        st.metric("Ongoing Work Orders", ongoing_orders)

        if completed_orders > ongoing_orders:
            st.success("Operations Status: Execution running efficiently.")
        else:
            st.warning("Operations Status: High number of ongoing projects. Monitor capacity.")


    # DATA QUALITY CHECK
    elif "data quality" in question or "missing data" in question:

        st.subheader("🧹 Data Quality Report")

        st.write(f"Missing Values Detected: {missing_values}")

        if missing_values > 0:
            st.warning("Some board records contain missing data.")
        else:
            st.success("Data quality looks clean.")


    # DEFAULT RESPONSE
    else:

        st.subheader("Available Boards")

        for board in boards:
            st.write("•", board["name"])