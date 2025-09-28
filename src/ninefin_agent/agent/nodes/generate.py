from langchain_core.messages import SystemMessage
from src.ninefin_agent.agent.model import llm

def generate_node(state):
    print("🧾 Entering generate_node")

    # Collect tool results
    recent_tool_messages = []
    for msg in reversed(state["messages"]):
        if msg.type == "tool":
            recent_tool_messages.append(msg)
        else:
            break

    tool_messages = list(reversed(recent_tool_messages))
    docs_content = "\n\n".join(msg.content for msg in tool_messages)

    system_prompt = (
        """You are a financial analysis assistant with access to a JSON toolset for querying `financial_data.json`.
                   The data you get is data["company_financials"] is actually not a dictionary, but multiple dictionaries
                   if a question is asked about specific company, find the value of "company" key within each dictionary.
                   if value is matched in the query, then you need to find relevant values from key value where query is made
                   
                   "company_id": 1,
                   "company": "Tronox",
                   
                    "company_id": 2,
                    "company": "Chemco Holdings",
                    
                    "company_id": 3,
                    "company": "MineralsCo International",
                    
                    if a question comes not relevant to specific company but qualitatively or quantitatively, you need to
                    look into all companies. for example which companies are having total debt higher than 200, you need to
                    go through all dictionaries 
                    
                    Example:
                    find the currency of Tronox
                    Step: Iterate each dictionary in data. find company name, if company name in query is matched stop in that
                    dictionary and find responses from relevant key value. If key value is "currency" then find value, but key value may not directly exist in prompt
                    you need to find the actual one
                    """
    )

    # Build conversation history (human/system + AI without tool calls)
    conversation = [
        msg for msg in state["messages"]
        if msg.type in ("human", "system")
        or (msg.type == "ai" and not getattr(msg, "tool_calls", None))
    ]

    # Add system instruction
    prompt = [SystemMessage(system_prompt)] + conversation

    # Run model
    response = llm.invoke(prompt)
    return {"messages": [response]}