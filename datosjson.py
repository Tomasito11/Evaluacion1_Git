import json


with open('myfile.json', 'r') as json_file:
    
    
    ourjson = json.load(json_file)



print("El valor del token es: {}".format(ourjson['token']))
print("El tiempo restante antes de que caduque es: {} segundos".format(ourjson['expires']))
