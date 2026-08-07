# Custom Python HTTP Server & REST API

A fully functional HTTP server built from scratch using Python's `socket` and `threading` libraries — no Flask, FastAPI, Django, or Express involved. The project includes a modular router, a manual HTTP request parser, multi-threaded client handling, and a RESTful API for user management, paired with a React + TypeScript frontend.

## 🌐 Live Demo

| Service | URL |
|---|---|
| Frontend | https://custom-http-server-frontend.onrender.com |
| Backend API | https://custom-http-server-api.onrender.com |
| Users API | https://custom-http-server-api.onrender.com/users |

## ✨ Features

- Custom HTTP server built using raw Python sockets
- Multi-threaded client handling
- Manual HTTP request parsing (method, path, headers, body)
- Custom request routing
- RESTful CRUD API
- JSON-based data persistence
- JSON request and response handling
- Standard HTTP status code handling
- CORS support for frontend/backend communication
- React + TypeScript frontend with Vite and Tailwind CSS
- Production deployment on Render (Web Service + Static Site)

## 🔧 Tech Stack

**Backend:** Python 3, Python `socket`, Python `threading`, JSON, HTTP/1.1 concepts
**Frontend:** React, TypeScript, Vite, Tailwind CSS
**Deployment:** Git, GitHub, Render

## 📁 Project Structure

- `server.py` — Main entry point. Handles socket creation, binding, listening, client connections, and multi-threading.
- `router.py` — Maps HTTP methods and paths to the appropriate request handlers.
- `handlers/user_handler.py` — Business logic for the `/users` CRUD API.
- `utils/parser.py` — Manually parses raw HTTP request bytes into structured `HTTPRequest` objects.
- `data.json` — Stores user data for JSON-based persistence.
- `src/App.tsx` — React frontend for managing users.
- `src/main.tsx` — React application entry point.
- `src/index.css` — Frontend styling.
- `vite.config.ts` — Vite configuration and development proxy.
- `requirements.txt` — Python dependencies.

## 🏗️ Architecture

```text
React Frontend
      │
      │ HTTP Requests (fetch)
      ▼
Custom Python HTTP Server
      │
      ▼
HTTP Request Parser
      │
      ▼
Router
      │
      ▼
User Handlers
      │
      ▼
data.json
```

## 🔌 API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Home page |
| GET | `/users` | Get all users |
| GET | `/users/{id}` | Get a specific user |
| POST | `/users` | Create a new user |
| PUT | `/users/{id}` | Update an existing user |
| DELETE | `/users/{id}` | Delete a user |

## 📡 Sample Requests

### 1. Get All Users

Local:
```bash
curl http://localhost:3000/users
```

Production:
```bash
curl https://custom-http-server-api.onrender.com/users
```

### 2. Get a Specific User

```bash
curl https://custom-http-server-api.onrender.com/users/1
```

### 3. Create a User

```bash
curl -X POST https://custom-http-server-api.onrender.com/users \
     -H "Content-Type: application/json" \
     -d '{"name":"Charlie","email":"charlie@example.com"}'
```

Example response:
```json
{
  "name": "Charlie",
  "email": "charlie@example.com",
  "id": 6
}
```

### 4. Update a User

```bash
curl -X PUT https://custom-http-server-api.onrender.com/users/1 \
     -H "Content-Type: application/json" \
     -d '{"name":"Alice Wonderland"}'
```

### 5. Delete a User

```bash
curl -X DELETE https://custom-http-server-api.onrender.com/users/2
```

Example response:
```json
{
  "message": "User deleted"
}
```

## ⚙️ How to Run Locally

### Prerequisites

Make sure the following are installed:

- Python 3
- Node.js
- npm
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/rajatdagar2005/custom-HTTP-server-and-Rest-API.git
cd custom-HTTP-server-and-Rest-API
```

### 2. Start the Backend

```bash
python server.py
```

The backend will run on `http://localhost:3000`. You should see:

```
✅ Server running on http://localhost:3000
📡 Waiting for connections...
```

### 3. Start the Frontend

Open a second terminal and run:

```bash
npm install
npm run dev
```

The frontend will run on `http://localhost:5173`.

### 🏭 Production Build

To create the frontend production build:

```bash
npm run build
```

The production files will be generated inside `dist/`.

## 🧵 Concurrency

The server uses Python's `threading` library to handle multiple clients concurrently. Each incoming socket connection is handled by a separate thread:

```python
client_thread = threading.Thread(
    target=handle_client,
    args=(client_socket, address)
)

client_thread.daemon = True
client_thread.start()
```

This allows multiple clients to communicate with the server simultaneously.

## 📦 HTTP Request Parsing

The server manually parses raw HTTP requests received from TCP sockets, extracting the HTTP method, request path, headers, request body, and JSON payload.

For example:

```
POST /users HTTP/1.1
Content-Type: application/json

{"name":"Charlie","email":"charlie@example.com"}
```

is parsed into a structured `HTTPRequest` object.

## 🔀 Routing

`router.py` dispatches requests according to their HTTP method and path:

```
GET    /users
POST   /users
GET    /users/{id}
PUT    /users/{id}
DELETE /users/{id}
```

Each route is forwarded to the appropriate handler in `handlers/user_handler.py`.

## 👤 CRUD Operations

The API supports complete CRUD functionality:

- Create → POST
- Read → GET
- Update → PUT
- Delete → DELETE

User information is persisted using `data.json`.

## 🌐 Frontend

The React frontend provides a user management interface with:

- View users
- Add users
- Edit users
- Delete users
- Loading state
- Error handling
- REST API integration

The frontend communicates with the Python backend using HTTP `fetch()` requests.

## 🔐 CORS

The custom HTTP server includes CORS headers so that the deployed React frontend can communicate with the deployed Python API.

```
Access-Control-Allow-Origin: *
Access-Control-Allow-Methods: GET, POST, PUT, DELETE, OPTIONS
Access-Control-Allow-Headers: Content-Type
```

## 📊 HTTP Status Codes

The server supports standard HTTP status codes including:

| Status Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 404 | Not Found |
| 500 | Internal Server Error |

## 🧠 Implementation Details

The project demonstrates how a basic web server works internally without relying on backend frameworks such as Flask, FastAPI, Django, or Express.

The request processing flow is:

```
TCP Connection
      ↓
Raw HTTP Request
      ↓
Request Parser
      ↓
Router
      ↓
Request Handler
      ↓
Business Logic
      ↓
HTTP Response
```

The project provides hands-on implementation of:

- TCP socket programming
- HTTP request parsing
- HTTP response construction
- Multi-threading
- Routing
- REST API design
- CRUD operations
- JSON serialization
- CORS
- Frontend/backend communication
- Production deployment

## 🌍 Deployment

The application is deployed using Render.

### Backend

The custom Python HTTP server runs as a Render Web Service.

```
GitHub
   ↓
Render Web Service
   ↓
Python server.py
```

Backend: https://custom-http-server-api.onrender.com

### Frontend

The React/Vite application runs as a Render Static Site.

```
GitHub
   ↓
Render Static Site
   ↓
React + Vite
```

Frontend: https://custom-http-server-frontend.onrender.com

## ⚠️ Limitations

This project is primarily designed for learning and demonstrating HTTP server and networking fundamentals.

The current implementation uses a JSON file for persistence instead of a production database and implements a simplified subset of HTTP functionality.

For production applications, established web frameworks, production-grade HTTP servers, and proper database systems would generally be preferred.

## 🚧 Future Improvements

Potential improvements include:

- HTTP keep-alive connections
- More complete HTTP/1.1 support
- Request validation
- Authentication and authorization
- Database integration
- Middleware support
- Structured logging
- Rate limiting
- Automated unit and integration tests
- Docker support
- HTTPS/TLS support
- Improved error handling

## 👨‍💻 Author

**Rajat Dagar**
B.Tech CSE

GitHub: https://github.com/rajatdagar2005

## ⭐ Project

If you found this project useful, consider giving the repository a ⭐ on GitHub.
