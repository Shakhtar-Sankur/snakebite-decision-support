# Snakebite decision support (research prototype)

> **NOT FOR CLINICAL USE.** This is a research prototype. It has not been clinically validated and must not be used to
> diagnose or treat anyone. Snakebite is an emergency: go to the nearest hospital with antivenom.

India has the world's highest snakebite death toll. The snake is usually not seen or identified, yet the type of snake
changes what doctors watch for (breathing failure with kraits and cobras, kidney failure with Russell's viper), and India's
only antivenom does not work against the hump-nosed pit viper.

This engine estimates **which snake is likely** from what is actually observed: region, circumstances, local swelling,
the 20-minute whole-blood clotting test, drooping eyelids or paralysis, bleeding, kidney injury and blisters. It also accounts for
**time since the bite**, because a sign that has not appeared yet is weak evidence early on and strong evidence later.

- **Probabilities:** Bayesian region prior × likelihood of each finding, from published series with the snake
  identified (sources listed in `engine/evidence.json`: Ariaratnam 2008/2009, Kularatne 2009/2011/2014, Silva 2016,
  Faiz 2017, Pal 2022 VENOMS, Sri Lanka 2026, and others). Findings are correlated, so each counts as 0.6 of an independent finding.
- **Advice:** not from the model. It is the fixed rule set of India's Standard Treatment Guidelines and the WHO SEARO
  guidelines (2016), applied only to the findings actually observed. Every decision rests with the treating doctor.

## Held-out check
`python3 engine/cases.py` scores 12 published case reports with the snake identified; none were used to set the numbers.
**The true snake was the first choice in 5 of 12 and in the top two in 11 of 12.** This is far too small and too
selective to show clinical value; a prospective study with identified snakes would be needed.

## Files
`engine/engine.py` (model and rules), `engine/evidence.json` (numbers and sources), `engine/cases.py` (held-out check),
`app/engine.js` (JavaScript port), `app/check.js` (checks that the JS and Python ports agree), `tools/bioc.py` (reads tables from PubMed Central BioC files).

## Licence
MIT (code). Literature is cited, not redistributed.
