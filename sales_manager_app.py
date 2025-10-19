import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner, trace, function_tool
import sendgrid
from sendgrid.helpers.mail import Email, To, Content, Mail
from typing import Dict

# Load .env
load_dotenv(override=True)
SENDGRID_API_KEY = os.environ.get('SENDGRID_API_KEY')
FROM_EMAIL = os.environ.get('FROM_EMAIL', 'your-verified-sender@example.com')
TO_EMAIL = os.environ.get('TO_EMAIL', 'your-recipient@example.com')

# SALES AGENT INSTRUCTIONS
instructions1 = "You are a sales agent working for ComplAI, a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. You write professional, serious cold emails."
instructions2 = "You are a humorous, engaging sales agent working for ComplAI, a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. You write witty, engaging cold emails that are likely to get a response."
instructions3 = "You are a busy sales agent working for ComplAI, a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. You write concise, to the point cold emails."

# Email sending utility (as a tool)
@function_tool
def send_email(body: str) -> Dict[str, str]:
    sg = sendgrid.SendGridAPIClient(api_key=SENDGRID_API_KEY)
    from_email = Email(FROM_EMAIL)
    to_email = To(TO_EMAIL)
    content = Content("text/plain", body)
    mail = Mail(from_email, to_email, "Sales Email", content).get()
    resp = sg.client.mail.send.post(request_body=mail)
    print(f"[Email] SendGrid response: {resp.status_code}")
    return {"status": "success", "code": resp.status_code}

# Convert agents to tools
def get_agent_tools():
    sales_agent1 = Agent(name="Professional Sales Agent", instructions=instructions1, model="gpt-4o-mini")
    sales_agent2 = Agent(name="Engaging Sales Agent", instructions=instructions2, model="gpt-4o-mini")
    sales_agent3 = Agent(name="Busy Sales Agent", instructions=instructions3, model="gpt-4o-mini")
    tool1 = sales_agent1.as_tool(tool_name="sales_agent1", tool_description="Write a cold sales email")
    tool2 = sales_agent2.as_tool(tool_name="sales_agent2", tool_description="Write a cold sales email")
    tool3 = sales_agent3.as_tool(tool_name="sales_agent3", tool_description="Write a cold sales email")
    return [tool1, tool2, tool3, send_email]

def build_sales_manager_agent():
    tools = get_agent_tools()
    instructions = """
You are a Sales Manager at ComplAI. Your goal is to find the single best cold sales email using the sales_agent tools.

Follow these steps carefully:
1. Generate Drafts: Use all three sales_agent tools to generate three different email drafts. Do not proceed until all three drafts are ready.
2. Evaluate and Select: Review the drafts and choose the single best email using your judgment of which one is most effective.
3. Use the send_email tool to send the best email (and only the best email) to the user.
Crucial Rules:
- You must use the sales agent tools to generate the drafts — do not write them yourself.
- You must send ONE email using the send_email tool — never more than one.
"""
    return Agent(name="Sales Manager", instructions=instructions, tools=tools, model="gpt-4o-mini")

async def main():
    print("-- Sales Manager Agentic Email App --\n")
    print(f"Sending from: {FROM_EMAIL}")
    print(f"Sending to: {TO_EMAIL}")
    agent = build_sales_manager_agent()
    message = "Send a cold sales email addressed to 'Dear CEO'"
    print("\n[INFO] Running the Sales Manager agent... (this may take a bit)\n")
    with trace("Sales manager execution"):
        result = await Runner.run(agent, message)
    print("\n[RESULT] Workflow finished.\nEmail was sent (check your inbox and spam).\n")

if __name__ == "__main__":
    asyncio.run(main())
