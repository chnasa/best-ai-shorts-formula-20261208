# Variants — Best AI Shorts Formula

16 variants, each 270–280 characters, retention beats total 30s (hook 0–2s + RET beats). One named dimension per variant; no near-duplicates.

Tournament: 4-round Swiss, judge NIM Nemotron (nvidia/nemotron-3.5-super-vl-120b-a12b). GLM (z-ai/glm-5.3-flash via OpenRouter) returned 402 out of credits on the test match, so the fallback judge ran instead — decided before round 1, before any verdict. 32 matches, 0 parse failures. Champion: **v12, 4.0 pts, W4/D0/L0, Buchholz 10.0**.

| ID | Chars | Pts | W | D | L | Buchholz | Dimension |
|----|-------|-----|---|---|---|----------|-----------|
| v01 | 279 | 2.0 | 2 | 0 | 2 | 9.0 | hook alarm-first + caption word-by-word Montserrat 64 |
| v02 | 279 | 2.0 | 2 | 0 | 2 | 7.0 | hook wallet-first (saldo dulu, alarm kedua) |
| v03 | 278 | 1.0 | 1 | 0 | 3 | 5.0 | hook question-first (pertanyaan pembuka) |
| v04 | 279 | 2.0 | 2 | 0 | 2 | 9.0 | caption line-by-line + Anton 72 lower-third |
| v05 | 277 | 1.0 | 1 | 0 | 3 | 9.0 | caption highlight kata kerja aksi (bukan $/jam) |
| v06 | 278 | 3.0 | 3 | 0 | 1 | 9.0 | caption Inter 60 + placement top-center |
| v07 | 278 | 2.0 | 2 | 0 | 2 | 9.0 | beat map 5-beat + re-hook di 20s |
| v08 | 279 | 3.0 | 3 | 0 | 1 | 7.0 | beat map 7-beat + re-hook di 12s |
| v09 | 280 | 1.0 | 1 | 0 | 3 | 10.0 | ending loop-back eksplisit ke alarm besok |
| v10 | 280 | 1.0 | 1 | 0 | 3 | 6.0 | tool chain Descript+PlayHT |
| v11 | 279 | 3.0 | 3 | 0 | 1 | 8.0 | tool chain Premiere+Whisper+manual cut |
| v12 | 280 | 4.0 | 4 | 0 | 0 | 10.0 | angka saldo absurd-spesifik $9.41-> $14.07 |
| v13 | 275 | 3.0 | 3 | 0 | 1 | 10.0 | series carry via pertanyaan berulang |
| v14 | 280 | 2.0 | 2 | 0 | 2 | 8.0 | fail beat bernama 'gas fee ate profit' |
| v15 | 280 | 0.0 | 0 | 0 | 4 | 6.0 | struktur formula-first (aturan umum dulu, example sesudah) |
| v16 | 280 | 2.0 | 2 | 0 | 2 | 6.0 | voice settings eksplisit di tool chain (pause 0.4s) |

## v01 — hook alarm-first + caption word-by-word Montserrat 64

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 bottom,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'it broke',25-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 279 | Tournament: 2.0 pts (W2/D0/L2, Buchholz 9.0)

## v02 — hook wallet-first (saldo dulu, alarm kedua)

> HOOK 0-2s:wallet $12→$18+06:00 alarm;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 bottom,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'it broke',25-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 279 | Tournament: 2.0 pts (W2/D0/L2, Buchholz 7.0)

## v03 — hook question-first (pertanyaan pembuka)

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'Trust AI with your wallet tonight?' CAP word-by-word Montserrat64 low,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'it broke',25-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 278 | Tournament: 1.0 pts (W1/D0/L3, Buchholz 5.0)

## v04 — caption line-by-line + Anton 72 lower-third

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP line-by-line Anton72 lower-third,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'it broke',25-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 279 | Tournament: 2.0 pts (W2/D0/L2, Buchholz 9.0)

## v05 — caption highlight kata kerja aksi (bukan $/jam)

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 low,verbs farmed/won red=action. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow?. TOOLS CapCut+ElevenLabs 1x. NEXT same 06:00 alarm.

Chars: 277 | Tournament: 1.0 pts (W1/D0/L3, Buchholz 9.0)

## v06 — caption Inter 60 + placement top-center

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Inter60 top-center,$/times cyan=eyes up. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'it broke',25-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 278 | Tournament: 3.0 pts (W3/D0/L1, Buchholz 9.0)

## v07 — beat map 5-beat + re-hook di 20s

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 bottom,$/times yellow=money. RET 2-10 02:00,10-18 03:30+05:00,18-24 fail,re-hook20s 'trade broke',24-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 278 | Tournament: 2.0 pts (W2/D0/L2, Buchholz 9.0)

## v08 — beat map 7-beat + re-hook di 12s

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 low,$/times yellow=money. RET 2-7 02:00,7-12 03:30,12-17 05:00,re-hook12s 'watch 05:00',17-22 fail,22-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 279 | Tournament: 3.0 pts (W3/D0/L1, Buchholz 7.0)

## v09 — ending loop-back eksplisit ke alarm besok

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 low,$/times yellow=$. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance,loop to tomorrow 06:00 alarm. TOOLS CapCut+ElevenLabs 1x. NEXT 06:00 alarm.

Chars: 280 | Tournament: 1.0 pts (W1/D0/L3, Buchholz 10.0)

## v10 — tool chain Descript+PlayHT

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 low,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow?. TOOLS Descript captions+PlayHT 1.05x. NEXT same 06:00 alarm.

Chars: 280 | Tournament: 1.0 pts (W1/D0/L3, Buchholz 6.0)

## v11 — tool chain Premiere+Whisper+manual cut

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 bottom,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow Q. TOOLS Premiere+Whisper,cut 0.4s. NEXT same 06:00 alarm.

Chars: 279 | Tournament: 3.0 pts (W3/D0/L1, Buchholz 8.0)

## v12 — angka saldo absurd-spesifik $9.41-> $14.07

> HOOK 0-2s:06:00 alarm+wallet $9.41→$14.07;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 bottom,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow?. TOOLS CapCut+ElevenLabs 1.0x. NEXT same 06:00 alarm.

Chars: 280 | Tournament: 4.0 pts (W4/D0/L0, Buchholz 10.0)

## v13 — series carry via pertanyaan berulang

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 low,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow?. TOOLS CapCut+ElevenLabs 1.0x. NEXT same Q:'did it win?'

Chars: 275 | Tournament: 3.0 pts (W3/D0/L1, Buchholz 10.0)

## v14 — fail beat bernama 'gas fee ate profit'

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—did it win?' CAP word-by-word Montserrat64 low,$/times yellow=money. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 gas fee ate profit,re-hook15s 'broke',25-30 balance+tomorrow Q. TOOLS CapCut+ElevenLabs 1x. NEXT 06:00 alarm.

Chars: 280 | Tournament: 2.0 pts (W2/D0/L2, Buchholz 8.0)

## v15 — struktur formula-first (aturan umum dulu, example sesudah)

> FORMULA:hook 0-2s alarm+wallet+Q;CAP word-by-word Montserrat64 bottom,$/times yellow;RET 2-8,8-14,14-20,20-25 fail,25-30 payoff;TOOLS CapCut+ElevenLabs 1.0x. EXAMPLE 06:00 alarm,wallet $12→$18,02:00,03:30,05:00,fail,re-hook15s 'it broke',balance+tomorrow Q. NEXT same 06:00 alarm.

Chars: 280 | Tournament: 0.0 pts (W0/D0/L4, Buchholz 6.0)

## v16 — voice settings eksplisit di tool chain (pause 0.4s)

> HOOK 0-2s:06:00 alarm+wallet $12→$18;'I slept,my AI farmed—win?' CAP word-by-word Montserrat64 low,$/times yellow=$. RET 2-8 02:00,8-14 03:30,14-20 05:00,20-25 fail,re-hook15s 'broke',25-30 balance+tomorrow? TOOLS ElevenLabs 1.0x,pause 0.4s+CapCut captions. NEXT same 06:00 alarm.

Chars: 280 | Tournament: 2.0 pts (W2/D0/L2, Buchholz 6.0)
