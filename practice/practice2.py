# practice2.py

# 1. 연도를 입력 받아 윤년인지 아닌지 출력
'''
    * 윤년 판별 기준
      - 연도가 4의 배수이면 윤년
        이때, 100의 배수이면 윤년이 아님
        하지만, 400의 배수이면 윤년

                    4의 배수     100의 배수     400의 배수      윤년 여부
      ex) 2020  =>     O           X             X              O
          1900  =>     O           O             X              X
          2000  =>     O           O             O              O
          2023  =>     X           X             X              X
'''

print("===== 윤년 판별 =====")
year = int(input("연도를 입력하세요 : "))
leap = True

if (year%4 == 0):
    leap = True
    if (year%100 == 0):
        leap = False
        if(year%400 == 0):
            leap = True
        else:
            leap = False
else:
    leap = False

if leap == True:
    print(f"{year}년은 윤년입니다.")
else:
    print(f"{year}년은 윤년이 아닙니다.")

# 2. 1 ~ 100 까지의 3의 배수 합 출력

# for 변수명 in 반복가능한객체(리스트,문자열)

# for 변수명 in range(숫자) => 0부터 숫자-1까지 1씩 증가된 수열
# for 변수명 in range(시작값, 끝값) -> 시작값부터 끝값-1까지 1씩 증가
# for 변수명 in range(시작값, 끝값, 증가값) -> 시작값부터 끝값-1까지 증가값씩 증가
print("===== 1부터 100까지 3의 배수 합 =====")
sum = 0
for n in range(1, 101):
    if(n%3==0):
        sum += n
    else:
        continue
print(f"1부터 100까지 값 중 3의 배수 총 합 : {sum}")

# 3. 구구단 출력 (2단 ~ 9단)
'''
**** 출력 형식 ****
    2 x 1 = 2   3 x 1 = 3   4 x 1 = 4   ...  9 x 1 = 9
    2 x 2 = 4   3 x 2 = 6   4 x 2 = 8   ...  9 x 2 = 18
    2 x 3 = 6   3 x 3 = 9   4 x 3 = 12   ...  9 x 3 = 27
    ...
    2 x 9 = 18   3 x 9 = 27   4 x 9 = 36   ...  9 x 9 = 81
'''
print("===== 구구단 출력 =====")
for i in range(2,10):
    for j in range(1,10):
      print(f"{i}x{j}={i*j} ", end="")
    print("")

# 4. 문자열을 입력 받아 길이가 5 이상이면 "길어요" 출력. 그렇지 않으면 입력된 값 출력
print("===== 문자열의 길이 =====")
word = input("문자열을 입력해주세요 : ")
if len(word) > 4:
    print("길어요.")
else:
    print(word)

# 5. 1 ~ 31까지 숫자를 모두 출력하되, 값에 3 또는 6 또는 9가 포함된 경우 "짝👏" 출력
for i in range(1,32):
    if(i<=10):
        if(i%3==0):
            print("짝! ", end="")
        else:
            print(f"{i} ", end="")
    elif(i<=20):
        if(i%3==1):
            print("짝! ", end="")
        else:
            print(f"{i} ", end="")
    elif(i<30):
        if(i%3==2):
            print("짝! ", end="")
        else:
            print(f"{i} ", end="")
    else:
        print("짝! ", end="")