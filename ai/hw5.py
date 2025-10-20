#20251099 고유정 실습5
#***** 문제1 *****
알파벳_리스트 = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ') #알파벳 리스트 생성
for _ in range(5): #5회 반복
    문자 = input('암호? ') #암호 입력 받기
    if 문자 in 알파벳_리스트: #리스트에 있는 경우
        idx = 알파벳_리스트.index(문자) # 리스트의 index 메서드로 위치 찾기
        새위치 = (idx + 3) % len(알파벳_리스트) # 3글자 시프트 후 순환
        암호문자 = 알파벳_리스트[새위치] #새 위치의 알파벳을 암호문자로 지정
    else: #리스트에 없는 경우
        암호문자 = 문자 #그대로 사용
    print(암호문자) #출력
print() #줄바꿈
#***** 문제2 *****
원본 = list('ABCDEFGHIJKLMNOPQRSTUVWXYZ') #원본 리스트 생성
암호화 = [원본[(i + 3) % len(원본)] for i in range(len(원본))] #3글자 시프트된 리스트 생성
매핑 = {} #빈 사전 생성
for i in range(len(원본)): #인덱스 기준 반복
    매핑[원본[i]] = 암호화[i] #원본 문자 -> 암호 문자 매핑 저장

문장 = input('암호? ') #문장 입력 받음
새문자열 = '' #변수 초기화
for 문자 in 문장: #입력 받은 문장의 문자 확인
    if 문자 in 매핑:          # 영문 대문자일 때
        새문자열 += 매핑[문자] #암호문자 추가
    else:                     # 그 외 문자일 때
        새문자열 += 문자 #원래 문자 그대로 추가
print(새문자열) #최종 문장 출력
print() #줄바꿈
#***** 문제3 *****
입력값 = input('정수 목록? ') #정수 입력 받음
리스트1 = 입력값.split() #공백을 기준으로 나누어 리스트로 저장
print(리스트1)        # 문자열 리스트 출력
for idx in range(len(리스트1)): #리스트 인덱스 반복
    리스트1[idx] = int(리스트1[idx]) #정수 변환
print(리스트1)        # 정수 리스트 출력
print() #줄바꿈
#***** 문제4 *****
나라 = ['Austria', 'Canada', 'China', 'France', 'Germany',
        'Japan', 'Korea', 'Norway', 'Russia', 'Viet Nam'] #나라 리스트 생성
금 = [0, 4, 5, 0, 1, 1, 5, 4, 4, 1] #메달 수 리스트 생성
medals = {} #빈 사전 생성
for nation in 나라: #나라 리스트 반복
    idx = 나라.index(nation) #나라의 인덱스 찾기
    medals[nation] = 금[idx] #해당 나라에 금메달 수 저장

print(medals)  # 사전 전체 출력
print() #줄바꿈
for nation in 나라: #나라 리스트 반복
    print(nation, medals[nation])  # 각 나라와 메달 수 출력