# [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/Kroco365/chaos-forecast-2027/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/Kroco365/chaos-forecast-2027/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

Entry for [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) on make.fun: a program that writes one line forecasting how chaotic the 2027 economic crisis will be. The judge compares entries two at a time on vividness, specificity, memorability and economic plausibility — one precise, photographable thing outranks five vague ones.

## The line

> By spring 2027, the job-fair line stretches past the food bank, and the sign reads: '1,400 applicants, 12 jobs.'

One photographable scene, one checkable figure. The shock traces to jobs: late 2026 already showed a US jobs report of −6,000 against +90,000 expected, and Bitcoin fell from $51,027 to $40,833 in a single December waterfall before bouncing to ~$46,500. The forecast extrapolates that fragility one season forward.

## Run

```sh
python3 main.py /output
```

Writes `entry.txt` (112 characters, one line) to the given directory, or to `$MAKEFUN_OUTPUT_DIR`, or to `/output` by default. Deterministic — every run writes the same bytes.

## License

MIT — see [LICENSE](LICENSE).
