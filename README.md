# Motia AI Support System

This project implements an AI-powered customer support ticketing system using Motia. It demonstrates a multi-step workflow involving API triggers, AI classification, automated team assignment, and notification handling.

## Workflow Overview

1.  **Create Ticket**: Receives a ticket via an HTTP API endpoint.
2.  **Classify Ticket**: Analyzes the ticket description to determine category and priority.
3.  **Assign Team**: Routes the ticket to the appropriate team (Engineering or Support) based on the category.
4.  **Send Notification**: Logs a notification with the ticket details and assigned team.

## Getting Started

### Prerequisites

- Node.js (v18+)
- Python (v3.10+)

### Installation

1.  **Install Dependencies**:
    ```bash
    npm install
    # This automatically installs Python dependencies via the postinstall script
    ```

### Running the System

1.  **Start the Development Server**:
    ```bash
    npm run dev
    ```
    This starts the Motia runtime and the Workbench UI at [http://localhost:3000](http://localhost:3000).

### Verification

To verify the system is working correctly, you can create a test ticket.

1.  **Send a Test Request**:
    Open a new terminal window and run:
    ```bash
    ```bash
    curl -X POST http://localhost:3000/api/tickets/create \
         -H "Content-Type: application/json" \
         -d '{
               "title": "Payment failed",
               "description": "My payment failed when trying to checkout.",
               "email": "user@example.com"
             }'
    ```

2.  **Expected Output**:

    *   **API Response**:
        ```json
        {
          "ok": true,
          "message": "Workflow triggered"
        }
        ```

    *   **Terminal Output** (in the server terminal):
        ```
        Notification sent
        Title: Payment failed
        Team: support
        ```

## Project Structure

-   `src/support/create_ticket_step.py`: API endpoint to ingest tickets.
-   `src/support/classify_ticket_step.py`: Python step to classify tickets.
-   `src/support/assign_team_step.py`: Python step to assign teams.
-   `src/support/send_notification_step.py`: Python step to "send" notifications (prints to console).
-   `src/support/support_ticket.workflow.yml`: Defines the workflow orchestration.