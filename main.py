import requests

def fetch_users():
    url = f"https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url)
    api = response.json()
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
    count=5
    print(f"{'Name':20} {'Username':15} {'Phone':15} {'Age':5} {'Country':15} {'Gender':10}")
    print("-" * 80)
    for _ in range(count):
        try:
            user_name,name,phone,age,country,gender = fetch_users()
            print(f"{name:20} {user_name:15} {phone:15} {age:<5} {country:15} {gender:10}")
        except Exception as e:
            print(f"Error fetching user data: {e}")
if __name__ == "__main__":
    main()