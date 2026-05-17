import os
import sys

# Set encoding for Windows terminal
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

from orchestrator import run_match_strategist

match_state = """Match: KKR vs SRH
Innings, Over, Score: 2nd innings, 16.0 overs, 145/3
Teams & Batsmen: SRH batting, KKR bowling, Klaasen on strike, Markram non-striker
Bowlers Remaining: Narine (1 left), Russell (1 left), Starc (2 left)
Pitch, Dew & Venue: Turning track, no dew, Eden Gardens
Target/RRR: Target: 185 (Req: 10 RPO)
Impact Player & Phase: Impact player used, Death overs context"""

try:
    print("Testing the pipeline programmatically...")
    run_match_strategist(match_state)
except Exception as e:
    import traceback
    traceback.print_exc()
    sys.exit(1)
