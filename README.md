#  Travel Deal Management System (Backend)

A backend REST API built with **Python (Flask)** for managing travel deals. 

---
## Quick Preview

<img width="1815" height="899" alt="Screenshot from 2026-06-12 18-17-38" src="https://github.com/user-attachments/assets/95955922-ac0b-4255-9946-906bd97a0c26" />
<img width="1815" height="899" alt="Screenshot from 2026-06-12 18-18-02" src="https://github.com/user-attachments/assets/c5bcd399-29de-4e1d-8822-854558270f2e" />
<img width="1815" height="899" alt="Screenshot from 2026-06-12 18-18-32" src="https://github.com/user-attachments/assets/7256e7cd-f2d2-461e-a3e3-54161b7964f6" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-15 18-27-16" src="https://github.com/user-attachments/assets/ca99bec3-0bba-41d1-8405-d13742022286" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-15 18-27-29" src="https://github.com/user-attachments/assets/d92ab1d1-947a-4ca8-8f43-85ae4502ef0f" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-15 18-27-51" src="https://github.com/user-attachments/assets/d5ba2e4d-da88-4b36-a201-65941e7cd550" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-15 18-28-08" src="https://github.com/user-attachments/assets/d1c45961-0898-4f2e-bc8e-4767a1b8eb76" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-16 18-19-52" src="https://github.com/user-attachments/assets/9380ed47-8aa3-47e6-8cc3-1e6502a57a12" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-16 18-20-01" src="https://github.com/user-attachments/assets/c8a069fb-69c4-444c-8e96-69bfc163a569" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-16 18-20-10" src="https://github.com/user-attachments/assets/e953d365-007f-4c48-982a-7b4b52b7445f" />
<img width="1920" height="1080" alt="Screenshot from 2026-06-16 18-20-28" src="https://github.com/user-attachments/assets/8778f4c7-a48c-428c-aec4-dafdad581846" />





---

##  Postman Collection

Test all the available endpoints using the Postman collection below:

 **[Travel Deal Management API – Postman Collection](https://rezaparisa5-3329056.postman.co/workspace/Parisa-Reza's-Workspace~25280366-0849-4a23-831d-abb02d924f1a/collection/50965523-f11ad7f8-f2f7-4d8a-9eaf-b1e6368d73c8?action=share&creator=50965523)**

 

## Techstack


 
| Category            | Technology                                  |
|---------------------|----------------------------------------------|
| **Language**        | Python 3.12.3                                  |
| **Framework**       | Flask                                         |
| **Data Format**     | JSON                                          |
| **Database**        | SQLite
| **API Testing**     | Postman                                      |
| **Version Control** | Git & GitHub                                 |
| **Architecture**    | Modular (Routes → Services → Database) |
| **Environment**     | Python Virtual Environment (`venv`)          |
 






---

## Features

### Part 01
- Add new travel deals via REST API
- View all travel deals
- View details of a single travel deal by ID
- Robust input validation
- Proper JSON responses with meaningful messages
- Appropriate HTTP status codes (200, 201, 400, 404, etc.)
- Clean, modular project structure (routes / services / utils / database)
- Business logic fully separated into the `services/` layer

### Part 02 
- Search travel deals by destination, platform, or travel type
- Partial and case-insensitive search support
- Filter travel deals by budget range (`min_price`, `max_price`)
- Sort travel deals by any field, in ascending or descending order
- View recently accessed deals (using SQLite database)
- Reusable filtering logic shared across endpoints
- Centralized, reusable query parameter validation
- Logging of search activity, invalid requests, failed requests, and successful operations
- Proper error handling and HTTP status codes for edge cases



### Part 03
- Update existing travel deals via REST API
- Delete travel deals with safe handling of missing data
- Track view count per deal (popularity tracking)
- View most popular deals ranked by view count (using SQLite database)
- API usage statistics (total, successful, and failed requests)
- Track most searched destination and most viewed deal 
- Reusable utility functions for validation and response formatting
- Improved modularization and cleaner architecture

---
## API Endpoints Summary

### Part 01

| Method | Endpoint      | Description                  |
|--------|---------------|-------------------------------|
| POST   | `/deals`      | Add a new travel deal         |
| GET    | `/deals`      | Get all travel deals          |
| GET    | `/deals/<id>` | Get a single travel deal      |

### Part 02 

| Method | Endpoint          | Description                                                |
|--------|-------------------|-------------------------------------------------------------|
| GET    | `/deals/search`   | Search deals by `destination`, `platform`, or `travel_type` |
| GET    | `/deals/filter`   | Filter deals by `min_price` and `max_price`                 |
| GET    | `/deals/sort`     | Sort deals by `sort_by` field and `order` (asc/desc)         |
| GET    | `/deals/recent`   | View recently accessed deals                                 |


### Part 03

| Method | Endpoint          | Description                                      |
|--------|-------------------|--------------------------------------------------|
| PUT    | `/deals/<id>`     | Update an existing travel deal by ID             |
| DELETE | `/deals/<id>`     | Delete a travel deal by ID                       |
| GET    | `/deals/popular`  | Get most viewed deals ranked by view count       |
| GET    | `/stats`          | Get overall API usage statistics                 |

---

## Search, Filter & Sort Details

### 1. Search Deals
- **Endpoint:** `GET /deals/search`
- **Query Parameters:** `destination`, `platform`, `travel_type`
- **Example:** `/deals/search?destination=dubai`
- Supports partial matching and is case-insensitive (e.g. `dubai`, `Dubai`, and `DUB` all match `Dubai`).
- An empty search keyword returns a meaningful response instead of an error.

### 2. Filter Deals by Budget
- **Endpoint:** `GET /deals/filter`
- **Query Parameters:** `min_price`, `max_price`
- **Example:** `/deals/filter?min_price=1000&max_price=5000`

### 3. Sort Deals
- **Endpoint:** `GET /deals/sort`
- **Query Parameters:** `sort_by`, `order`
- **Example:** `/deals/sort?sort_by=price&order=asc`
- Supports sorting by any valid deal field in ascending (`asc`) or descending (`desc`) order.

### 4. Recently Viewed Deals
- **Endpoint:** `GET /deals/recent`
- Returns the list of deals that were most recently accessed/viewed through the API. 

### 5. Update a Deal
- **Endpoint:** `PUT /deals/<id>`
- Accepts the same fields as deal creation (`destination`, `price`, `rating`, `travel_type`, etc.)
- Applies the same validation rules as the create operation
- Returns a `404` error if the deal ID does not exist

### 6. Delete a Deal
- **Endpoint:** `DELETE /deals/<id>`
- Safely removes the deal from the database
- Returns a meaningful error if the deal is not found instead of crashing

### 7. Most Popular Deals
- **Endpoint:** `GET /deals/popular`
- Returns deals ranked by view count in descending order
- View count is incremented each time a deal is accessed via `GET /deals/<id>`

### 8. API Usage Statistics
- **Endpoint:** `GET /stats`
- Returns a summary of API activity including:
  - Total requests made
  - Successful requests
  - Failed requests
  - Most searched destination
  - Most viewed deal


---

## Validation Rules

### Part 01

| Field         | Rule                                                |
|---------------|-----------------------------------------------------|
| `destination` | Cannot be empty                                     |
| `price`       | Must be a positive number                           |
| `rating`      | Must be between **1 and 5**                         |
| `travel_type` | Must be one of: `Budget`, `Luxury`, `Adventure`, `Family` |

### Part 02 

| Rule                                                              |
|--------------------------------------------------------------------|
| `min_price` cannot be negative                                      |
| `max_price` cannot be smaller than `min_price`                     |
| Invalid `sort_by` field returns a proper error response             |
| Empty search keyword returns a meaningful (non-error) response      |
| Unknown `travel_type` is handled gracefully                         |
| Invalid `order` value (anything other than `asc`/`desc`) returns an error |


### Part 03

| Rule                                                                      |
|----------------------------------------------------------------------------|
| Update validation must match create validation (same field rules apply)    |
| Invalid deal ID on update or delete returns a proper `404` error response  |
| Delete operation handles missing deals safely without crashing             |
| View count is only incremented on successful deal retrieval                |



---

## Logging

The API logs key activities to help with monitoring and debugging:

| Log Level         | Used For                                              |
|--------------------|--------------------------------------------------------|
| `logging.info()`    | Successful operations and search requests             |
| `logging.warning()` | Invalid requests (e.g. bad query parameters)           |
| `logging.error()`   | Failed API requests / unexpected errors                |



---


## Statistics Tracking

The `/stats` endpoint tracks the following metrics  across all API activity:

| Metric                  | Description                                      |
|-------------------------|--------------------------------------------------|
| `total_requests`        | Total number of API requests made                |
| `successful_requests`   | Requests that returned a 2xx response            |
| `failed_requests`       | Requests that returned a 4xx or 5xx response     |
| `most_searched_destination` | Destination queried most often via `/deals/search` |
| `most_viewed_deal`      | Deal with the highest view count                 |


---



##  Quick Setup & Installation

Follow the steps below to clone, set up, and run the project locally.

###  Clone the Repository
```bash
git clone https://github.com/Parisa-Reza/Parisa-Reza-travel-deal-management-APIs-flask.git
cd Parisa-Reza-travel-deal-management-APIs-flask
```

###  Create a Virtual Environment
```bash
python3 -m venv venv
```

Activate the virtual environment:

- **macOS / Linux**
  ```bash
  source venv/bin/activate
  ```

###  Install Dependencies
```bash
pip freeze > requirements.txt
pip install -r requirements.txt
```

```bash
cp config.example.py config.py
```
confugure 
> SQLALCHEMY_DATABASE_URI = "sqlite:///travel_deals.db"

### Run the Application
```bash
python3 app.py
```

By default, the server will start on:
```
http://127.0.0.1:5000
```



---

## License

This project was developed as part of the **W3 Engineers Ltd  Internship Assignment **
