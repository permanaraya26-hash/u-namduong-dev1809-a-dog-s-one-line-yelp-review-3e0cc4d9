# A Dog's One-Line Yelp Review

[![make.fun](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![Rank](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/permanaraya26-hash/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
[![Reward](https://make.fun/badge/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/permanaraya26-hash/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)

Entry for the [A Dog's One-Line Yelp Review](https://make.fun/bounty/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
bounty on [make.fun](https://make.fun/) — one short, funny Yelp review written by a dog
about bath time, no more than 200 characters, judged pairwise by an AI comedy judge.

## The review

> ★★★★☆ The bath: warm water, free belly rubs, zero squirrels — but they washed off my best smells and now I smell like lavender and lies. One star docked for identity theft.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only) writes the review to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), validates it is 1–200 characters
and not only whitespace, and verifies the written bytes match by reading them back.

## Referral

make.fun referral code: `chc3ae2t`

## License

MIT — see [LICENSE](LICENSE).
