# Q1. Scenario and Task Decomposition

## User and problem
The user is an undergraduate student at Northfield University (synthetic) who needs
answers about fees, extensions, transcripts, exams and hostel. The answers are spread
across nine policy documents and a fee system, and policies change each semester
(e.g. the late fine changed from 5% to 3%). A student cannot easily combine "what is
my status" (a system lookup) with "what do the rules say" (documents). The agent does
both and cites its sources.

## Request 1: "I'm S1001. Can I get my transcript?"

| Goal | Subgoal | Depends on | Done when |
|------|---------|-----------|-----------|
| G1 | Validate the student ID | none | ID matches S + 4 digits |
| G2 | Get fee status (tool: lookup_fee_status) | G1 | Tool returns dues, extension status and cleared flag |
| G3 | Retrieve transcript rules | none | TRN-01 clause on fee clearance and charges retrieved with source |
| G4 | Retrieve fee-hold and extension rules | none | HLD-01 definition of "cleared" and EXT-01 treatment of pending extensions retrieved |
| G5 | Decide eligibility | G2, G3, G4 | Decision (not cleared) is consistent with the tool result and the retrieved rules |
| G6 | Write the answer | G5 | Answer states the decision, the reason, at least 3 cited sources and a next step |

G3 and G4 do not depend on G2, so they can be done in any order.

## Request 2: "I owe 60000. Can I pay in 4 months, and how much is the first payment?"

| Goal | Subgoal | Depends on | Done when |
|------|---------|-----------|-----------|
| G1 | Retrieve installment rules | none | INS-01 max months, minimum first payment and approval rule retrieved |
| G2 | Check the request against the rules | G1 | 4 months is within the maximum |
| G3 | Calculate the schedule (tool: calculate_installments) | G2 | Tool returns 24,000, 12,000, 12,000, 12,000 |
| G4 | Write the answer | G3 | Schedule shown, with a note that the plan needs approval, and INS-01 cited |

## Step limit
Both requests finish in 6 steps or fewer, which is the loop's maximum.