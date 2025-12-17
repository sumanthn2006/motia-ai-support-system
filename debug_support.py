import asyncio
import sys
import os

# Add src to path just in case, though we will import by file path logic or assume we run from root
sys.path.append(os.path.join(os.getcwd(), "src"))

# Mock Context
class MockState:
    async def set(self, group, key, value):
        print(f"[MockState] Set {group}/{key} = {value}")

class MockContext:
    def __init__(self):
        self.state = MockState()

    async def emit(self, event):
        print(f"[MockContext] Emitted: {event['topic']} Data: {event.get('data')}")

# Import steps
# We need to import them dynamically or assume structure
from src.support.classify_ticket_step import handler as classify_handler
from src.support.assign_team_step import handler as assign_team_handler
from src.support.send_notification_step import handler as send_notification_handler

async def run_test():
    print("--- Testing Support Workflow Logic ---")
    
    # 1. Create Data (simulating API input)
    initial_ticket = {
        "title": "Payment failed",
        "description": "My payment failed when trying to checkout.",
        "email": "user@example.com"
    }
    
    print(f"\nStep 1: Input Ticket: {initial_ticket}")
    
    # 2. Run Classify
    ctx1 = MockContext()
    input1 = {"ticket": initial_ticket} # Assuming workflow passes data like this
    print("Running classify_ticket...")
    result1 = await classify_handler(input1, ctx1)
    print(f"Result 1: {result1}")
    
    # 3. Run Assign Team
    # The input for step 2 should be the result (or data) from step 1
    # classify emits ticket.classified with {ticket, category, priority}
    ctx2 = MockContext()
    # Simulate picking up the emitted data
    input2 = result1 
    print("\nRunning assign_team...")
    result2 = await assign_team_handler(input2, ctx2)
    print(f"Result 2: {result2}")
    
    # 4. Run Send Notification
    ctx3 = MockContext()
    input3 = result2
    print("\nRunning send_notification...")
    result3 = await send_notification_handler(input3, ctx3)
    print(f"Result 3: {result3}")
    
    print("\n--- Test Completed ---")

if __name__ == "__main__":
    asyncio.run(run_test())
