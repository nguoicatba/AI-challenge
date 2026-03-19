print("Hello world")


# name: str = "AI Engineer"
# skills=["Python", "Machine Learning", "Deep Learning"]
# print(name)
# print(type(name))
# print(skills)
# print(type(skills))

# bài 1


def classification_BMI (height,weight):
    BMI = weight / height ** 2
    if BMI < 18.5:
        return "Thiếu cân"
    elif BMI < 25:
        return "Bình thường"
    elif BMI < 30:
        return "Thừa cân"
    else:
        return "Béo phì"

def bai1():
    height, weight = map(float, input().split())
    print(classification_BMI(height,weight))








