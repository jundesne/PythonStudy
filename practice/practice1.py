# practice1.py

   # 입력 함수 => input(출력할내용):입력된 값을 리턴
   # -> 기본적으로 입력된 값을 문자열 타입 리턴

   # ex) name = input("이름 입력 : ")


# 1. 이름, 성별, 나이, 키 입력받아 출력
#  * 출력 형식 : 이름: xxx, 성별: xx, 나이: xx, 키: xx.xxcm
name = input("이름 입력 : ")
age = input("나이 입력 : ")
height = input("키 입력 : ")
print("이름 : ", name)
print("나이 : ", age)
print("키 : ", height)


# 2. 두 정수 입력받아 합, 차, 곱, 몫, 나머지 계산 후 출력
i1 = int(input("정수 1 입력 : "))
i2 = int(input("정수 2 입력 : "))

print("두 정수의 합 : ", i1+i2)
print("두 정수의 차 : ", i1-i2)
print("두 정수의 곱 : ", i1*i2)
print("두 정수의 나머지 : ", i1%i2)

# 3. 영어 문자열 입력받아 앞 세 글자 출력
str1 = input("영어 문자 입력 : ")
print("앞 세글자 : ", str1[0:3])

# 4. 실수 2개 입력받아 합, 차, 곱, 나누기 출력
f1 = float(input("실수 1 입력 : "))
f2 = float(input("실수 2 입력 : "))

print("두 실수의 합 : ", f1+f2)
print("두 실수의 차 : ", f1-f2)
print("두 실수의 곱 : ", f1*f2)
print("두 실수의 나누기 : ", f1/f2)

# 5. 두 수 입력받아 제곱과 제곱근 계산
num1 = float(input("첫번째 수 입력 : "))
num2 = float(input("두번째 수 입력 : "))

print("첫번째 수의 제곱 : ", num1**2)
print("첫번째 수의 제곱근 : ", num1**0.5)
print("두번째 수의 제곱 : ", num2**2)
print("두번쨰 수의 제곱근 : ", num2**0.5)

# 6. 문자열 입력받아 대문자/소문자/글자 수 출력
str2 = input("문자열 입력 : ")

print("대문자로 출력 : ", str2.upper())
print("소문자로 출력 : ", str2.lower())

# 7. 좋아하는 음식 3개 입력받아 리스트처럼 저장 후 출력
food1 = input("좋아하는 음식 1번 입력 : ")
food2 = input("좋아하는 음식 2번 입력 : ")
food3 = input("좋아하는 음식 3번 입력 : ")

l1= [food1, food2, food3]

print("좋아하는 음식 리스트 : ", l1)
print("첫 번째 음식 : ", l1[0])
print("마지막 음식 : ", l1[-1])
l1.sort()
print("오름차순 정렬 : ", l1)
l1.sort(reverse=True)
print("내림차순 정렬 : ", l1)
print()

# 8. 세 개의 숫자 입력받아 합과 평균 계산 후 출력
num3 = float(input("첫번째 수 입력 : "))
num4 = float(input("두번째 수 입력 : "))
num5 = float(input("세번째 수 입력 : "))

print((num3+num4+num5))
print((num3+num4+num5)/3)

# 9. 문자열 입력받아 앞 3글자 + 뒤 2글자 합쳐서 출력
str3 = input("첫번째 문자열 입력 : ")
str4 = input("두번째 문자열 입력 : ")
print(str3[0:3]+str4[-1]+str4[-2])

# 10. 문자열 입력받아 대문자로 변환 후, 앞 5글자만 출력
str8 = input("문자열 입력 : ")
str9 = str8.upper()
print(str9[0:5])