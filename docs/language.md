# Language

For review. [Discuss it here](https://github.com/Cyclotronic/pandora-pe-mockup/issues/1).

Metrology needs exact words, because a loose one can cost a good instrument.

**Calibration is not adjustment.** Calibration finds the errors and leaves them alone. Adjustment changes the instrument, and with it every comparison to its past. Someone who asks for one and
gets the other may lose years of history. A button with the wrong word on it is a fault, not a matter of style.

## The rule

1. **One word, one meaning,** on every screen, in every file and in the code.
2. We follow the **International Vocabulary of Metrology** (VIM, third edition, [JCGM 200:2012](https://jcgm.bipm.org/vim/en/)). Where we do not, this page says so and why.
3. If a maker uses a word differently, we show the maker's name for the function and say what it does. Many a "self-calibration" is an adjustment.
4. A word that could mean two things gets a second word: *source compliance*, *limit of error*.

## The words

The meanings are in our own words. The linked definitions are the authority.

| Word | What we mean | Not the same as | VIM |
|---|---|---|---|
| **Calibration** | Finding how an instrument’s indications relate to the values of a standard, with uncertainty. Nothing in the instrument changes | Adjustment, verification | [2.39](https://jcgm.bipm.org/vim/en/2.39.html) |
| **Adjustment** | Changing an instrument so that it indicates what it should. It needs a calibration before, and usually another after | Calibration | [3.11](https://jcgm.bipm.org/vim/en/3.11.html) |
| **Verification** | Showing, with evidence, that something meets stated requirements. The answer is a decision | Calibration, which decides nothing | [2.44](https://jcgm.bipm.org/vim/en/2.44.html) |
| **Error** | Measured value minus reference value. It has a sign | Uncertainty, mistake | [2.16](https://jcgm.bipm.org/vim/en/2.16.html) |
| **Uncertainty** | How widely the value could reasonably be spread. Never negative, and always stated with its coverage | Error | [2.26](https://jcgm.bipm.org/vim/en/2.26.html) |
| **Accuracy** | How close a result is to the true value. A quality, not a number, so no screen gives it one | Specification, uncertainty | [2.13](https://jcgm.bipm.org/vim/en/2.13.html) |
| **Limit of error** | The largest error a specification permits | Tolerance, compliance | [4.26](https://jcgm.bipm.org/vim/en/4.26.html) |
| **Traceability** | A property of a measurement result: an unbroken, documented chain of calibrations to a reference | An instrument or a procedure having a source | [2.41](https://jcgm.bipm.org/vim/en/2.41.html) |
| **Precision** | How closely repeated measurements agree | Accuracy, resolution | [2.15](https://jcgm.bipm.org/vim/en/2.15.html) |
| **Resolution** | The smallest change that shows in the indication | Number of digits, uncertainty | [4.14](https://jcgm.bipm.org/vim/en/4.14.html) |
| **Drift** | Change in an instrument’s indication over time, from the instrument itself | The effect of temperature, or a change in the thing measured | [4.21](https://jcgm.bipm.org/vim/en/4.21.html) |
| **Indication, or reading** | What the instrument gave, before any correction | Measurement result | [4.1](https://jcgm.bipm.org/vim/en/4.1.html) |
| **Measurement result** | The value we attribute to what was measured, with its uncertainty | A single reading | [2.9](https://jcgm.bipm.org/vim/en/2.9.html) |
| **Correction** | Making up for a known systematic effect. The reading itself is kept | Adjustment | [2.53](https://jcgm.bipm.org/vim/en/2.53.html) |

## What this changes in the program

| We had | It now says | Why |
|---|---|---|
| A step called *Calibrate* that decided pass or fail | Three separate choices: *Calibrate*, *Verify*, *Adjust* | A calibration decides nothing |
| "Published accuracy" | "Published specification" | Accuracy is not a number |
| "Traced procedure" | "Checked against its source" | Traceability belongs to a measurement result |
| "Certificate" | "Report" | The program makes a report. A laboratory may issue a certificate |
| "Too close to call" | "Indeterminate" | It is a decision, and needs a name that can be printed |
| "Calibration overdue" | "Past due" | A date has passed. That alone does not make an instrument wrong |
| "What can be trusted" | "Calibration status" | Trust is for the user to decide |

## Views we would like argued with

1. **The area called Calibration holds three different things.** Naming it after one of them repeats the mistake this page is about. *Metrology* is the best name we have.
2. **"Pass" should need the uncertainty as well as the error.** If the uncertainty reaches past the limit, the answer is *indeterminate*. The rule used is printed with the result.
3. **"Limit" is overloaded.** A source has a compliance, an instrument has limits of error, a part has ratings, and a plan has a highest permitted output.
4. **Drift needs care.** Watching a reference with one meter shows a change. It does not say which of the two drifted. The screen should say *change* until there is evidence.
5. **"Reading" is allowed** in place of *indication*, because everyone uses it. It always means the uncorrected value.
6. **Unit under test** for an instrument being calibrated, **part** for something measured in an experiment. *DUT* stays out of the screens, and is accepted in protocols.
7. **Translations** come from the VIM's own translations, not from a dictionary.

Point 5 is where we knowingly depart from the VIM.
