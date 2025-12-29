author='美国加油，干死中国'



def add(a,b):
    return a + b


'''
args: 入参是一个列表
result: 出参是列表各元素的平方的和
'''
def total(*args):
    result = 0
    for arg in args:
        result += arg **2
    return result



