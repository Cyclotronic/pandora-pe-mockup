# Pandora Engine: design and interface mock-up

A design for review. **Pandora Engine** will be one program for a measurement lab: set up the lab once, then run experiments on it, from quick curves to
calibration, adjustment and long recordings, with whatever instruments you have. It grows out of [Pandora](https://github.com/Cyclotronic/Pandora).

**There is no working instrument control here.** All readings, instruments and dates in the mock-ups are made up, and nothing connects to anything.

| Look at | What it is |
|---|---|
| **[Interface mock-up](https://pe.1e-6.net/interface)** | Click through the whole program |
| **[Flow charts](https://pe.1e-6.net/flow)** | What it is made of, and how work moves through it |
| **[Architecture](docs/architecture.md)** | The parts, the rules between them, and the open decisions |
| **[Language](docs/language.md)** | What each word means here. Calibration is not adjustment |
| **[Jobs](jobs/README.md)** | How an experiment or calibration is defined, with seven samples |

To view it on your own computer, download the repository and open `index.html`.

## Try this in the mock-up

The sample lab has one source, three meters, one temperature controller, and two instruments worked by hand. *Discuss*, *What changed* lists the latest suggestions, with a button that opens each one.

1. **Experiments**: choose *Resistance against temperature*. It opens in Configure with nothing connected.
2. Press **Run** and read what has to be fixed. Then connect the instruments from your lab, and run it, autonomously or step by step. Watch the readings on the drawing.
3. While it runs, choose another experiment that needs the same source. See what it says.
4. In **Lab**, remove the meter. Go back to the experiment and see what happened to it.
5. In **Results**, tick two runs to compare them.
6. Choose *Several outputs at once*, for a reference with three outputs. Add a terminal, or a second meter on one.
7. Choose *DC voltage verification* and run it. In *Results*, change where the reference's uncertainty comes from and watch one decision change.
8. Choose *DC voltage adjustment*. Take away the calibration before or after, and see the steps and the protocol follow.
9. **Lab**, *Add an instrument*: add a second source, and the MOSFET curves can run.
10. Choose *DC voltage verification* with the Fluke 895A as the reference, and run it autonomously. It stops at each point for a reading.
11. **Access**, *Requests*: an LLM asks to change an experiment. Read what it would do, decide, and look in *History*.
12. **Libraries**, *Teach it a new one*: teach Pandora a model it does not know. One limit has no source. See what happens if you leave it so.
13. **Home**, *Tools*: open *Pandora-Calibration*, then look at the Fluke 8508A in the Lab. Then try the *Console*.
14. **Experiments**, *Save* and *Projects*: keep a version, make an experiment of your own, and open another project.

## Reviewing

**Two discussions are open:** [language](https://github.com/Cyclotronic/pandora-pe-mockup/issues/1) and [questions about the design](https://github.com/Cyclotronic/pandora-pe-mockup/issues/2). The mock-up asks the
questions too, at the foot of each area and under *Discuss*, with a box for private comments that needs no account. For anything else, open an [issue](https://github.com/Cyclotronic/pandora-pe-mockup/issues). The most useful things to hear:

- What would you do first in this program, and could you find it?
- Would you maintain one of the [libraries](docs/architecture.md#the-libraries)?
- Which experiment or instrument would not fit the [job format](jobs/README.md)?
- Where could it damage a unit under test, an instrument or a person?
- Your view on the [open decisions](docs/architecture.md#open-decisions).

## What happens next

1. Review the architecture and agree the interface here.
2. Bring in the tools that Pandora already has, area by area.
3. Build what is missing.

## Changing the mock-up

Edit `interface-source.html` or `experiments.html`, then run `python3 build.py`, which writes `interface.html`. `python3 jobs/check.py` checks the sample jobs and needs
Python 3.11 or later.

MIT licence, © 2026 Cyclotron.
