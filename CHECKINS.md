Use this file to commit information clearly documenting your check-ins' content. If you want to store more
information/details besides what's required for the check-ins that's fine too. Make sure that your TA has had a chance
to sign off on your check-in each week (before the deadline); typically you should discuss your material with them
before finalizing it here.

# Project 2 Check-in 1

### Description of Discussion with TA
**Summarization overview:**
- Summarization should be non trivial
   - It can’t just be like “the runtime is x”
   - A better example would be: "relate the runtime to the size of the input"
      - Big O analysis
- The way you summarize a bunch of results needs to be more than just an average
  - Filtering results in some way
  - More than just a plain flame graph
- Steer clear of saying this is a “flame graph with some trivial extension”
   - Roughly half the work is building the representation
- “Multiple runs” means either multiple runs of the analyzer by the user OR multiple runs of the program by the analyzer
  
**Candidate 1: Test coverage:**
- Dynamic analysis of test coverage
- There’s line coverage, branch coverage, and path coverage
- Path coverage would the interesting thing for this type of analysis
    - Path coverage is exponential with respect to the number of sequential of if statements
    - Can be challenging to summarize the results for path explosion
    - How to handle loops?

**Candidate 2: Network requests:**
- Network requests are something that not as any people have heard of, it's a better idea than just a flame graph
- Could frame it as API tokens, latency, etc.
- Might be hard to make complex enough, similar issue to the flame graph
  
**Summarization vs. Visualization:**
- For visualization, VSCode extension is fine, doesn’t need to be an artifact
- Summarization is different from visualization
  - Summarization is combining multiple runs
    - E.g., summarization without visualization is a spreadsheet
  - Visualization is making that data look nice
    - E.g., visualization without summarization is visualizing one run
   
### Followup Tasks
- Select final project idea
- Start brainstorming project details and design
- Start brainstorming modular design to allow for parallel development ASAP
