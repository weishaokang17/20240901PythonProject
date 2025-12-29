


class Player(object):
    numbers = 0 # 类属性
    levels = ['青铜', '白银', '黄金', '钻石', '王者']

    def __init__(self, name, age, city,level): # 初始化函数（也叫构造函数）
        self._name = name # 实例属性
        self._age = age
        self._city = city
        if level not in Player.levels:
            raise Exception('段位设置错误！')
        else:
            self._level = level

        Player.numbers += 1


    def show(self): # 实例的方法
        print(f'我是王者荣耀的第{Player.numbers}个玩家,我的名字叫{self._name},我来自{self._city},我的级别是{self._level }')

    def level_up(self):
        old_index = Player.levels.index(self._level)
        if old_index != len(Player.levels)-1:
            self._level = Player.levels[old_index+1]

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int):
            raise Exception('年龄必须是整数')
        elif value < 0:
            raise Exception('年龄必须大于 0')
        elif value > 100:
            raise Exception('年龄不能超过100岁')
        else:
            self._age = value

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self,value):
        self._city = value


    @classmethod
    def get_players(cls):  # 类方法，默认参数是 cls，class 的缩写
        print(f'王者荣耀的用户注册数量已经达到了{cls.numbers}')


gun = Player('AK47',27,'newYork','白银')
gun.show()

gun.age=47
gun.name='幽灵 B2'

gun.level_up()

gun.city='Boston'

gun.show()

