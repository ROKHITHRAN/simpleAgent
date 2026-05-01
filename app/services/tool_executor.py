from app.tools.web_search import search_web

def execute_tool(tool_name: str, arguments: dict):

    if tool_name == "search_web":
        return search_web(arguments["query"])

    raise Exception(f"Unknown tool: {tool_name}")