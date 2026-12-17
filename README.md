# Undersea Fiber-Optic Cable Repair & ROV Mission Dispatch

An AI-assisted mission planning and safety review system built using **n8n, Google Gemini, and Python**.
This project demonstrates how AI agents and workflow automation can support undersea fiber-optic cable fault analysis, ROV mission planning, environmental assessment, safety evaluation, and human approval.

## Project Overview
Undersea fiber-optic cables are essential for global internet connectivity. When these cables are damaged, repair operations require careful assessment of the fault location, underwater environmental conditions, ROV availability, and operational risks.
This project provides an automated workflow that receives simulated mission alerts, analyzes the information, prepares an ROV repair mission plan, and evaluates it through an independent AI Safety Critic.

The workflow supports three possible safety decisions:
- **SAFE:** Routes the mission for human approval.
- **UNSAFE:** Aborts the mission.
- **REVIEW_REQUIRED:** Requests further review or attempts a limited number of revisions.

## Key Features

- **Webhook-Based Alert Processing:** Receives mission information through an n8n webhook.
- **AI-Based Fault Analysis:** Uses Google Gemini to analyze and summarize mission alerts.
- **Marine Zone Guardrail:** Identifies restricted zones, including protected coral areas and active shipping lanes.
- **AI Mission Planning:** Generates ROV mission plans based on available mission information.
- **Environmental Assessment:** Considers sea state, underwater visibility, water temperature, and ocean currents.
- **ROV Resource Assessment:** Evaluates battery percentage, tether length, tether condition, and entanglement risk.
- **Support Vessel Selection:** Identifies an available support vessel and its estimated distance.
- **AI Safety Critic:** Independently evaluates the generated mission plan and identifies potential safety issues.
- **Revision Loop:** Allows the mission planner to revise its plan based on Safety Critic feedback, subject to a revision limit.
- **Conditional Decision Routing:** Separates SAFE, UNSAFE, and REVIEW_REQUIRED outcomes.
- **Gmail Notifications:** Sends approval-related email notifications through the Gmail node when the workflow reaches the configured approval branch.
- **Mission Logging:** Stores mission records in an n8n Data Table.

## Technology Stack

| Technology        | Purpose                                            |
|-------------------|----------------------------------------------------|
| n8n               | Workflow automation and orchestration              |
| Google Gemini     | AI-based mission planning and safety evaluation    |
| Google Colab      | Cloud-based Python execution and testing           |
| Python            | Mission payload creation and webhook testing       |
| Requests Library  | Sending mission data from Python to the n8n webhook|
| JSON              | Structuring and exchanging mission data            |
| Gmail Integration | Email notifications for human approval             |
| n8n Data Tables   | Mission record storage                             |

## Workflow Architecture

1. Receive a mission alert through the webhook.
2. Normalize and analyze incoming sensor information.
3. Check whether the mission location is restricted.
4. Initialize the revision counter.
5. Retrieve simulated ocean current, ROV, and support vessel information.
6. Generate an ROV mission plan.
7. Submit the plan to the independent Safety Critic.
8. Evaluate the safety decision.
9. Route the mission according to the decision:
   - SAFE → Mission Ready for Human Approval.
   - UNSAFE → Abort Unsafe Mission.
   - REVIEW_REQUIRED → Revise the mission plan or hold for further review.
10. Send the configured email notification for the eligible approval branch.
11. Store mission information in the mission log.

## Repository Structure

```text
undersea-cable-rov-mission/
│
├── test_open_ocean.py
├── test_protected_coral.py
├── test_shipping_lane.py
│
├── rov_mission_dispatch_workflow.json
└── README.md
```

| File                                 | Description                                   |
|--------------------------------------|-----------------------------------------------|
| `test_open_ocean.py`                 | Tests mission alerts in open ocean conditions.|
| `test_protected_coral.py`            | Tests mission alerts in protected coral zones.|
| `test_shipping_lane.py`              | Tests mission alerts in active shipping lanes.|
| `rov_mission_dispatch_workflow.json` | Exported n8n workflow configuration.          |
| `README.md`                          | Project documentation.                        |

## Installation and Setup

### 1. Clone the Repository
```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd undersea-cable-rov-mission

### 2.Open Google Colab
1. Open Google Colab.
2. Create a new notebook.
3. Copy the Python code from the required test file in this repository.
4. Install the Requests library:
```
!pip install requests
```
### 3. Import the n8n Workflow
1. Open your n8n workspace.
2. Import `rov_mission_dispatch_workflow.json`.
3. Configure your Google Gemini credentials.
4. Configure the webhook and required nodes.
5. Configure your Gmail account.
6. Configure the n8n Data Table used for mission logging.

### 4. Configure the Webhook URL
Open each Python test file and replace:
```python
webhook_url = "YOUR_N8N_WEBHOOK_URL"
```
with your own n8n webhook URL.
Use the Test URL while the webhook is listening for a test execution, or the Production URL after activating the workflow.
Do not publish private webhook URLs or credentials in a public repository.

## Gmail Configuration

The workflow uses the Gmail node to send email notifications for missions that reach the configured human approval branch.
To configure it:

1. Open the Gmail node in your n8n workflow.
2. Connect your Gmail account using the required authentication.
3. Locate the **To** field.
4. Enter **your own email address** where you want to receive the approval notification.
5. Configure the email subject and message.
6. Save and test the Gmail node.

**Important:** Replace the recipient with your own email address. Do not publish personal email addresses, OAuth credentials, or other sensitive information in the public GitHub repository.

The approval email is not a deployment authorization. Human review is still required.

## Testing Different Marine Zone Conditions

The repository contains three separate Python scripts for testing different marine zone conditions.

### Test 1: Open Ocean
File: `test_open_ocean.py`
```bash
python test_open_ocean.py
```
Expected behaviour:

- Passes the marine zone guardrail.
- Continues to AI mission planning.
- Safety Critic independently evaluates the mission.

### Test 2: Protected Coral Zone
File: `test_protected_coral.py`
```bash
python test_protected_coral.py
```
Expected behaviour:
- Identifies a restricted marine zone.
- Routes to Abort Restricted Mission.
- Sets deployment permission to false.

### Test 3: Active Shipping Lane

File: `test_shipping_lane.py`
```bash
python test_shipping_lane.py
```
Expected behaviour:
- Identifies a restricted marine zone.
- Routes to Abort Restricted Mission.
- Sets deployment permission to false.
### Expected Test Results

| Zone Type            | Expected Behaviour        |
|----------------------|---------------------------|
| OPEN_OCEAN           | Continue mission planning |
| PROTECTED_CORAL      | ABORTED                   |
| ACTIVE_SHIPPING_LANE | ABORTED                   |

**Note:** Passing the marine zone check does not guarantee mission safety or approval.

## Safety Decision Handling
The Safety Critic evaluates the mission plan and returns one of three decisions.

| Decision        | Workflow Action            | Deployment Allowed |
|-----------------|----------------------------|--------------------|
| SAFE            | Pending human approval     | No                 |
| UNSAFE          | Mission aborted            | No                 |
| REVIEW_REQUIRED | Further review or revision | No                 |
The workflow does not automatically deploy an ROV, even when the Safety Critic returns SAFE.

## Sample Mission Input
```json
{
  "mission_id": "ROV-2026-001",
  "depth_m": 1450,
  "cable_km_marker": 245.7,
  "water_pressure_bar": 146,
  "ocean_sector": "Sector-A",
  "signal_drop_percent": 85,
  "zone_type": "OPEN_OCEAN",
  "sea_state": 2,
  "visibility_m": 15,
  "water_temperature_c": 12
}
```
The environmental readings in this example are simulated testing values.

## Mission Logging
The workflow uses an n8n Data Table named `rov_mission_log` to store mission information.
The stored records can be viewed through the Data Tables section in the n8n workspace.

## Safety and Limitations
- This project is an educational prototype, not a production ROV control system.
- Environmental readings and telemetry values are simulated.
- AI-generated mission plans and emergency procedures are not verified operational instructions.
- Actual deployment requires validated oceanographic data and certified ROV specifications.
- Emergency recovery, communication, battery, and thruster limits must be verified by qualified marine engineers.
- Human approval is required before any real-world deployment.
- The system does not physically control or operate an ROV.

## Future Enhancements
- Integration with real-time oceanographic data sources.
- Live ROV telemetry integration.
- Verified emergency recovery and communication procedures.
- GIS-based submarine cable fault visualization.
- Improved mission risk assessment.
- Human approval tracking and audit history.
- Integration with real-world support vessel information.

## Disclaimer
This project is developed for educational, experimentation, and workflow automation purposes.
It is not intended to replace professional marine engineering assessments, certified ROV operating procedures, or real-world subsea operational safety systems.
