<h1>🤖 Motia AI Support System</h1>

<p>
  <strong>Motia AI Support System</strong> is an AI-powered customer support ticketing workflow built using <strong>Motia</strong>.
  It demonstrates how automated workflows can ingest support tickets, classify them using AI-driven logic, route them to the correct team,
  and send notifications through a structured, multi-step pipeline.
</p>

<p>
  This project serves as a <strong>reference implementation</strong> for building intelligent workflow-based systems using Motia.
</p>

<hr />

<h2>📌 Overview</h2>

<p>
  Modern customer support systems require automation, intelligent routing, and scalability.
  This project showcases how Motia can be used to orchestrate an end-to-end support workflow,
  from API ingestion to decision-making and notifications.
</p>

<hr />

<h2>✨ Key Features</h2>

<ul>
  <li>REST API endpoint for ticket creation</li>
  <li>Automated ticket classification (category &amp; priority)</li>
  <li>Intelligent team assignment (Support / Engineering)</li>
  <li>Notification handling via workflow steps</li>
  <li>Visual workflow monitoring using Motia Workbench</li>
</ul>

<hr />

<h2>🔁 Workflow Steps</h2>

<ol>
  <li>
    <strong>Create Ticket</strong><br />
    Accepts a support ticket through an HTTP API endpoint.
  </li>
  <li>
    <strong>Classify Ticket</strong><br />
    Analyzes the ticket description to determine its category and priority.
  </li>
  <li>
    <strong>Assign Team</strong><br />
    Routes the ticket to the appropriate team based on classification.
  </li>
  <li>
    <strong>Send Notification</strong><br />
    Logs ticket details and assigned team to the console.
  </li>
</ol>

<hr />

<h2>🛠️ Tech Stack</h2>

<ul>
  <li><strong>Node.js</strong> (v18+)</li>
  <li><strong>Python</strong> (v3.10+)</li>
  <li><strong>Motia</strong> – Workflow orchestration</li>
  <li><strong>REST APIs</strong></li>
</ul>

<hr />

<h2>📦 Prerequisites</h2>

<ul>
  <li>Node.js <strong>v18 or higher</strong></li>
  <li>Python <strong>v3.10 or higher</strong></li>
</ul>

<hr />

<h2>⚙️ Installation</h2>

<pre><code>npm install</code></pre>

<p>
  <em>Python dependencies are installed automatically via the postinstall script.</em>
</p>

<hr />

<h2>▶️ Running the Application</h2>

<pre><code>npm run dev</code></pre>

<p>This will:</p>
<ul>
  <li>Start the Motia runtime</li>
  <li>Launch the Workbench UI at <strong>http://localhost:3000</strong></li>
</ul>

<hr />

<h2>✅ Verification</h2>

<p>You can verify the system by creating a test support ticket.</p>

<h3>Send a Test Request</h3>

<pre><code>
curl -X POST http://localhost:3000/api/tickets/create \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Payment failed",
    "description": "My payment failed when trying to checkout.",
    "email": "user@example.com"
  }'
</code></pre>

<h3>Expected API Response</h3>

<pre><code>{
  "ok": true,
  "message": "Workflow triggered"
}</code></pre>

<h3>Expected Server Output</h3>

<pre><code>
Notification sent
Title: Payment failed
Team: engineering
</code></pre>

<hr />

<h2>📂 Project Structure</h2>

<pre><code>
src/
└── support/
    ├── create_ticket_step.py        # API endpoint for ticket ingestion
    ├── classify_ticket_step.py      # Ticket classification logic
    ├── assign_team_step.py          # Team routing logic
    ├── send_notification_step.py    # Notification handler
    └── support_ticket.workflow.yml  # Workflow definition
</code></pre>

<hr />

<h2>🖥️ Workflow Visualization</h2>

<p>
  The Motia AI Support System follows a linear, event-driven workflow:
</p>

<ul>
  <li>HTTP API Trigger receives the support ticket</li>
  <li>Ticket data is created and validated</li>
  <li>AI-based classification determines category and priority</li>
  <li>Ticket is routed to Support or Engineering</li>
  <li>Final notification is generated</li>
</ul>

<p>
  This workflow ensures scalability, modularity, and easy extensibility for future enhancements.
</p>

<hr />

<h2>🚀 Future Enhancements</h2>

<ul>
  <li>Integrate Large Language Models (LLMs) for smarter classification</li>
  <li>Add email, Slack, or Teams notifications</li>
  <li>Persist tickets to a database</li>
  <li>Add authentication and rate limiting</li>
  <li>CI/CD pipeline using GitHub Actions</li>
</ul>

<hr />


<h2>🙌 Acknowledgements</h2>

<p>
  Built using <strong>Motia</strong> to demonstrate modern AI-driven workflow automation.
</p>
