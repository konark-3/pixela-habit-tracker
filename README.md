# Pixela Habit Tracker - Spanish Learning

This Python script interacts with the **Pixela API** to track daily habits, such as time spent learning Spanish. It allows you to create a user, add graphs, log daily activity, update entries, and delete entries programmatically.

---

## Tech Stack

- **Language:** Python 3.x  
- **Libraries:** `requests`, `datetime`  
- **API:** [Pixela API](https://pixe.la/) for habit and activity tracking  

---

## Features

- Create a new Pixela user account.  
- Create and configure a habit tracking graph.  
- Log daily progress with quantity values.  
- Update existing entries.  
- Delete entries when needed.  

---

## Requirements

- Python 3.x  
- Packages:
  - `requests`  

Install dependencies using pip:


pip install requests

## Setup

1. Sign up for a Pixela account at [https://pixe.la/](https://pixe.la/).  
2. Generate a **user token** to authenticate API requests.  
3. Replace the placeholders in the script with your credentials:
   - `token` → your Pixela user token  
   - `username` → your Pixela username  
4. Configure your graph by setting the following parameters in the script:
   - `id` → unique graph ID  
   - `name` → name of the habit (e.g., "Spanish Learning")  
   - `unit` → unit of measurement (e.g., "Min")  
   - `type` → data type (`int` for integers)  
   - `color` → graph color (e.g., `"shibafu"`)  

---

## How It Works

1. **User Creation**: Sends a POST request to Pixela to create a new user account.  
2. **Graph Creation**: Creates a new graph to track a specific habit.  
3. **Add Pixel**: Logs daily progress by sending the date and quantity to the graph.  
4. **Update Pixel**: Modifies a previously logged entry using the date.  
5. **Delete Pixel**: Deletes an entry from the graph if needed.  
6. Each API request uses the Pixela token for authentication via headers.

---

## Example Usage

Log today’s Spanish learning session:


from datetime import datetime
import requests

today = datetime.now()
pixel_params = {
    'date': today.strftime("%Y%m%d"),
    'quantity': '15'
}
response = requests.post(url=pixel_endpoint, json=pixel_params, headers=pixel_headers)
print(response.text)

## Update a Previous Entry


update_params = {'quantity': '30'}
response = requests.put(url=update_endpoint, json=update_params, headers=update_headers)
print(response.text)

## Delete an Entry


response = requests.delete(url=delete_endpoint, headers=delete_headers)
print(response.text)
