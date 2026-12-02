test="vrvbvg"
#print(test)
real="vvbbyobvroovbrvbyvrbbovobrybvbrvoyorrvbrvroybyoyyvyvrooyoyrobrrrboyvorybybyvbobyoyyvboybbrrobvboyorrovyyobrybovbovrvbvbvvbboyrbvyrbvvoybybvbrobyvvrvovooyyboovybbvyrbovrvyvvbvvvvbrboborvrbbvvbybovoryoboobyvvyvbvryyoooorbovbovorbrbrybrovbrbbyvrbbvbbyvboororrbobbyororryrovbobbovobyroybryvvybbbrybvobyvoyyrrbrvbroovryoybroybvybbbbryvoborbvbboovboovrrvvbbyorbboyvroorobyobyovyrboboyvbvyrvroyyvyvvovrvvvbbvbbbbvbobvvrbroyooryobvoyvyovroyybvyyyoovvborbobyrorrbrryvyyyvovvvyvbbyrrvoybobyrobobbobvyovvryvvbbobrrbrbyybooorbboybbrryvvrbbbovyyvvbboobbrvrvobvyvvvrvbrrvvyobyvvrbboyoobobyvyybvoyoobrbvbrrvrbrvbyyyyvrrbyovovvbobyoobvoyrryrryorvrvvbboboyyvobrvybvovovbryyyoobrvrybbryrrbrorvvrvoorbboyooyrvboyooooyoyrorboybbbbbbyvvrrrovbyybvryoryovvvrbbbbrbrryooryryobvbvvvybbbbrrrrbbooobrbyobybbboyoryrvobryboyvbryorrbryoyrrvoyyvbvoyvbvyoyvrbooorvbryoooorvrobobbbrybyvyovvoyyyvoboybyorrooyyvvvobyoybovvborrvyvvbbyvybryooobyvyobbyrbv"
#print(real)
start = "r"

counter = 0
#roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv
r  = "r"
b  = "b"
o  = "o"
y  = "y"
g  = "g"
v  = "v"


states = {(r,o):1,(r,y):2,(r,g):3,(r,b):4,(r,v):5,(r,r):6,(o,r):5,(o,y):1,(o,g):2,(o,b):3,(o,v):4,(o,o):6,(y,o):5,(y,r):4,(y,g):1,(y,b):2,(y,v):3,(y,y):6,(g,o):4,(g,y):5,(g,g):6,(g,b):1,(g,v):2,(g,r):3,(b,o):3,(b,y):4,(b,g):5,(b,b):6,(b,v):1,(b,r):2,(v,o):2,(v,y):3,(v,g):4,(v,b):5,(v,v):6,(v,r):1}
#rvbgyo
newlist=[]
app = {r:0,v:0,b:0,g:0,y:0,o:0}
for letter in real: 
	app[letter] += 1
print(app.items())
for key in app: 
	for i in range(app[key]):
		newlist.append(key)
print(newlist)

for next in newlist: 
	#print(states[(start,next)])
	counter += states[(start,next)]
	start = next

print(counter)
