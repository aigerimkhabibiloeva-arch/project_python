# 5 распространённых ошибок в Python, которые часто допускают новички,

# 1. SyntaxError: ошибка синтаксиса
#name = "aidana"
#print(name)

#if name == "aidana":
#    print("пивет буткемп")

# Пример:

# 2 NameError: ошибка имени

# 3 TypeError: ошибка типа
# причина: Ошибка возникает при неправильном использовании 

name = str("string")
print(name)

a = '1' 
b = 2
print(a+b)


# 4 KeyError: ошибка ключа
# причина: Ошибки возникает при использовании несуществующих
dict = {
    "apple":20,
}
print(dict("apple"))