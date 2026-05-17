import sys
import io

# Set encoding for Windows terminal
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from orchestrator import run_match_strategist
from rich.console import Console
from rich.prompt import Prompt
from rich.panel import Panel

console = Console()

def main():
    console.print(Panel.fit("[bold cyan]🏏 Welcome to Captain Cool - Match State Input 🏏[/bold cyan]", border_style="cyan"))
    console.print("[dim]Please enter the current match details (press Enter to use defaults or leave blank).[/dim]\n")
    
    match_name = Prompt.ask("[bold green]Match[/bold green] (e.g., CSK vs MI)", default="CSK vs MI")
    input1 = Prompt.ask("[bold green]• Innings (1 or 2), over, ball, current score, wickets[/bold green]", default="2nd innings, 18.2 overs, 165/4")
    input2 = Prompt.ask("[bold green]• Team batting, team bowling, who's on strike, who's at non-striker end[/bold green]", default="MI batting, CSK bowling, Hardik on strike, Pollard non-striker")
    input3 = Prompt.ask("[bold green]• Bowlers remaining (overs used per bowler)[/bold green]", default="Jadeja (1 left), Pathirana (1 left)")
    input4 = Prompt.ask("[bold green]• Pitch conditions (turning / flat / two-paced) + dew factor + venue[/bold green]", default="Flat pitch, heavy dew, Wankhede")
    input5 = Prompt.ask("[bold green]• Required run rate / target (if 2nd innings)[/bold green]", default="Target: 195 (Req: 15 RPO)")
    input6 = Prompt.ask("[bold green]• Impact Player still available? Powerplay/death-overs context[/bold green]", default="Impact player used, Death overs context")

    match_state = (
        f"Match: {match_name}\n"
        f"Innings, Over, Score: {input1}\n"
        f"Teams & Batsmen: {input2}\n"
        f"Bowlers Remaining: {input3}\n"
        f"Pitch, Dew & Venue: {input4}\n"
        f"Target/RRR: {input5}\n"
        f"Impact Player & Phase: {input6}"
    )

    console.print("\n[bold cyan]🚀 Starting pipeline with the provided match state...[/bold cyan]\n")
    try:
        run_match_strategist(match_state)
    except Exception as e:
        import traceback
        if hasattr(e, 'last_attempt') and e.last_attempt is not None:
            console.print(f"\n[bold red]\\[ERROR] Underlying API Error:[/bold red] {e.last_attempt.exception()}")
        else:
            console.print(f"\n[bold red]\\[ERROR] Pipeline failed. Did you set GEMINI_API_KEY in the .env file?[/bold red]\nDetails: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
