#PracticeFunc
def bmi(weight, height):
    bmi = weight / (height ** 2)
    if bmi < 18.5:
        result = 'underweight'
    elif 18.5 <= bmi < 24:
        result = 'normal'
    elif 24 <= bmi < 27:
        result = 'overweight'
    else:
        result = 'obesity'
    return bmi, result
w = 65
h = 1.75
b, r = bmi(w, h)
print('bmi=%.2f, result=%s' % (b, r))
b, r = bmi(weight=w, height=h)

