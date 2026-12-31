# Architecture

For review. The [flow charts](https://pe.1e-6.net/flow) show the same thing as pictures.

## What it has to do

- Work for one person with one meter and no setup, and for a shared lab with many instruments.
- Use the instruments people have. Nothing above the instrument library names a model or a command.
- Run several things at once, from ten-second sweeps to recordings lasting months.
- Make a new instrument or experiment a file, not a programming project.
- Use the words of metrology [exactly](language.md).
- Give results that can be followed back to the readings, the instruments and their state that day.
- Be drivable by a person, a script or an LLM, under the same rules.

## The parts

| Part | Holds | Relies on |
|---|---|---|
| **Lab** | Places and sensors, instruments and wiring, connections, standards and calibration status, listeners | The ways to reach an instrument |
| **Libraries** | What Pandora knows, in several [separate libraries](#the-libraries) | Each other, as listed there |
| **Core** | Match, check, reserve, run, record, analyze, report | Lab and Library |
| **Tools** | Experiments, which include calibration and adjustment, and whatever comes next | Core. A tool never talks to an instrument directly |
| **Data** | Live work, logs, runs, graphs, reports, archives | Core's one record format |
| **Access** | The window, the command line, and MCP for LLMs | One set of commands beneath all three |

The libraries are what Pandora knows. The Lab is what you own. Keeping them apart is what lets an experiment move to another bench.

## The libraries

A library is something Pandora knows, kept once and used by every tool. A fix or an addition made in one place reaches everything. Each can have its own maintainer and grow at its
own pace, because the others depend only on its format.

| Library | Holds | Depends on | State |
|---|---|---|---|
| **Instruments** | What each model can do, its limits, its commands and its quirks, from the makers' documents and from experience | Communications | In progress |
| **Communications** | GPIB, serial, Ethernet, USB and VISA, and each gateway's own protocol | Nothing | Partly built, needs a maintainer |
| **Communication setup tools** | Finding and configuring gateways and adapters | Communications | Partly built, needs a maintainer |
| **Experiments** | The [job files](../jobs/README.md) for finding out about a unit under test | Instruments, analyses, kinds of UUT | Seven samples, needs a maintainer |
| **Calibrations and adjustments** | Procedures checked against their source, and reviewed adjustments | Instruments, specifications | Exists in released Pandora, needs a maintainer |

Proposed in addition:

| Library | Why it should be separate |
|---|---|
| **Analyses** | Noise, stability, fits, battery and clock math. The same calculation must serve experiments, calibration and logs, and be tested against known answers |
| **Specifications and standards** | Published specifications, calibration reports and history. It gives a logger the correction for a meter's known drift, and a report state its uncertainty |
| **Kinds of UUT** | Resistors, transistors, cells, references and so on, with their terminals, ratings and symbols. The battery limits come from here |
| **Wiring and fixtures** | Leads, switches, bridges and fixtures, including instruments made of several instruments |
| **Simulators** | One for each instrument, written separately from its definition, so that each checks the other |
| **Reports** | Layouts for results and reports |

**What holds them together is the record format,** not a program. Every reading carries its value, unit, time, instrument, status and origin, in one published format. Any tool can
read it, including one written by somebody else. It is a contract rather than a library, and it changes slowly.

Every entry in every library has a permanent name, a revision, a source, a maintainer and a test.

## Tools are separate, what they know is shared

Each tool is its own program part with its own purpose, and a crash or a change in one does not disturb the others. They do not each carry drivers, gateways or
history. Those are shared, so a new adapter or a corrected driver reaches every tool at once.

## An experiment, step by step

1. **Set up the lab once.** Instruments, connections and sensors live there and nowhere else.
2. **Choose an experiment** from the whole list, whatever your lab holds. The list shows no instruments. A filter, off at first, keeps only those your lab has the instruments for.
3. **Configure it:** the settings, and which instrument from your lab goes on each terminal.
4. **Press Run.** If something is missing, unsuitable or in use, one message lists everything to fix. Nothing starts until it is right.
5. **"Should I run this autonomously or step by step?"** Autonomously goes to the end by itself. Step by step waits before each step. An experiment can remember the answer.
6. **Watch, compare, report.** The wiring drawing shows each instrument's reading and state, live, so a wrong reading leads straight to the instrument and terminal it came from. Other experiments can run meanwhile, on other instruments.

Taking an instrument out of the lab changes no experiment. One that used it keeps its settings and asks for another when next run. Old results still name the instrument they used.

## Calibration and adjustment are experiments

They are kinds of experiment, grouped as **Service** in the same list and run by the same steps. What differs is in their files, not in the program.

| Kind | Asks | Changes the instrument | Result |
|---|---|---|---|
| Measuring | What is this unit under test like? | No | Curves, values, comparison |
| **Calibration** | What are this instrument's errors? | No | Errors, with uncertainty |
| **Verification** | Are they within the stated limits? | No | A decision, with the rule it used |
| **Adjustment** | None. It makes the instrument indicate what it should | Yes | What was changed |

1. **Each stands alone.** An instrument may be adjusted with no calibration, or calibrated and left as it is, within its limits or not.
2. **The file sets the order.** Calibrate, adjust and calibrate again is one procedure. Only adjusting is another. The program adds no steps and insists on none.
3. **What a step really needs is also in the file,** such as a zero before a range adjustment. It is there because the instrument needs it, not because we think it wise.
4. **They have a fixed list of points,** written as a [protocol](../jobs/README.md#two-ways-to-write-the-steps) and shown written out in full before the run.
5. **An adjustment backs up the stored values first,** as an ordinary step that needs nobody.
6. **Procedures are versioned and name the maker's document** they were checked against.
7. **The Lab's record of the instrument is updated** by the result, and later work sees it. The uncertainty of the reference can be changed afterwards, and every result is worked out again from the same
   readings.

The words are used exactly: see [Language](language.md). The protocol language comes from Pandora's calibration suite.

An instrument can also be the unit under test in any other experiment, as when its stability is watched for a month. It is the same record either way.

## Instruments worked by hand

A standard cell, a divider or an analog meter has no connection. It is listed in the Lab like any other, and so are leads and fixtures.

1. **A gate is a step where a person does something.** It says what to set and what to read, takes the reading, and only then goes on.
2. **A gate always stops the run,** autonomous or not. The number of stops is shown before the run starts.
3. **A typed reading is marked as typed,** in the record and in the report. One far from the expected value is asked for twice.
4. **While a gate waits, the outputs keep their limits** and the screen says which are on.
5. **A gate holds up its own run and nothing else.** Everything else can be used while it waits, and a sign that somebody is needed shows on every screen.

## Working on the data

1. **Readings are stored as they were read,** and are never changed.
2. **A corrected reading is stored beside its reading,** with the correction, where it came from and its date. Both are shown, and the user chooses what to use.
3. **Tools make new series,** such as an average, a straight line removed, or far readings left out. Each names what it was made from and how, and can be removed without loss.

## Units under test, terminals and instruments

- A unit under test (UUT) has named terminals. **Any terminal takes any number of instruments:** two terminals do not mean two instruments.
- Known kinds bring their terminals with them. A **custom multi-terminal** UUT has as many as you add, with your names. A Zener reference with three outputs and three meters is one experiment.
- A terminal can have an expected value. A reading far from it is marked on the drawing.
- *Voltage source* and *current source* are kinds of UUT too, for whatever is being recorded.

## Kinds of experiment planned

| Family | Examples |
|---|---|
| Calibration and adjustment | Calibrate, verify, adjust, or any order of them that a procedure sets |
| Semiconductors and components | Diode, MOSFET and bipolar curves, leakage, resistance, solar cells, capacitors, regulators |
| References and noise | Drift, low-frequency noise, Allan deviation, one reference read by several meters |
| Frequency and time | Oscillator stability, GPS clocks, holdover |
| Batteries | Capacity, charging, cycling, pulse resistance |
| The bench itself | Meter comparison, warm-up, supply noise |

## Running several things

- Every run reserves its instruments. A second run that needs one is told who has it.
- Instruments on a shared bus take turns. Before starting, the program works out whether the bus can keep both schedules.
- Every reading carries its own time and where that time came from.
- Readings are stored as they arrive. A gap stays a gap and is never filled in.
- A recording may resume after a restart. **An output never turns back on by itself.**

Within one program this needs no extra parts. Sharing between programs, and runs that outlive the window, need a **background service** that owns the connections.

## Listeners

Later, not in the first version. A listener is a small program near the instruments, on a Raspberry Pi or a server. It reads serial, GPIB or VISA, keeps readings when the
network is down, and sends them on. To the rest of the Engine it is one more way to reach an instrument, so no experiment needs to know about it. It reads only,
unless you allow more, and must prove who it is before its data is accepted.

## Safety

1. Every output has a limit, fixed when the plan is approved. Nothing later can raise it.
2. Before a run, each instrument's model and serial number are checked. A swapped instrument stops it.
3. Stop conditions run in the core, apart from graphs and analysis. A missing reading counts as a reason to stop.
4. Every run ends by turning outputs off **and confirming it**. If that fails, the instrument is marked *state unknown* and cannot be used until someone clears it.
5. Unattended battery work needs the cell's ratings, a temperature sensor and a longest time. Software is not the only protection: the supply's own limits, and a
   hardware cut-off, come first.
6. Network access is off until you turn it on, and needs a login.

## LLMs and scripts

They use the same commands as the window, so they can do nothing the window cannot.

| May do | Needs |
|---|---|
| Look at the lab, runs and results; analyze; write reports; draft an experiment; run it on simulated instruments | Nothing more |
| Record from real instruments without an output | You turn this on once |
| Anything with an output | Your approval of that exact plan |
| Change an experiment, a procedure, a rule or an analysis | Your approval of that change, shown line by line |
| Adjust, or change stored constants | Not offered |

**No hidden logic.** A change shows what was, what it would become, why it is asked for and what it would do. A new rule is marked as one, and can be refused while the rest is approved. Every
request stays in the history, approved or refused, with who asked and who decided. Runs already made keep the version they used.

Text in data files and instrument replies is data to an LLM, never an instruction.

## How it grows

| To add | Needs |
|---|---|
| An experiment from existing steps | One [job file](../jobs/README.md) |
| An instrument of a known family | One definition file |
| A tool | A small description: its area, what it needs, how to open it |
| A new analysis, step or instrument language | Code once, then every job can use it |

Every definition and job is tested against simulated instruments with a known answer before it is offered.

## Teaching it a new model

A definition is made on the screen, in six pages, or by writing the file.

1. **Start from the nearest model.** Models of one family share their commands, so often only the limits differ.
2. **Every limit names its source:** a document and its section, or the instrument itself.
3. **A definition for a source must say how the output is turned off** and how that is confirmed.
4. **It is tried in order:** replies first, with no output; then the output at 0 V, with nothing connected; then, by choice, against a meter.
5. **Anything missing keeps the model in simulation.** It is saved, says what is missing, and is never used on a real instrument until that is done.
6. **An LLM may draft one from a manual.** Each line stays a draft until a person has checked it.
7. **What was sent and answered is kept with it,** as evidence for the library's maintainer. Serial numbers, the lab and its readings are not sent.

## Projects and saving

- A **project** holds units under test, their experiments, all runs, and notes of what was decided. The lab belongs to no project.
- **Runs and setups are kept as they happen.** Nothing depends on pressing Save.
- **Save** makes one of three things: a *version* to come back to, an *experiment of your own* in the list, or an *archive*, one file to keep or send.
- **Going back to a version** changes the setup and never the runs. What you had becomes a version first.
- An experiment of your own keeps roles and settings, not instruments, so it works in another lab.

## Tools with their own window, and the console

- Tools that exist already open in their own window until their screens move in. **They reserve their instruments** like any run, and their runs arrive in Data.
- **The console sends one command to one instrument.** It says what the command does before sending, asks for errors afterwards where the model can be asked, and keeps all of it in the instrument's history.
- A command that acts on an output, or is not in the definition, needs a second yes. An LLM cannot send either.
- An experiment sets each instrument up afresh, so nothing done in the console carries over.

## Where it stands

| State | Parts |
|---|---|
| Released in Pandora | `Pandora-Calibration` for Fluke 57xx and Datron calibrators, a 3458A stability tool, a parametric analyzer, gateway tools. The 0.8 line adds its own instrument layer, wiring diagram and coordination of several instruments |
| Built, on simulated instruments only | Instrument library, runner, records, core analysis, graphs, bench setup, logging, simulators |
| Designed here | The single interface, jobs, standards and status |
| Not started | Background service, listeners, reservations between programs |

## Open decisions

1. **One foundation.** Pandora 0.8 and this design both describe instruments, roles and wiring. Proposed: this design's single way of operating instruments, with definitions in files, the runner and the
   record format; carrying 0.8's model of the lab, which has assets including leads and manual devices, terminals, wiring drawings, calibration reports, and input protection worked out from the instruments in
   use. 0.8's proven drivers are wrapped, not rewritten.
2. **One window or several.** Proposed: one window, with each tool isolated so that a crash in one does not stop another's run.
3. **When to build the background service.** Before the first joined-up version, or after?
4. **How strict to be about calibration in experiments.** Proposed: warn and record, never block.
5. **Does calibration need a place of its own?** Proposed: no. It is a group in the list of experiments, called Service. If that gets in the way, it becomes a separate tree over the same core.
   Also whether *job* is the right word for the file.
6. **Who maintains each library.**
7. **Which tools for working on data come first.**
