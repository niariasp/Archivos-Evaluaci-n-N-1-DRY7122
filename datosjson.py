import json
import yaml

with open('myfile.json','r') as json_file:
    ourjson = json.load(json_file)

token = ourjson['access_token']
tiempo = ourjson['expires_in']

print("El valor del token es: " + token)
print("Expira en: " + str(tiempo) + " segundos.")
