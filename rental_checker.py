'''
Date : 2026-12-09
재고, 나이, 보호자 동의 여부에 따른 물건 대여 조건 판별 프로그램
'''
age = int(input()) # 나이 입력받아서 age에 저장
parent_consent = input() # 보호자 동의 입력받아서 parent_consent에 저장 ( 예 / 아니오로 입력)
stock = int(input()) # 재고 입력받아서 stock에 저장

if stock == 0: # 재고가 없다면
    print("품절") # 품절 출력
elif age < 15 and parent_consent == "아니오": # 나이가 15살 미만이고, 보호자 동의가 없다면
    print("대여 불가") # 대여 불가 출력
elif age < 18: # 나이가 18살 미만이라면
    print("청소년 대여") # 청소년 대여 출력
else: # 나머지 경우에는
    print("일반 대여") # 일반 대여