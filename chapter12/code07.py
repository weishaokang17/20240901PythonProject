# 面向对象的特点： 继承、多态、封装

class Player(object):      # 父类
    numbers = 0 # 类属性
    levels = ['青铜', '白银', '黄金', '钻石', '王者']
    def __init__(self, name, age, city,level): # 初始化函数（也叫构造函数）
        self.name = name # 实例属性
        self.age = age
        self.city = city
        Player.numbers += 1
        if level not in Player.levels:
            raise Exception('段位设置错误！')
        else:
            self.level = level

    def show(self): # 实例的方法
        print(f'我是王者荣耀的第{Player.numbers}个玩家,我的名字叫{self.name},我来自{self.city},我的级别是{self.level }')

    def level_up(self):
        old_index = Player.levels.index(self.level)
        if old_index != len(Player.levels)-1:
            self.level = Player.levels[old_index+1]

    def set_weapon(self, weapon):
        self.weapon = weapon

    def show_weapon_info(self):
        return self.weapon.show_weapon()

    @classmethod
    def get_players(cls):  # 类方法，默认参数是 cls，class 的缩写
        print(f'王者荣耀的用户注册数量已经达到了{cls.numbers}')





class VIP(Player): #VIP这个类是 Player 这个类的子类，也就是说，VIP 这个类，继承了 Player 这个类
     # 构造函数
    def __init__(self,name,age,city,level,coin):
        # 调用父类的构造函数
        super().__init__(name,age,city,level)
        # 子类独有的属性 coin
        self.coin = coin


    def show(self):
        print(f'我是王者荣耀的第{Player.numbers}个玩家,我的名字叫{self.name},我来自{self.city},我的级别是{self.level},我的金币余额是{self.coin}')


alien = VIP('alien',30, '西雅图','黄金',100)

print(type(alien)) # <class '__main__.VIP'>

print(isinstance(alien,Player)) # True
print(isinstance(alien,VIP))  # True

alien.level_up()

alien.show() # 会优先在子类中找这个方法，找到了，就执行，找不到，才去父类中找

print(alien.coin)

print(alien.__dict__) # 输出  {'name': 'alien', 'age': 30, 'city': '西雅图', 'level': '钻石', 'coin': 100}
print(alien.city)

