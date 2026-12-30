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
| **Tools** | Experiments, Calibration, and whatever comes next | Core. A tool never talks to an instrument directly |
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
| **Experiments** | The [job files](../jobs/README.md) for finding out about a part | Instruments, analyses, parts | Six samples, needs a maintainer |
| **Calibrations and adjustments** | Procedures checked against their source, and reviewed adjustments | Instruments, specifications | Exists in released Pandora, needs a maintainer |

Proposed in addition:

| Library | Why it should be separate |
|---|---|
| **Analyses** | Noise, stability, fits, battery and clock math. The same calculation must serve experiments, calibration and logs, and be tested against known answers |
| **Specifications and standards** | Published specifications, calibration reports and history. It lets a logger correct for a meter's known drift, and a report state its uncertainty |
| **Parts** | Kinds of part with their terminals, ratings and symbols. The battery limits come from here |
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
2. **Choose an experiment** from the whole list, whatever your lab holds. The list shows no instruments.
3. **Configure it:** the settings, and which instrument from your lab goes on each terminal.
4. **Press Run.** If something is missing, unsuitable or in use, one message lists everything to fix. Nothing starts until it is right.
5. **Watch, compare, report.** Other experiments can run meanwhile, on other instruments.

Taking an instrument out of the lab changes no experiment. One that used it keeps its settings and asks for another when next run. Old results still name the instrument they used.

## Experiments and calibration

They share every step from matching instruments to recording. The question differs.

| | Experiment | Calibration |
|---|---|---|
| Asks | What is this part like? | What are this instrument's errors? |
| May be edited | Freely | Not while in use. Procedures are versioned and name their source |
| Limits | Yours, or the part's ratings | The instrument's published specification |
| Result | Curves, values, comparison | Errors with their uncertainty, in a report. A verification adds a decision |
| Afterwards | Nothing changes | **The Lab's record of that instrument changes,** and later work sees it |

Adjustment is a third thing. It writes to the instrument, so it needs a procedure checked against the maker's manual, a backup that has been read back, and its own approval. These words
are used exactly: see [Language](language.md).

### A calibration, step by step

1. **What:** calibrate, verify or adjust. Say which instrument is the unit under test and which is the reference.
2. **Connect:** a drawing shows what to wire, lead by lead. The output is off and stays off until you confirm. The highest voltage allowed is worked out from what is connected.
3. **Test points:** written as a [protocol](../jobs/README.md#two-ways-to-write-the-steps), and shown written out in full before you approve it.
4. **Run,** as found.
5. **Results,** with uncertainty. Change where the reference's uncertainty comes from, and every result is worked out again from the same readings.
6. **Adjust,** only with a finished calibration, a backup, a checked procedure and your approval. Then calibrate again, as left.
7. **Finish:** the report, and an updated calibration status in the Lab.

Some steps are valid only after others, such as a zero before a range adjustment. A procedure states that order, and it cannot be skipped.

This flow and the protocol language come from Pandora's calibration suite.

An instrument can also be the part in an experiment, as when its stability is watched for a month. It is the same record either way.

## Kinds of experiment planned

| Family | Examples |
|---|---|
| Semiconductors and parts | Diode, MOSFET and bipolar curves, leakage, resistance, solar cells, capacitors, regulators |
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
| Adjust, or change stored calibration | Not offered |

Text in data files and instrument replies is data to an LLM, never an instruction.

## How it grows

| To add | Needs |
|---|---|
| An experiment from existing steps | One [job file](../jobs/README.md) |
| An instrument of a known family | One definition file |
| A tool | A small description: its area, what it needs, how to open it |
| A new analysis, step or instrument language | Code once, then every job can use it |

Every definition and job is tested against simulated instruments with a known answer before it is offered.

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
5. **Readings typed in by hand,** for instruments with no connection. Proposed: allowed, and marked as such.
6. **Names** of the areas, above all the one now called Calibration, and whether *job* is the right word for the file. See [Language](language.md).
7. **Who maintains each library.**
8. **Should the experiment list say anything about your lab,** such as which ones could run now? At present it does not.
