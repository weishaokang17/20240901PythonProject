import random

def game01():
    player_score,computer_score = 0,0
    list = ['石头','剪刀','布']
    i = 1
    while i <= 7:
        print('第 %d 局开始 '%i)
        while True:
            player = input('请输入石头、剪刀或布:')
            if player in list:
                break
            else:
                print('输入有误，请输入石头、剪刀、布')
        computer = random.choice(list)

        if player == computer:
            print(f'平局，电脑和玩家出的都是{computer}，开局重新开始')
            continue
        else:
            if (player == '石头' and computer == '剪刀') or (player == '剪刀' and computer == '布') or (player == '布' and computer == '石头'):
                print(f'本局玩家获胜，玩家出的是{player},电脑出的是{computer}')
                player_score += 1
            else:
                print(f'本局电脑获胜，玩家出的是{player},电脑出的是{computer}')
                computer_score += 1
        i += 1


    if player_score > computer_score:
        print('恭喜你，玩家获胜，比分是 %d : %d'%(player_score,computer_score))
    else:
        print(f'很遗憾，电脑胜利，比分是{player_score} : {computer_score}')

# game01()



def guess_number(start,end,times):
    num = random.randint(start,end)
    while times > 0:
        player = int(input('请输入你猜的数字:'))
        if player == num:
            print('恭喜你，猜中了')
            break
        elif player < num:
            print('猜小了')
        else:
            print('猜大了')
        times -= 1
        if times:
            print(f'还剩{times}次机会')
    else:
        print('很遗憾，机会用完，还未猜中')

# guess_number(1,10000,14)


