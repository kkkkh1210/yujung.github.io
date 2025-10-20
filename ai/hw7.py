import numpy as np
import matplotlib.pyplot as plt

# 문제 1
print("***** 문제1 *****")
메달 = {'Austria': 0, 'Canada': 4, 'China': 5, 'France': 0, 'Germany': 1,
       'Japan': 1, 'Korea': 5, 'Norway': 4, 'Russia': 4, 'Viet Nam': 1}

def 금메달_출력(나라):
    print(메달.get(나라, "해당 국가 없음"))

나라입력 = input()
금메달_출력(나라입력)

# 문제 2
print("\n***** 문제2 *****")
나라 = ['Austria', 'Canada', 'China', 'France', 'Germany',
       'Japan', 'Korea', 'Norway', 'Russia', 'Viet Nam']
금 = np.array([0, 4, 5, 0, 1, 1, 5, 4, 4, 1])
print(금)

금4이상 = 금[금 >= 4]
print(금4이상)

plt.figure(figsize=(8, 5))
plt.bar(나라, 금)
plt.title("나라별 금메달 수")
plt.xticks(rotation=45)
plt.ylabel("금메달 수")
plt.tight_layout()
plt.show()

# 문제 3
print("\n***** 문제3 *****")
금은동 = [[0,2,1], [4,8,5], [5,0,1], [0,4,5], [1,1,2],
          [1,1,0], [5,3,1], [4,4,7], [4,6,4], [1,1,9]]
금은동_arr = np.array(금은동)
print(금은동_arr)

금메달_배열 = 금은동_arr[:, 0]

plt.figure(figsize=(8, 5))
plt.bar(나라, 금메달_배열)
plt.title("나라별 금메달 수 (금은동 데이터 기반)")
plt.xticks(rotation=45)
plt.ylabel("금메달 수")
plt.tight_layout()
plt.show()

# 문제 4
print("\n***** 문제4 *****")
np.random.seed(0)  # 재현 가능하도록 고정
학생 = np.random.randint([150, 40], [191, 101], size=(30, 2)).astype(float)
print(학생)

몸무게50미만 = 학생[학생[:, 1] < 50]
print("\n몸무게 50미만:")
print(몸무게50미만)
