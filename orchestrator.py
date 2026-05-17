import os
from google import genai
from google.genai import types
from dotenv import load_dotenv
from agents import STATS_ANALYST_PROMPT, STRATEGIST_PROMPT, DEVILS_ADVOCATE_PROMPT
from tools import fetch_live_match_data, fetch_historical_stats
from tenacity import retry, wait_exponential, stop_after_attempt
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown

console = Console()

@retry(
    wait=wait_exponential(multiplier=2, min=15, max=65), 
    stop=stop_after_attempt(5)
)
def chat_send_message_with_retry(chat, prompt):
    return chat.send_message(prompt)

@retry(
    wait=wait_exponential(multiplier=2, min=15, max=65), 
    stop=stop_after_attempt(5)
)
def generate_content_with_retry(client, model, contents, config):
    return client.models.generate_content(model=model, contents=contents, config=config)


# Load environment variables
load_dotenv()

# Initialize the Gemini Client
# Assumes GEMINI_API_KEY is set in the environment
client = genai.Client()

def print_turn(agent_name: str, content: str, color: str = "cyan"):
    panel = Panel(Markdown(content), title=f"[bold {color}]🏏 {agent_name.upper()} 🏏[/bold {color}]", border_style=color)
    console.print(panel)

def run_match_strategist(match_state: str):
    """
    Executes the multi-turn logic loop for the IPL Match Strategist.
    """
    console.print(Panel(f"[bold]📍 CURRENT MATCH STATE:[/bold]\n{match_state}", border_style="blue"))

    # ---------------------------------------------------------
    # TURN 1: Stats Analyst
    # ---------------------------------------------------------
    analyst_prompt = f"Here is the current match state:\n{match_state}\nPlease fetch any relevant live data or historical stats and provide a summary."
    
    # We use chat so it can natively use tools in a back-and-forth loop if needed
    analyst_chat = client.chats.create(
        model="gemini-2.0-flash",
        config=types.GenerateContentConfig(
            system_instruction=STATS_ANALYST_PROMPT,
            tools=[fetch_live_match_data, fetch_historical_stats],
            temperature=0.2
        )
    )
    
    with console.status("[bold green]Stats Analyst is crunching the data...[/bold green]", spinner="dots"):
        analyst_response = chat_send_message_with_retry(analyst_chat, analyst_prompt)
        analyst_output = analyst_response.text
    print_turn("Stats Analyst", analyst_output, "green")

    # ---------------------------------------------------------
    # TURN 2: Strategist (Initial Proposal)
    # ---------------------------------------------------------
    strategist_initial_prompt = f"Match State: {match_state}\n\nStats Analyst Report: {analyst_output}\n\nPropose a single tactical move based on this."
    
    strategist_chat = client.chats.create(
        model="gemini-2.0-flash",
        config=types.GenerateContentConfig(
            system_instruction=STRATEGIST_PROMPT,
            temperature=0.7,
            max_output_tokens=600
        )
    )
    
    with console.status("[bold blue]Strategist is formulating a plan...[/bold blue]", spinner="dots"):
        strategist_response = chat_send_message_with_retry(strategist_chat, strategist_initial_prompt)
        strategist_proposal = strategist_response.text
    print_turn("Strategist (Initial Proposal)", strategist_proposal, "blue")

    # ---------------------------------------------------------
    # TURN 3: Devil's Advocate
    # ---------------------------------------------------------
    advocate_prompt = f"Match State: {match_state}\n\nStrategist's Proposal: {strategist_proposal}\n\nChallenge this move aggressively. Find the flaws and counter-matchups."
    
    with console.status("[bold red]Devil's Advocate is finding flaws...[/bold red]", spinner="dots"):
        advocate_response = generate_content_with_retry(
            client,
            model="gemini-2.0-flash",
            contents=advocate_prompt,
            config=types.GenerateContentConfig(
                system_instruction=DEVILS_ADVOCATE_PROMPT,
                temperature=0.8,
                max_output_tokens=500
            )
        )
        advocate_challenge = advocate_response.text
    print_turn("Devil's Advocate", advocate_challenge, "red")

    # ---------------------------------------------------------
    # TURN 4: Strategist (Final Decision)
    # ---------------------------------------------------------
    strategist_final_prompt = f"The Devil's Advocate challenged your plan with the following argument:\n{advocate_challenge}\n\nMake your absolute final decision. Will you stick to your guns or pivot? Explain your cricket logic as Captain Cool."
    
    with console.status("[bold yellow]Captain Cool is making the final call...[/bold yellow]", spinner="dots"):
        final_response = chat_send_message_with_retry(strategist_chat, strategist_final_prompt)
        final_decision = final_response.text
    print_turn("Strategist (Final Decision)", final_decision, "yellow")

    return final_decision
