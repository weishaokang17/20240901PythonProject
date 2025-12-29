
class Player(object):
    numbers = 0 # 类属性
    levels = ['青铜', '白银', '黄金', '钻石', '王者']
    def __init__(self, name, age, city,level): # 初始化函数（也叫构造函数）
        self.name = name # 实例属性
        self.age = age
        self.city = city
        if level not in Player.levels:
            raise Exception('段位设置错误！')
        else:
            self.level = level
        Player.numbers += 1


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





class Weapon(object):
    #类属性
    numbers = 0
    max_damage = 10000
    levels = ['青铜','白银','黄金','钻石','王者']
    all_weapons = []
    def __init__(self,name,damage,level):
        self.name = name
        Weapon.numbers += 1
        if damage>Weapon.max_damage:
            raise Exception('最大的伤害值是10000，请重试！')
        if level not in Weapon.levels:
            raise Exception('段位设置错误！')
        self.damage = damage
        self.level = level
        Weapon.all_weapons.append(self)

    def show_weapon(a):
        for k,v in a.__dict__.items():
            print(k,v)


    @classmethod
    def get_max_damage(clas): # 可以看出来，参数cls，也可以改成别的名字，只不过习惯上用 cls，同理，实例方法，self也可以改成别的
        current_max_damage = 0
        for w in clas.all_weapons:
            if w.damage > current_max_damage:
                current_max_damage = w.damage
        return current_max_damage





jim = Player('jim',27,'NewYork','白银')
jim.show()

Player.get_players()


gun = Weapon('magic',257,'黄金')
print(Weapon.all_weapons)

for i in Weapon.all_weapons:
    print(i.name)

tank = Weapon('tank',567,'钻石')

b2 = Weapon('b2',1000,'王者')

b2.show_weapon()

print(Weapon.all_weapons)

print(Weapon.get_max_damage()) # 1000