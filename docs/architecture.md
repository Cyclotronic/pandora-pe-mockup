# Architecture

For review. The [flow charts](https://cyclotronic.github.io/pandora-pe-mockup/flow.html) show the same thing as pictures.

## What it has to do

- Work for one person with one meter and no setup, and for a shared lab with many instruments.
- Use the instruments people have. Nothing above the instrument library names a model or a command.
- Run several things at once, from ten-second sweeps to recordings lasting months.
- Make a new instrument or experiment a file, not a programming project.
- Give results that can be traced to the readings, the instruments and their state that day.
- Be drivable by a person, a script or an LLM, under the same rules.

## The parts

| Part | Holds | Relies on |
|---|---|---|
| **Lab** | Places and sensors, instruments and wiring, connections, standards and calibration status, listeners | The ways to reach an instrument |
| **Library** | What Pandora knows: instrument definitions, experiments, calibration procedures, analyses, report layouts | Nothing |
| **Core** | Match, check, reserve, run, record, analyze, report | Lab and Library |
| **Tools** | Experiments, Calibration, and whatever comes next | Core. A tool never talks to an instrument directly |
| **Data** | Live work, logs, runs, graphs, reports, archives | Core's one record format |
| **Access** | The window, the command line, and MCP for LLMs | One set of commands beneath all three |

The Library is what Pandora knows. The Lab is what you own. Keeping them apart is what lets an experiment move to another bench.

## Experiments and calibration

They share every step from matching instruments to recording. The question differs.

| | Experiment | Calibration |
|---|---|---|
| Asks | What is this part like? | Is this instrument right? |
| May be edited | Freely | Not while in use. Procedures are versioned and name their source |
| Limits | Yours, or the part's ratings | The instrument's published accuracy |
| Result | Curves, values, comparison | A verdict with uncertainty, and a certificate |
| Afterwards | Nothing changes | **The Lab's record of that instrument changes,** and later work sees it |

Adjustment is a third thing. It writes to the instrument, so it needs a procedure traced to the maker's manual, a verified backup, and its own approval.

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
| Released in Pandora | Fluke 57xx, Datron and 3458A calibration tools, a parametric analyzer, gateway tools |
| Built, on simulated instruments only | Instrument library, runner, records, core analysis, graphs, bench setup, logging, simulators |
| Designed here | The single interface, jobs, standards and status |
| Not started | Background service, listeners, reservations between programs |

## Open decisions

1. **One window or several.** Proposed: one window, with each tool isolated so that a crash in one does not stop another's run.
2. **When to build the background service.** Before the first joined-up version, or after?
3. **How strict to be about calibration in experiments.** Proposed: warn and record, never block.
4. **Readings typed in by hand,** for instruments with no connection. Proposed: allowed, and marked as such.
5. **Names** of the areas, and whether *job* is the right word for the file.
