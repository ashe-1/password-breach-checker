import hashlib
import requests 
import getpass
while True:
    password=password = getpass.getpass("password")
    bytepassword=password.encode('utf-8')
    hash_object = hashlib.sha1()
    hash_object.update(bytepassword)
    hashed_steps = hash_object.hexdigest().upper()
    prefix = hashed_steps[:5]
    suffix = hashed_steps[5:]
    url = "https://api.pwnedpasswords.com/range/"+prefix
    response = requests.get(url)
    found = False
    for line in response.text.splitlines():
        api_suffix, count = line.split(':')
        if api_suffix==suffix :
            print("your password has been breached "+ count+ " times")
            found= True
    if not found:
            print("your password was not found in any breaches")