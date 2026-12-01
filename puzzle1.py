test_list = [57,57,55,57,76,78,57,45,43,78,43,76,43,78,57,45,57,76,43,43,76]
real_list = [line.strip() for line in open("/home/marie/AdventOfCode2026/input_puzzle1.txt", 'r')]
arr = []
#print(test_list)
for i in real_list:
	#print(real_list.count(i))
	a = real_list.count(i)
	if {"val": i, "app": a} not in arr:
		arr.append({"val": i, "app": a})

#print(arr)

arr.sort(key=lambda x: x["app"], reverse=True)

#print(arr)

print(arr[0]["val"])
print(arr[1]["val"])
print(arr[2]["val"])

e = int(arr[0]["val"])
f = int(arr[1]["val"])
g = int(arr[2]["val"])

m = e*f*g
print(m)

print(len(arr))

z=(len(arr)-1)
print(z)
print(int(arr[z]["val"]))

w = int(arr[z]["val"])
x = int(arr[(z-1)]["val"])
y = int(arr[(z-2)]["val"])

print(w)
print(x)
print(y)
n = w*x*y
print(n)

#if m == 186276:
#	print("script works")