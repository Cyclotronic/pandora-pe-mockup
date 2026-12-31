# Jobs: how an experiment or a calibration is defined

**Design for review.** The seven samples and `check.py` test the idea on paper. They are not product code.

A **job** is one file. It says what is asked, what unit under test (UUT) it is about, what kinds of instrument it needs, the steps, when to stop, and what answer comes out. It
never names an instrument model or a command. The engine turns a job, a UUT and a bench into the frozen plan that it already knows how to run.

```text
job + UUT + settings + bench  ->  match  ->  check  ->  frozen plan  ->  run  ->  record  ->  results
```

## The seven samples

Chosen to be as unlike each other as possible.

| Sample | Tests |
|---|---|
| [`mosfet-output`](samples/mosfet-output.toml) | Two sources, nested sweep, seconds long |
| [`reference-watch`](samples/reference-watch.toml) | No output, 1 to 4 meters in one role, two reading rates, no fixed end, resumes after a restart |
| [`clock-against-gps`](samples/clock-against-gps.toml) | Time instead of volts, an instrument that provides rather than measures |
| [`battery-cycle`](samples/battery-cycle.toml) | Repeats, steps that end on a condition, safety stops, ratings from the UUT, unattended |
| [`regulator-load`](samples/regulator-load.toml) | An output left on while something else sweeps |
| [`supply-verification`](samples/supply-verification.toml) | A verification: the UUT is itself an instrument, limits come from its definition |
| [`reference-by-hand`](samples/reference-by-hand.toml) | Instruments with no connection: gates that say what to do and take a typed reading |

One format holds all seven. `python3 check.py` confirms that they are consistent, catches eleven deliberate mistakes, and says what a sample bench could run.

## What a job contains

| Section | Says |
|---|---|
| Top | `kind` (`experiment`, `calibration`, `verification`, `adjustment`), name, revision, and the **question** in plain words |
| `uut` | What kind of thing, its terminals, and which ratings must be known before starting |
| `settings` | What the operator may change, with units and hard ends. An end may come from the UUT's rating |
| `roles` | What is needed: capability, functions, terminals, limit, resolution, how many, whether calibrated |
| `guards` | Watched all through the run. Any one stops it. **A reading that goes missing counts as a stop** |
| `steps` | Ten kinds, below |
| `graphs`, `results` | What to show and work out. `live` results update during the run |
| `simulated` | A simulated UUT and the known answer. **A job without one is not offered** |

| Step | Does | Engine today |
|---|---|---|
| `sweep` | Moves one source through levels, optionally inside a second | Yes |
| `wait` | Waits, and can go on reading | Waiting only |
| `read` | Reads roles at their own rates, by count or until something happens | One rate, fixed count |
| `set` | Puts an output at a level and leaves it on until the run ends | No |
| `hold` | Puts an output at a level until a condition, then turns it off. Must have a longest time | No |
| `ask` | Waits for the operator's answer | Shows a note, does not wait |
| `gate` | Says what to do by hand, takes the readings that are typed, and asks twice about one that is far off | No |
| `repeat` | Does its steps again. One deep only | No |
| `check` | Compares the subject with a reference at points, against limits | No, but the acceptance math exists |
| `adjust` | Runs one reviewed adjustment in driver code | No, by design |

## Two ways to write the steps

Pandora's calibration suite already has a protocol language. It is better than a job file for tables of test points, where each point has its own range, samples and settling time.

| Written in | Best at |
|---|---|
| **Protocol** (`.pps`) | Test points, with loops, macros and operator gates |
| **Job file** | What surrounds them: roles, the source of the procedure, stop rules, waiting for conditions, long recordings, results |

```text
@spell
version = 2.0
name = "Voltage, 20 V range"

STEP func=GATE gate="Connect HI and LO. Leave SENSE open."
@for v in 0, 2, 10, 20, -20
STEP func=DCV src=dut meas=ref value=${v} unit=V samples=10 reject=2 soak_s=4
@endfor
```

**Both become the same frozen plan.** A calibration or an adjustment is an experiment whose steps are a protocol, and any other experiment may use one too. Loops and macros are written out into single points first, so what you
approve is exactly what runs.

The sample above is a proposal, not today's syntax. Version 1 has the loops, macros and gates, and names particular meters. Version 2 names individual instruments. Naming **roles** lets one protocol work in
any lab.

## What writing them showed

1. **Matching by function is not enough.** The first version offered a 1 A source where 2 A was needed, and a bench supply for a gate needing microamps. A role must state
   size and resolution, and the reason for refusing an instrument must be shown.
2. **An electronic load is not a source with a minus sign.** Off means something different, and it cannot make a cell safe by itself. It needs its own capability, `sink`.
3. **Something that provides a signal,** such as a GPS clock, is neither measured nor sourced under a limit. It needs `provide-time`.
4. **The UUT needs ratings, not just a name.** Battery limits belong to the cell. The job refuses to start until they are filled in.
5. **The order belongs to the file.** One procedure may calibrate, adjust and calibrate again. Another may only adjust. The program neither adds a step nor insists on one. If a step depends on
   an earlier result, the file says so, and both ways are written out before the run. *This replaces an earlier rule that files must not branch, and the samples do not show it yet.*
6. **A calibration never types in its limits.** They come from the instrument's definition, so one verification serves every supply Pandora knows. A procedure with
   `checked_against_source = false` can be tried in simulation but cannot run on a real instrument.
7. **Resuming after a restart is only for jobs with no output.** Anything that was driving a UUT stays off and says so.
8. **How to run is not in the file.** The operator is asked: autonomously, or step by step? The same file does both.
9. **"Between which terminals" makes the wiring drawing.** The picture in Configure can be drawn from the job, and two roles on the same terminals can be checked. A terminal takes any number of instruments.
10. **Work done by hand is a step in the file,** a gate. It says what to set and what to read, and nothing runs past it until a person has done it.
    In the file a role says `by_hand = true` if it may be filled that way. If the instrument chosen for it has a connection after all, the gate does the setting and the reading itself, and stops only for what is
    left, such as moving a lead.
11. **Nothing is hidden.** A rule that leaves out, corrects or replaces a reading is written in the file and named in the result. A change asked for by an LLM is shown and approved first.

## Making a new one

| To add | Needs |
|---|---|
| An experiment from existing steps and analyses | One file, or *Save as mine* from an existing one |
| An instrument of a known family | One definition file |
| An analysis, a new kind of step, an odd instrument | Code, once, then every job can use it |

## Relationships

Everything has a permanent id and a revision. Links are stored once, in one direction; the reverse is worked out.

```text
Definition <- Instrument -> Connection -> (this computer, gateway, listener)
                  |  \-> Status history (verified, adjusted, repaired, moved)
Place -> Sensors  |
                  v
Job (revision) -> Run <- UUT -> UUT history (powered on, damaged, rating changed)
                   |
                   v
       Readings -> Results (analysis, revision, settings) -> Report -> Status history
Case or Project -> its Jobs and Runs, in order, with decisions and who made them
```

| Question | Answered by following |
|---|---|
| What can I run now, and what is missing? | Jobs to roles to instruments |
| Which results relied on this meter before it was adjusted? | Status history to runs to results |
| This definition was wrong. What is affected? | Definition revision to runs. Results are marked, never silently changed |
| Can I believe this number? | Result to readings, instrument status, conditions at the time |
| What has happened to this UUT? | Its runs and its history together |

**An instrument can be a UUT.** Watching a meter's stability uses the same instrument record, so its runs, calibrations and repairs are one history.

## What is kept with each run

The engine's run file already holds the instruments with serial and definition checksum, the bench revision, every reading with origin, flags and time, and how each
output ended. Add:

- the job, with its revision and full text, and the settings used
- the UUT, with its ratings and history up to that moment
- each instrument's calibration status at the start
- conditions through the run, as readings
- the case or project, and the run it was repeated from
- who or what started it (person, script, LLM) and who approved any output

**Files are the record.** The search index can be thrown away and rebuilt. Raw readings are never changed; a new analysis is a new result.

## Effect on the engine

- Plan schema 2: conditions, repeats, reading rates, `set`, `hold`, answers, guards. Schema 1 plans still open.
- Guards belong in the runner, not in the job's analysis, so that they work whatever else is slow.
- New capabilities `sink` and `provide-time`; new quantities time interval, charge, energy, impedance and phase.
- The matcher checks size, resolution and calibration, and gives reasons.
- The eight analyzer test files convert to jobs. Nothing in them is lost.

## Not covered yet

Two real cases that this format cannot express. Both should be added as samples.

- **An instrument that works only while it is being polled,** such as some resistance bridges. The driver has to keep a steady conversation going for the whole run and pass on readings when
  they come, instead of asking and waiting for an answer.
- **An instrument made of several.** A relay and divider box becomes a bridge only together with a detector and a source, with the math in software. It should be offered to an experiment as one
  instrument that reserves all three.

## Open questions

1. Is **job** the right word? "Experiment" and "Calibration" are what the screens say; "job" is only for the file.
2. How strict to be about calibration in experiments: proposed to warn and record, never to block.
