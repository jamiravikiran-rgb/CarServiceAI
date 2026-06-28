Customer
    │
    ▼
Flutter Mobile App
    │
    ▼
FastAPI Backend
    │
    ├── User Authentication
    ├── Vehicle Management
    ├── Service Booking
    ├── AI Recommendations
    │
    ▼
PostgreSQL Database
    │
    ▼
Response (JSON)
    │
    ▼
Flutter App shows the result


1. What is an API?

API (Application Programming Interface) is simply a way for two applications to communicate.

Think of it like this:

Customer → Talks to Service Advisor
Service Advisor → Talks to Mechanic
Mechanic → Repairs Car
Service Advisor → Gives response back to Customer

The customer never goes directly to the mechanic.

Similarly:

Mobile App
      │
      ▼
    API
      │
      ▼
 Database / AI / Backend

The API acts as the middle layer.

In your Car Service AI project:

Customer opens app
        │
        ▼
Books Service
        │
        ▼
POST /book-service
        │
        ▼
Backend
        │
        ▼
Database

The mobile app never talks directly to the database.

2. What is FastAPI?

FastAPI is a Python framework used to build APIs quickly.

You wrote:

from fastapi import FastAPI

app = FastAPI()

This creates your backend application.

When you wrote:

@app.get("/")

you told FastAPI:

"If someone visits '/', run this function."

FastAPI automatically:

Starts a web server.
Accepts HTTP requests.
Sends JSON responses.
Generates Swagger documentation (/docs).

That's why you saw:

http://127.0.0.1:8000/docs

without writing any documentation yourself.

3. What is JSON?

JSON (JavaScript Object Notation) is the standard format used to exchange data.

For example:

{
    "name": "Ravi",
    "experience": 10,
    "city": "Hyderabad"
}

This is similar to a Python dictionary:

{
    "name": "Ravi",
    "experience": 10,
    "city": "Hyderabad"
}

When your browser showed:

{
    "message": "Welcome to Car Service AI"
}

your API returned JSON.

Almost every modern application—WhatsApp, Amazon, Google Maps, Swiggy—uses JSON to communicate.

4. What is an Endpoint?

An endpoint is simply the address of an API.

Examples:

/
/health
/cars
/customers

Each endpoint performs a specific task.

For example:

GET /cars

returns the list of cars.

POST /cars

creates a new car.

Think of endpoints like different counters in a service center:

Reception
Billing
Service
Delivery

Each counter has its own purpose.

5. What is a Route?

A route maps a URL to a Python function.

For example:

@app.get("/cars")
def get_cars():
    return ["Honda", "Hyundai"]

Here:

/cars

is the route.

Whenever someone visits:

http://127.0.0.1:8000/cars

FastAPI automatically calls:

get_cars()

You can think of it like a traffic signal directing vehicles to the correct destination.

6. How does the browser talk to the backend?

When you entered:

http://127.0.0.1:8000/

this happened:

Browser
   │
   │ GET /
   ▼
FastAPI Server
   │
Runs home()
   ▼
Returns JSON
   ▼
Browser displays response

In your code:

@app.get("/")
def home():
    return {
        "message": "Welcome to Car Service AI"
    }

the browser sent a GET request, FastAPI executed the home() function, and the browser displayed the JSON response.

7. How will a mobile app call your backend?

Later, when we build the Flutter app, it will work exactly the same way.

Flutter App
      │
      │ GET /cars
      ▼
FastAPI
      │
      ▼
Database
      │
      ▼
JSON Response
      │
      ▼
Flutter displays list of cars

For example, if a user taps "My Service History", the app might send:

GET /service-history/101

The backend could return:

[
    {
        "service": "Oil Change",
        "date": "2026-06-20"
    },
    {
        "service": "Brake Inspection",
        "date": "2026-03-15"
    }
]

The Flutter app would then display those records in a user-friendly screen.