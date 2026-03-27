Use this file to commit information clearly documenting your check-ins' content. If you want to store more
information/details besides what's required for the check-ins that's fine too. Make sure that your TA has had a chance
to sign off on your check-in each week (before the deadline); typically you should discuss your material with them
before finalizing it here.

# Project 2 Check-in 5

## Status of final user study; any feedback and changes planned
The user study has been completed successfully. We performed a task-driven user study, asking a user (i.e. developer familiar with Python) to work with a demo
project we developed, trying to use our coverage tool to increase a provided test suite's coverage to 100%.\
Here are key takeaways and feedback points received:
- The CLI for how to specify source files to test was not clear or intuitive.
- The yellow-coverage (partially covered) metric was confusing.
   - Calling this "Implicit Else Missed" is confusing, since it could be that the implicit else was tested but the if condition was missed.
   - There is no way to determine which branch was actually covered/missed given a "yellow" coverage label.
   - Multiple yellows in the same test class is confusing to determine what actual paths/branches were taken by the tests.
- The ordering of tests in the UI is arbitrary.
- The user used our UI to filter tests and figure out which ones were redundant for the required coverage.
  - It would be nice to determine which tests affect which method via the UI.
 
For our plans, we have already addressed the first feedback piint (i.e. CLI) and enhanced it. 
We also plan to address the issues with the user-friendliness of yellow coverage.
The ordering of tests and figuring out via the UI which tests cover which methods is a lower priority and will be looked at only if time allows.

## Plans for final video (possible draft version)
We don't have yet a concrete plan for a video (i.e. script). But here are some rough outline points to cover in the video:
- Introduce the problem our analysis is trying to solve, being to clearly and visually determine branch coverage in unit tests.
  - We can present this from a user perspective of what they would wish to see from our tool.
- Define the type of program analysis we did.
  - Dynamic analysis summarized over multiple executions of the code.
  - Describe how we instrumented the user's source code with logging statements, which allowed for offline analysis (even though it ran immediately in succession after the user's tests).
- Describe the first user study. How it was conducted, major feedback and results.
- Describe the implementation process and how the system was modularized.
- Describe the second user study, including feedback, takeaways and final adjustments.
- Demo the program using a small demo project.
  - We can try to increase coverage for an existing test suite, utilizing our visualization to do so, also showing how the system runs end-to-end in the process. 

## Planned timeline for the remaining days
In addition to the specified improvements we would like to implement based on the user study's feedback, the other feature we are prioritizing is support 
for showing coverage for multiple source code files in the UI (already supported by the backend). \
With this in mind, here are some dates for our plan: \
Mar 30: Progress with additional enhancement implementations; Draft a concrete plan for the video; Begin work on documentation. \
Apr 2: Finish implementation. \
Apr 4: Finish creating video; Finish docuemntation. \
Apr 6: Finish editing and finalizing the video.

## Progress against the timeline planned for your team, including the specific goals you defined (originally as part of Check-in 2) for Check-in 5
The team is on-track to finish all on time as per the dates specified above. The remaining work deals with last-minute enhancements/fixes, documenation and the video.\

Our proposed timeline in Check-in 4 put today's status at "Iterate based on bugs, user study feedback", which is exactly where we are.

## TA Feedback

- Tracking coverage of missing "implicit" else branches is a cool feature
- Guidelines for the video are roughly the same as the previous one
- Focusing on the user studies is fine for the video, as it will be obvious for the project if it meets the criteria
- If some parts of the tool are not very intuitive but important, can clarify those
  - Implicit else missed is not too relevant to highlight.

# Project 2 Check-in 4

### Status of implementation so far
All individual modules are either done or nearly done. Next steps are integration, testing, and feature extensions (time permitting).

### Plans for final user study
No firm plans yet, we've been mostly focused on implementation this past week.

### Planned timeline for remaining days
- Sunday, Mar 22: Deadline to integrate all modules
- Wednesday, Mar 25: Run second user study
- Friday, Mar 27: Iterate based on bugs, user study feedback
- Monday, Mar 30: Start work on video

### Progress against initial timeline
- Well ahead of schedule
- Done all tasks we identified in Check-in 2
  
### TA feedback

- Progress is good
- If you're far ahead, consider adding more
  - E.g. path or MC/DC coverage
- Final "product" doesn't have to install as a package/module
  - Graders will follow instructions in README to run

# Project 2 Check-in 3

### Mockup of How the Project is Planned to Operate
The user will run `python3 -m pyopsee [source_file] [test_file]` to run the coverage tool on specific files in their project. This will run the tests with branch coverage, producing a treemap, looking similar to this:
![mockup1](https://github.students.cs.ubc.ca/user-attachments/assets/e7a4f942-ca55-43f4-9525-325a1daf004e)
![mockup2](https://github.students.cs.ubc.ca/user-attachments/assets/4e198e1c-63aa-497e-9451-dc1c47078dc4)

The user can click on a class to get more details on the coverage of that class. The colours represent how covered the class is, from red (little coverage) to green (more coverage).

### First User Study
We asked our user the following things:
- Given the sample visualization (module level zoom), rank the code units in order of increasing coverage
- What do you expect to happen when you interact with the “showing coverage for” dropdown?

The first question ensured that our visualization was meaningful and coverage differences were discernable. The second question validated the semantics of filtering.

We got some good feedback from the user:
- Overall the idea makes sense, and can see how it would be useful, particularly for large projects
- The colours are a bit hard to discern given our task of ranking the classes
- The filtering idea is a bit rough around the edges
  - UI-wise, it's unclear what the dropdown does
  - Usefullness-wise, the user stated he doesn't particularly care where the coverage came from, just that the class is covered or not
- Some UI quality of life changes were requested
- The CLI tool felt unfinished
  - Only being able to use one test file and one source file was restrictive
  - It would be better if we could just run it on the project root and have it analyze all test files and all source files

We agreed with the feedback. It made us think more about the CLI and brought our attention to the incomplete filtering semantics.

### Original Design Changes
- Originally we wanted "blocks" of coverage, where a block was separated by branch points, but realized it doesn't really make sense for branch coverage
   - All we really care about is whether or not a branch was taken in the test. Anything that doesn't have a branch will implicitly be tested by default

### Timeline Progress
We're about on schedule. We finished our user study this week and we've roughly figured out transition point data structures. We still need to more explicitly figure out the design. It's still a bit rough around the edges.

Right now, the things we need to finalize and agree on are:
- CLI use cases
- How to use the project with user code (copy the code into our repo? make a Python tool? use Git submodules?)

These should be figured out by Monday, March 16th so we can properly parallelize and make progress.

Our goal for Monday, March 23rd is a working prototype which we can make edits to, finalize, and polish with user study 2 feedback.

### TA Feedback:
- Visualization looks pretty good based on the mockup.
- E.g. Choose 3 tests and aggregate results - very nice.
- Everything looks good overall.
- Okay to support one file, can acknowledge the feedback from the user study about the desire to have the ability to support multiple files, but don’t have to implement everything brought up in the user study in the end.


# Project 2 Check-in 2

### Description of program analysis ideas

We have decided to develop a test coverage analysis tool. The following is a brief summary of the idea, taken from our [Project Proposal](./Project_2_Proposal.pdf):
Test coverage analysis and visualization tool for Python tests. Visualize results in a “treemap” format, enabling filtering and aggregation of results on a per-test basis, and easy identification of modules/classes/methods that are lacking coverage.

### Progress Summary

So far, we have:
* Completed our project proposal in a PDF.
* Conducted discussions about a possible modular design of our project.
* Divided tasks tentatively amongst ourselves, with each person being assigned a module to develop. 

### Planned Division of Responsibility
We have tentatively split up the project into 4 modules:
* Module 0: Convert Python code into AST format (using built-in Python AST functions)
* Module 1: Walk AST(s) to create Project Tree skeleton
* Module 2: Inject trace statements
* Module 3: Fill the empty project tree with logs from modified source evaluation
* Module 4: Visualize results

We've split up responsibility as follows:
* Daven: Modules 0 + 3
* Ron: Module 1
* Ofek: Module 2
* Vihangi: Module 4
* Erica: Either Module 2 or Module 4 depending on which we realize will be more intense

### Follow-up Tasks
* Finalize our technical design of the different modules and who will work on each.
* Decide on integration points between modules (e.g. common data endpoints) and how modules interact.
* Finalize our tech stack and ensure we are all set up to work with it.
* Plan & conduct the first user study.
* Integrate any TA/user study feedback into our design.

### Roadmap & Timeline

The following is a tentative timeline for the upcoming project tasks: 
* Draft (at least describe) all module-interface datastructures by Wednesday, March 11 (all group members).
* Conduct user study next week by Thursday, March 12, then reflect upon the feedback prior to our Friday check-in (one group member - TBD).
* Finalize technical design and modules by Thursday, March 12 as well (can be completed earlier in the week) (all group members).
* Identify all tasks required for each module also by Thursday, March 12. Will be a part of finalizing the technical design and worked on simultaneously (all group members).

### TA Feedback

We updated our Proposal PDF based on the following feedback from our TA meeting:

- Describe more about the analysis and what people will use it for. Real world use cases, what people should expect to see in different scenarios.
- What does “zooming-in” mean? Is it choosing a certain component or something else?
- Mention explicitly what zooming-in means.
- try/except can create some issues due to control-flow differences.
- Also consider if we wanna support async code. It might make sense to not support it due to out of order logs.
- Python has coroutines, which we may not want to support. Coroutines are functions we can pause their executions and then continue later.
- Nested function definitions - we should mention if we would like to consider those as well.
- This makes the TreeMap arbitrarily deep? Is this part of main or a separate function?
- Python has Lambda expressions. If you created Lambda but never used it, have you actually covered that code?
- Begin with the basic control flow, add complex features if we have time.
- We can support a single file code, and don’t need to worry about dependencies or ASTs more complex than a single file.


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
