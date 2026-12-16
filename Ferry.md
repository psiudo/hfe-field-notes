# 어느 배가 먼저 떠날까?

[한국어](README.md) · [English](English.md) · [Python](ferry.py)

**이 예시의 배 이름, 시간과 답변은 모두 지어냈다.** 같은 날의 첫 배를 고른다. 화면을 한 장씩 읽어 보자.

| 전광판 | 첫째 줄 | 둘째 줄 | 먼저 떠나는 배 |
|---|---|---|---|
| 처음 | Oak 08:05 | Bay 08:15 | Oak |
| 시각만 교환 | Oak 08:15 | Bay 08:05 | Bay |
| 처음 화면에서 두 줄만 교환 | Bay 08:15 | Oak 08:05 | Oak |

처음 세 사람은 모두 Bay를 골랐다. 두 번째 전광판에서 B와 C는 여전히 Bay를 골랐다. 이번엔 정답이다. 세 번째 전광판에서는 A와 C가 Oak로 바꿔서 맞혔다.

| 답한 사람 | 처음 | 시각만 교환 | 줄만 교환 |
|---|---|---|---|
| A | Bay | Oak | **Oak** |
| B | Bay | **Bay** | Bay |
| C | Bay | **Bay** | **Oak** |

둘 다 두 명이 맞았다. C가 두 번째에 맞힌 이유가 시각을 잘 읽었기 때문인지, 늘 하던 대답을 우연히 한 것인지 이 세 칸만 보고 알아낼 수 있을까? 이 예시가 보여 주는 건 답이 바뀐 자리까지다.

## Which ferry leaves first?

The boats, times and answers here are fictional. Each edit starts from the original board. First swap only the times. Then go back to the original board and swap the two rows. Each edit earns two correct answers in the table above. On the first edit both successful respondents repeated their old answer. On the second both switched. The table can tell us who switched. It cannot tell us why.

Run `python3 ferry.py` for the full comparison. Both names refer to boats departing on the same day. The earliest departure must be unique.
