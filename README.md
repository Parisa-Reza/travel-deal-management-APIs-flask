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
- View recently accessed deals
- Reusable filtering logic shared across endpoints
- Centralized, reusable query parameter validation
- Logging of search activity, invalid requests, failed requests, and successful operations
- Proper error handling and HTTP status codes for edge cases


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
- Returns the list of deals that were most recently accessed/viewed through the API. This functionality has been tracked by in memory list of deal id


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

All query parameter validation logic is centralized and reusable across the search, filter, and sort endpoints.

---

## Logging

The API logs key activities to help with monitoring and debugging:

| Log Level         | Used For                                              |
|--------------------|--------------------------------------------------------|
| `logging.info()`    | Successful operations and search requests             |
| `logging.warning()` | Invalid requests (e.g. bad query parameters)           |
| `logging.error()`   | Failed API requests / unexpected errors                |



---

## Edge Cases Handled
- Empty search keyword
- Invalid filter range (`max_price` < `min_price`)
- Negative price filters
- Invalid sorting field or order
- Unknown travel type

---



##  Quick Setup & Installation

Follow the steps below to clone, set up, and run the project locally.

###  Clone the Repository
```bash
git clone https://github.com/Parisa-Reza/travel-deal-management-APIs-flask.git
cd travel-deal-management-APIs-flask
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

This project was developed as part of the **W3 Engineers Ltd  Internship Assignment (part 01 and part 02)**
