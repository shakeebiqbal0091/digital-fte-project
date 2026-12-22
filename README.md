# Daily Life Productivity Digital FTE

A portfolio project for an autonomous AI-powered assistant that manages daily life and professional workflows across communication, scheduling, learning, health, finance, organization, and content creation.

The repository is currently in its foundation stage. It includes agent instructions, reusable skill specifications, generated business content, meeting documentation, and a working Google Calendar meeting scheduler.

## Current Features

- **Meeting Scheduler skill** with cross-time-zone scheduling guidance
- **Email Manager skill** for professional email drafting and organization
- **Content Creator skill** for LinkedIn, Twitter, and Instagram content
- **Google Calendar integration** through the OAuth and application-default-credential scripts
- **Generated project content**, including:
  - AI automation service overview
  - Saudi Arabia AI automation articles
  - Introduction and meeting invitation emails
  - Meeting agenda and follow-up templates

## Project Status

This repository is a specification-first implementation, not yet a complete 15-skill application.

### Implemented now

- Agent context and universal instructions
- Email Manager skill specification
- Content Creator skill specification
- Meeting Scheduler skill specification
- Gmail and Google Calendar MCP configuration files
- Google Calendar scheduling scripts
- Example content and meeting documentation

### Planned next

- Additional skill specifications and subagents
- Automated daily and weekly workflows
- Gmail, Google Drive, Notion, Slack, and search integrations
- Agent state and performance monitoring
- Scheduled hooks and end-to-end autonomous workflows

## Repository Structure

```text
.
|-- .claude/
|   |-- mcp-servers/       # Gmail and Google Calendar MCP definitions
|   `-- skills/            # Email, content, and meeting skill specifications
|-- content/
|   |-- documents/         # Service overview PDF
|   |-- emails/            # Generated email drafts
|   |-- meetings/          # Meeting briefs
|   `-- social-media/      # Generated social media posts
|-- data/                  # Reserved for private personal data
|-- docs/                  # Project documentation
|-- examples/              # Portfolio examples
|-- AGENTS.md              # Universal agent instructions
|-- CLAUDE.md              # Claude Code project context
|-- MEETING_COORDINATION.md
|-- schedule_meeting.py
`-- schedule_meeting_oauth.py
```

## Requirements

- Windows 10 or 11
- Python 3.10 or newer
- A Google account
- A Google Cloud project with the Google Calendar API enabled
- Claude Code or another compatible AI coding assistant (optional for skill usage)

## Step-by-Step Setup

### 1. Clone or open the project

Open PowerShell and move to the project directory:

```powershell
cd "C:\Users\Binary Marvels\Pictures\digital-fte-project"
```

If the project is still in GitHub, clone it first:

```powershell
git clone https://github.com/shakeebiqbal0091/Rootiq-Dashboard.git
cd Rootiq-Dashboard
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell prevents script execution, allow local virtual-environment activation for the current PowerShell session:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Install Python dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure Google Calendar

#### Recommended setup: OAuth

1. Open Google Cloud Console.
2. Create a project or select an existing project.
3. Enable the **Google Calendar API**.
4. Open **Google Auth Platform > Credentials**.
5. Create an **OAuth 2.0 Client ID** of type **Desktop app**.
6. Download the JSON file.
7. Rename the downloaded file to `credentials.json`.
8. Place `credentials.json` in the project root.
9. In the OAuth consent screen, add your Google account as a test user if the app is in testing mode.

The OAuth script creates `token.json` after the first successful sign-in.

#### Alternative setup: application default credentials

The `schedule_meeting.py` script uses Application Default Credentials (ADC). Configure ADC only if you intentionally want service-account-based execution.

```powershell
$env:GOOGLE_APPLICATION_CREDENTIALS="C:\secure-path\credentials.json"
```

ADC credentials must have access to the target calendar. Before using `schedule_meeting.py`, replace `user@example.com` in the script with the actual attendee email address.

## Running the Meeting Scheduler

### OAuth method

From the project root:

```powershell
python schedule_meeting_oauth.py
```

On the first run:

1. A browser window opens for Google sign-in.
2. Approve the Calendar access request.
3. The script saves `token.json`.
4. The script creates a 30-minute event for 8:45 PM in Pakistan time.
5. The event ID and Google Meet/Calendar links are printed.

Later runs reuse `token.json` and normally do not require another sign-in.

### Service account or ADC method

```powershell
python schedule_meeting.py
```

This method uses the calendar credential configured through `GOOGLE_APPLICATION_CREDENTIALS`.

## Expected Meeting Behavior

Both scripts currently create:

- Title: `Project Updates Discussion - General Availability`
- Duration: 30 minutes
- Time: 8:45 PM Asia/Karachi on the current day
- Calendar: `primary`
- Google Meet conference data
- Email and popup reminders
- A placeholder attendee that must be replaced

The scripts do not ask for a meeting time through the command line. Edit `schedule_meeting.py` or `schedule_meeting_oauth.py` to change the title, agenda, attendee, date, or time.

## Using the Claude Code Skills

Start Claude Code from the project root:

```powershell
claude
```

Example requests:

```text
Use the Meeting Scheduler skill to plan a 30-minute client introduction in Saudi Arabia.
Use the Email Manager skill to draft a professional introduction email.
Use the Content Creator skill to create a LinkedIn post about AI automation in Saudi Arabia.
Review CLAUDE.md and summarize the next implementation step.
```

Review generated email, meeting, and social media content before sending or publishing it.

## Security

Never commit credentials or personal tokens.

Keep these files private:

- `credentials.json`
- `token.json`
- Service-account JSON key files
- Personal data under `data/`

Recommended `.gitignore` entries:

```gitignore
.venv/
credentials.json
token.json
*.json-key.json
data/
content/
.claude/state/
.claude/monitoring/
```

The Gmail and Google Calendar configuration files are specifications and may contain placeholders. Do not add real API secrets directly to JSON configuration files.

## Troubleshooting

### `credentials.json` not found

Download a Desktop OAuth client JSON file from Google Cloud and save it as `credentials.json` in the project root.

### `redirect_uri_mismatch`

Use the OAuth script as written. It opens a local authorization server on port `8080`; ensure `http://localhost:8080/` is registered as an authorized redirect URI if needed by the downloaded client configuration.

### Google Calendar API is not enabled

Enable **Google Calendar API** in the Google Cloud project associated with the OAuth client or service account.

### Browser authorization window does not open

Run the script again from a normal PowerShell session and confirm that `webbrowser` can open the default browser.

### Event was not created

- Confirm the OAuth account has access to the target calendar.
- Confirm the placeholder attendee address has been replaced.
- Delete `token.json` if permissions have changed, then sign in again.
- Check that the Google Cloud OAuth test user is authorized.

### Module import errors

Activate the virtual environment and reinstall dependencies:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install pytz google-api-python-client google-auth google-auth-oauthlib google-auth-httplib2
```

## Project Context

- [Universal agent instructions](AGENTS.md)
- [Claude Code project context](CLAUDE.md)
- [Meeting coordination plan](MEETING_COORDINATION.md)
- [Meeting Scheduler skill](.claude/skills/meeting-scheduler/SKILL.md)
- [Email Manager skill](.claude/skills/email-manager/SKILL.md)
- [Content Creator skill](.claude/skills/content-creator/SKILL.md)

## Target Vision

The long-term project target is an 15-skill Digital FTE with five specialized subagents, MCP integrations, and scheduled daily and weekly workflows. The current repository is the foundation for that system and will expand incrementally using the specification-first approach documented in `CLAUDE.md`.
