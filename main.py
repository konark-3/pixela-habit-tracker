import requests
from datetime import datetime

pixela_endpoint = "https://pixe.la/v1/users"
user_params = {
    'token': 'llllllll',
    'username': 'macbook',
    'agreeTermsOfService': 'yes',
    'notMinor': 'yes'

}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)


graph_endpoint = "https://pixe.la/v1/users/macbook/graphs"
graph_params = {
    'id': 'graph1',
    'name': 'Spanish Learning',
    'unit': 'Min',
    'type': 'int',
    'color': 'shibafu'
}

headers = {
    'X-USER-TOKEN': 'llllllll'
}

# response = requests.post(url=graph_endpoint, json=graph_params, headers=headers)
# print(response.text)

pixel_endpoint = "https://pixe.la/v1/users/macbook/graphs/graph1"
pixel_headers = {
    'X-USER-TOKEN': 'llllllll'
}

today = datetime(year=2024, month=7, day=23)

pixel_params = {
    'date': today.strftime("%Y%m%d"),
    'quantity': '15'
}

# response = requests.post(url=pixel_endpoint, json=pixel_params, headers=pixel_headers)
# print(response.text)

update_endpoint = "https://pixe.la/v1/users/macbook/graphs/graph1/20240730"
update_headers = {
    'X-USER-TOKEN': 'llllllll'
}

update_params = {
    'quantity': '30'
}

# response = requests.put(url=update_endpoint, json=update_params, headers=update_headers)
# print(response.text)

delete_endpoint = "https://pixe.la/v1/users/macbook/graphs/graph1/20240730"
delete_headers = {
    'X-USER-TOKEN': 'llllllll'
}

response = requests.delete(url=delete_endpoint,headers=delete_headers)
print(response.text)