# Progress (Member 1 branch: member1-agent)

## Done
- Repo, venv, docs EXM-01/HST-01/CAL-01, students.json, test sets, Q1 draft, loop_design.md
- stubs.py, loop.py (708 lines), tests/test_loop.py (10 passing, offline)
- Model: gemini-2.5-flash-lite (free tier)

## Known bugs (from traces/, keep those traces as Q8 evidence)
1. Empty model response is reported as "temporary service error" and not retried.
2. Raw model replies are not saved in traces, so malformed-JSON failures cannot be diagnosed.
3. Reflection model call answers in thought/action format, giving "Unparseable reflection response".
4. Model invented an action name (search_knowledge_base) on S1001 run; loop rejected it correctly.
5. Antigravity edited .env.example, which was not requested. Check the diff for secrets.

## Next
- Fix bugs 1 to 3, rerun S1001 hard case, greeting, vague, out-of-scope
- Wait for teammates' docs and tools, then swap stubs for real tools in get_default_tools()
- Q7 cases #1, #8, #9 traced; Q2 write-up with one full trace; Q8 notes; demo