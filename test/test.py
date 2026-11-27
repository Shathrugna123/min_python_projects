name = input("enter name")
def length (name):
    return len(name)

result =length(name)
print(result)

def uppercase(name):
    return name.upper()

uppercase_result = uppercase(name)
print(uppercase_result)

def lowercase(name):
    return name.lower()

lowercase_result = lowercase(name)
print(lowercase_result)

def reverse(name):
    return name[::-1]
r = reverse(name)
print(r)