"""
Երկու խնդիրներում էլ փնտրում ենք այն թիվը, որը հանդիպում է միայն մեկ անգամ։
Առաջինում մյուս թվերը հանդիպում են երկուական անգամ։ Բոլոր թվերի վրա կիրառում
ենք XOR․ նույն թվի երկու օրինակ իրար չեզոքացնում են, և մնում է փնտրվող թիվը։
Երկրորդում մյուս թվերը հանդիպում են երեքական անգամ։ 32 բիթերից ամեն մեկի համար
հաշվում ենք՝ քանի թվի մոտ է այդ բիթը 1։ Եթե քանակը 3-ի բաժանելիս մնում է 1,
փնտրվող թվի այդ բիթը նույնպես 1 է։
"""

def single_number_1(numbers):

    result = 0
    for number in numbers:
        result ^= number
    return result


def single_number_2(numbers):

    result = 0
    for bit in range(32):
        count = 0
        for number in numbers:
            count += (number >> bit) & 1


        if count % 3 == 1:
            result |= 1 << bit


    if result >= 2 ** 31:
        result -= 2 ** 32
    return result


print(single_number_1([4, 1, 2, 1, 2]))
print(single_number_2([5, -7, 5, 2, 2, 5, 2]))
