# Worked example: e-mail to club members, the last days of early registration for the Bach trauma course

Written with the skill as its end-to-end test. Not sent; nobody asked for this e-mail.

## The current draft (16/11/2026), modelled on the club's own e-mails

- Brief: a reminder for Thursday 26.11, before early registration closes on Monday 30.11. Facts from the course page
  and from the club's own e-mail of 13.11 on the same course (`facts.md`).
- Model: the club's e-mails, not the site. Closest: the deadline e-mail for the digestive-system specialization
  (`corpus/email/..._280.md`, "מחרתיים נסגרים...") and the Bach follow-up of 13.11 (`..._296.md`).
- Gate: `check_voice.py --type email` PASS (compared with 190 e-mails).
- Blind test among real e-mails (`jury.py make --type email`), two rounds, both PASS:
  - Round 1 (`jury-round1/`, the draft it saw is in that folder): the reader picked the draft at 0.55, under the 0.6
    line. Fixed what it quoted: a "because ... therefore" paragraph where the e-mails list and push, a link line that
    echoed a real one, and a tidy three-bullet block.
  - Round 2 (`jury-round2/`, new seed): picked at 0.55 again (PASS). Its tells: no "לחצו כאן" on any button, every fact
    behind an emoji label, no exclamation marks. Checked against the 190 e-mails: "לחצו כאן" is in 154 of them, so the
    main button now says it (the only change after round 2, not judged again), and `check_voice.py` warns on an e-mail
    without it. Its other tell, ₪ against ש"ח, is not a rule: 13 e-mails write ₪ and 15 write ש"ח.
  - Both rounds used `--like email/27,email/28,email/29`, which also matched two e-mails from August 2025 (ids 28, 29).
    `jury.py --since 2026-09-01` keeps the real excerpts to the same period.

## The first draft (15/11/2026), modelled on the site: `rejected-v1-modelled-on-site/`

Written before the club's e-mails were in the corpus. It passed the gate and two blind rounds, but only against site
pages. Measured against the e-mails it fails their shape: sentences longer than most of theirs (median 9 words, theirs
4-7), no "לחצו כאן", and the greeting "מטפלות ומטפלים יקרים", which the club used in 2 of 190 e-mails (theirs:
"שלום [שם פרטי]" in about 60).

17/11/2026: the emoji came out (house rule: an older audience, at most 2 emoji in a text and none as bullets). The
draft the two blind rounds saw, with its emoji bullets, is in `before-emoji-rule/`.
