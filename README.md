# Pandora Engine: design and interface mock-up

A design for review. **Pandora Engine** will be one program for a measurement lab: set up the lab once, then run experiments, calibrations and long recordings on
it, with whatever instruments you have. It grows out of [Pandora](https://github.com/Cyclotronic/Pandora).

**There is no working instrument control here.** All readings, instruments and dates in the mock-ups are made up, and nothing connects to anything.

| Look at | What it is |
|---|---|
| **[Interface mock-up](https://cyclotronic.github.io/pandora-pe-mockup/interface.html)** | Click through the whole program |
| **[Flow charts](https://cyclotronic.github.io/pandora-pe-mockup/flow.html)** | What it is made of, and how work moves through it |
| **[Architecture](docs/architecture.md)** | The parts, the rules between them, and the open decisions |
| **[Jobs](jobs/README.md)** | How an experiment or calibration is defined, with six samples |

To view it on your own computer, download the repository and open `index.html`.

## Try this in the mock-up

1. **Home**, then **Lab**: click an instrument to see what it can do, what it depends on and what uses it.
2. **Experiments**: choose one. The instruments it needs light up. Change a setting and run it.
3. While it runs, open another part's test and run that too. Afterwards tick two runs to compare them.
4. **Calibration**, *Work in progress*: see why adjustment is locked.
5. **Access**: a script or LLM is asking to turn on an output.

## Reviewing

Open an [issue](https://github.com/Cyclotronic/pandora-pe-mockup/issues). The most useful things to hear:

- What would you do first in this program, and could you find it?
- Which experiment or instrument would not fit the [job format](jobs/README.md)?
- Where could it damage a part, an instrument or a person?
- Your view on the [open decisions](docs/architecture.md#open-decisions).

## What happens next

1. Review the architecture and agree the interface here.
2. Bring in the tools that Pandora already has, area by area.
3. Build what is missing.

## Changing the mock-up

Edit `interface-source.html` or `experiments.html`, then run `python3 build.py`, which writes `interface.html`. `python3 jobs/check.py` checks the sample jobs and needs
Python 3.11 or later.

MIT licence, © 2026 Cyclotron.
