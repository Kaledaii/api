import requests

def fetch_data():
    url="https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response=requests.get(url)
    api=response.json()
    if response.status_code == 200:
        user_data=api['data']
        user_name=user_data['login']['username']
        name=user_data['name']['first']+' '+user_data['name']['last']
        phone=user_data['phone']
        age=user_data['registered']['age']
        country=user_data['location']['country']
        gender=user_data['gender']
        return user_name,name,phone,age,country,gender
    else:
        raise Exception("FAILED TO FETCH DATA")
    
def main():
        try:
            user_name,name,phone,age,country,gender=fetch_data()
            print(f"Name: {name}\nUsername: {user_name}\nPhone: {phone}\nAge: {age}\nCountry: {country}\nGender: {gender}")
        except Exception as e:
            print(str(e))
if __name__ == "__main__":
    main()

