config = {
    "name": "send_notification",
    "type": "event",
    "subscribes": ["ticket.assigned"],
    "emits": []
}

async def handler(input, context):
    # Depending on how data is passed, input might be the 'data' field directly
    ticket = input.get("ticket", {})
    title = ticket.get("title", "Unknown")
    assigned_team = input.get("assigned_team", "Unknown")
    
    print("Notification sent")
    print(f"Title: {title}")
    print(f"Team: {assigned_team}")

    return input
