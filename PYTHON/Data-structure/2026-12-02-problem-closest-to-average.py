# 동률 시 갱신 안 하도록 strict less (<) 사용.
names_sets = [
    ["윤서", "지우", "민준", "서윤", "도윤"],
    ["A", "B", "C"],
    ["X", "Y"],
]
scores_sets = [
    [85, 92, 65, 78, 95],
    [80, 90, 70],
    [50, 60],
]
t = int(input())
names = names_sets[t]
scores = scores_sets[t]

# 평균과 가장 가까운 학생을 구하기. 

# 평균을 먼저 구한 후, 각각 학생의 성적과 몇점 차이가 나는지 (절댓값) 구하고 딕셔너리에 넣기
# 그 값을 구하여, 답 도출

std = {}
for key, value in zip(names, scores):
    std[key] = value

avg = sum(scores) / len(scores)

std_avg = {}
for name, score in std.items():
    std_avg[name] = abs(avg - score)

goal = 0
for score in sorted(std_avg.values()):
    goal = score
    break

std_name = ''
for name, score in std_avg.items():
    if score == goal:
        std_name += name
        break

print(f"{std_name}: {std[std_name]}")