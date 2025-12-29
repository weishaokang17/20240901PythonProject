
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

    # level 升级
    def level_up(self):
        old_index = Player.levels.index(self.level)
        if old_index != len(Player.levels)-1:
            self.level = Player.levels[old_index+1]

    # 设置玩家的 weapon 属性，从这里可以看出，实例的属性，不是必须要求在__init__方法指定的，当前这个 Player 类里面的__init__方法，就没有指定weapon这个属性
    def set_weapon(self, weapon):
        self.weapon = weapon

    def show_weapon_info(self):
        return self.weapon.show_weapon()




tom = Player('tom',25,'武汉','青铜')
tom.show()
tom.level_up() # 升级
tom.show()
tom.level_up() # 升级
tom.show()


class Weapon(object):
    numbers = 0
    max_damage = 10000
    levels = ['青铜','白银','黄金','钻石','王者']
    def __init__(self,name,damage,level):
        self.name = name
        Weapon.numbers += 1
        if damage>Weapon.max_damage:
            raise Exception('最大的伤害值是10000，请重试！')
        if level not in Weapon.levels:
            raise Exception('段位设置错误！')
        self.damage = damage
        self.level = level

    def show_weapon(self):
        for k,v in self.__dict__.items():
            print(k,v)


w = Weapon('AK47',1200,'白银')

tom.set_weapon(w)

tom.show_weapon_info()