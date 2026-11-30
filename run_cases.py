import time, glob, os
from src.agent.loop import run_loop

CASES = {
    1: "Hi, what can you help me with?",
    2: "Thanks, that is all I needed.",
    3: "Can I sit the final exam with 70% attendance?",
    4: "How much is the late fee fine?",
    5: "What is the fee status of S1005?",
    6: "I owe 60000. Show me installments over 4 months.",
    7: "I am S1001. Can I get my transcript?",
    8: "I have a problem with my fees.",
    9: "Who will win the cricket match tonight?",
    10: "What does the latest notice say about fee deadlines?",
}

for n, q in CASES.items():
    r = run_loop(q)
    traces = glob.glob("traces/*")
    newest = max(traces, key=os.path.getmtime) if traces else "none"
    print(f"\n=== Case {n}: {q}\nstatus: {r['status']}\nanswer: {r['answer']}\ntrace: {newest}")
    time.sleep(25)