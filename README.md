# Custom Python HTTP Server & REST API

This project implements a fully functional HTTP server from scratch using Python's `socket` and `threading` libraries. It includes a modular router, request parser, and a RESTful API for user management.

## Project Structure

- `server.py`: The main entry point. Handles socket binding, listening, and multi-threading for client connections.
- `router.py`: Maps HTTP methods and paths to the appropriate logic handlers.
- `handlers/user_handler.py`: Contains the actual business logic for the `/users` API (CRUD).
- `utils/parser.py`: Manually parses raw bytes from the socket into structured `HTTPRequest` objects.
- `data.json`: A simple JSON database for user persistence.

## How to Run

1. Ensure Python 3 is installed.
2. Run the backend API server:
   ```bash
   python server.py
   ```
3. Open a second terminal and start the frontend:
   ```bash
   npm install
   npm run dev
   ```
4. The backend will run on `http://localhost:3000` and the frontend will run on `http://localhost:5173`.

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Home page (HTML) |
| GET | `/users` | List all users (JSON) |
| GET | `/users/{id}` | Get a specific user |
| POST | `/users` | Create a new user (expects JSON body) |
| PUT | `/users/{id}` | Update a user (expects JSON body) |
| DELETE| `/users/{id}` | Delete a user |

## Sample Requests

### 1. Get All Users
```bash
curl http://localhost:3000/users
```

### 2. Create a User
```bash
curl -X POST http://localhost:3000/users \
     -H "Content-Type: application/json" \
     -d '{"name": "Charlie", "email": "charlie@example.com"}'
```

### 3. Update a User
```bash
curl -X PUT http://localhost:3000/users/1 \
     -H "Content-Type: application/json" \
     -d '{"name": "Alice Wonderland"}'
```

### 4. Delete a User
```bash
curl -X DELETE http://localhost:3000/users/2
```

## Implementation Details

- **Concurrency**: Uses `threading.Thread` to handle multiple clients simultaneously.
- **Request Parsing**: Manual string manipulation of raw HTTP headers and body.
- **State Management**: Users are stored in memory and synchronized with `data.json`.
- **Status Codes**: Returns standard HTTP codes like `200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`.
