config = {
    "name": "create_ticket",
    "type": "api",
    "method": "POST",
    "path": "/api/tickets/create",
    "emits": ["support_ticket_workflow"]
}

async def handler(input, context):
    data = input.get("body", {})

    ticket = {
        "title": data.get("title"),
        "description": data.get("description"),
        "email": data.get("email"),
        "status": "OPEN"
    }

    # Emit the workflow event
    # Assuming context.emit takes a dict with topic and data
    await context.emit({
        "topic": "support_ticket_workflow",
        "data": {
            "ticket": ticket
        }
    })

    return {
        "status": 200,
        "body": {
            "ok": True,
            "message": "Workflow triggered"
        }
    }
