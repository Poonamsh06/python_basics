def chai_token():
    token = 1
    while True:
        yield f"Token : {token}"
        token+=1
        
token_gen = chai_token()       
for _ in range(7):
    print(next(token_gen))