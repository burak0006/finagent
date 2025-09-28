from langchain_community.tools.json.tool import JsonSpec
from langchain_community.agent_toolkits import JsonToolkit
from pathlib import Path
import json


ROOT_DIR = Path(__file__).resolve().parents[4]
DATA_PATH = ROOT_DIR / "data" / "financial_data.json"

with open(DATA_PATH, "r") as f:
    data = json.load(f)

# Now the JSON is navigable by name
json_spec = JsonSpec(dict_=data, max_value_length=4000)
json_toolkit = JsonToolkit(spec=json_spec)
json_tools = json_toolkit.get_tools()