import chainlit as cl
import httpx
import os

# Point this to your local FastAPI server
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000/audit")

@cl.on_chat_start
async def start():
    # The welcome message when someone opens the app
    await cl.Message(
        content="Welcome to **CloudGuard AI**! 🛡️\n\nPaste your **Terraform** or **Dockerfile** snippet below, and I'll audit it against our database of CIS Benchmarks."
    ).send()

@cl.on_message
async def main(message: cl.Message):
    # Create a UI "Step" (a loading spinner) to show the user what's happening
    async with cl.Step(name="Searching Knowledge Base & Auditing...") as step:
        try:
            # Send the user's code to your FastAPI backend
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    API_URL,
                    # We just send the code snippet now (removed the hardcoded terraform language)
                    json={"code_snippet": message.content}, 
                    timeout=30.0
                )

            if response.status_code == 200:
                data = response.json()

                # Update the spinner dropdown to reveal the exact rule(s) it found in Postgres
                step.output = f"**Rules Found:**\n{data['source']}"

                # Send the final AI analysis as the main chat message
                await cl.Message(content=data['analysis']).send()
            else:
                step.output = "Backend Error"
                await cl.Message(content=f"Error: {response.text}").send()

        except Exception as e:
            step.output = "Connection Error"
            await cl.Message(content=f"Make sure your FastAPI server is running!\nError: {str(e)}").send()
