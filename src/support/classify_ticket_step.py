config = {
    "name": "classify_ticket",
    "type": "event",
    "subscribes": ["support_ticket_workflow"],
    "emits": ["ticket.classified"]
}

async def handler(input, context):
    ticket = input.get("ticket", {})
    # In event steps, input might be wrapped in 'data' depending on how it was emitted
    # But usually input is the data payload.
    
    description = ticket.get("description") or ""
    text = description.lower()

    if "payment" in text:
        category = "payment"
        priority = "high"
    elif "bug" in text or "error" in text:
        category = "bug"
        priority = "high"
    else:
        category = "general"
        priority = "medium"

    result = {
        "ticket": ticket,
        "category": category,
        "priority": priority
    }
    
    await context.emit({
        "topic": "ticket.classified",
        "data": result
    })
    
    return result
