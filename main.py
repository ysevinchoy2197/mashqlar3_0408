sonlar = [11, 20, 55, 8, 0, 1]
print(sonlar)

toza2 = list(map(lambda  el: el * 2, sonlar))
print(toza2)

#1-misol
sonlar = [1, 2, 3, 4, 5]
print(sonlar)

son1 = list(map(lambda x: x * 3, sonlar))
print(son1)

#2-misol
roy = [1, 2, 3, 4, 5]
print(roy)

roy2 = list(map(lambda  el: el * 2, roy))
print(roy2)

#2-misol
roy = [10, 20, 30, 40]
print(roy)

roy2 = list(map(lambda x: x -5, roy))
print(roy2)

#3-misol
roy = ["apple", "banana", "cherry"]
print(roy)

roy2 = list(map(lambda x: x.upper(), roy))
print(roy2)

#4-misol
roy = ["salom", "dunyo", "python"]
print(roy)

roy2 = list(map(lambda x: len(x), roy))
print(roy2)

#5-misol
roy = [3, 6, 9, 12]
print(roy)

roy2 = list(map(lambda x: x ** 3, roy))
print(roy2)
