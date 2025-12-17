config = {
    "name": "assign_team",
    "type": "event",
    "subscribes": ["ticket.classified"],
    "emits": ["ticket.assigned"]
}

async def handler(input, context):
    category = input.get("category")
    team = "engineering" if category == "bug" else "support"

    result = {
        **input,
        "assigned_team": team
    }

    await context.emit({
        "topic": "ticket.assigned",
        "data": result
    })

    return result
