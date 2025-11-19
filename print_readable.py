def print_readable(response):
    messages = response.get("messages", [])
    print(f"------------ Message -------------")
    for msg in messages:
        # Determine the message type
        msg_type = type(msg).__name__
        # Grab the content safely
        content = getattr(msg, "content", str(msg))
        
        # For ToolMessages, you can also include tool name
        if msg_type == "ToolMessage":
            tool_name = getattr(msg, "name", "unknown tool")
            print(f"{msg_type} ({tool_name}): {content}\n")
        else:
            print(f"{msg_type}: {content}\n")
