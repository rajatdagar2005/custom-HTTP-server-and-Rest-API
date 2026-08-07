# import json
# from handlers.user_handler import (
#     handle_get_users, 
#     handle_get_user_by_id, 
#     handle_create_user, 
#     handle_update_user, 
#     handle_delete_user
# ) 

# def route_request(request):
#     """
#     Dispatches the request to the appropriate handler based on method and path.
#     Returns (status_code, content, content_type)
#     """
#     method = request.method
#     path = request.path

#     # Logging
#     print(f"Routing: {method} {path}")

#     # GET / (Home Page)
#     if method == "GET" and path == "/":
#         html = """
#         <html>
#             <head><title>Python Server</title></head>
#             <body style="font-family: sans-serif; padding: 50px; text-align: center;">
#                 <h1>🚀 HTTP Web Server Running</h1>
#                 <p>Custom-built using Python Sockets & Threading.</p>
#                 <div style="margin-top: 20px; color: #666;">
#                     Try visiting <a href="/users">/users</a> or use Postman for REST testing.
#                 </div>
#             </body>
#         </html>
#         """
#         return 200, html, "text/html"

#     # API Routes
#     if path == "/users":
#         if method == "GET":
#             code, data = handle_get_users(request)
#             return code, json.dumps(data), "application/json"
#         elif method == "POST":
#             code, data = handle_create_user(request)
#             return code, json.dumps(data), "application/json"

#     # Dynamic Routes like /users/{id}
#     if path.startswith("/users/"):
#         parts = path.split("/")
#         if len(parts) == 3:
#             user_id = parts[2]
#             if method == "GET":
#                 code, data = handle_get_user_by_id(request, user_id)
#                 return code, json.dumps(data), "application/json"
#             elif method == "PUT":
#                 code, data = handle_update_user(request, user_id)
#                 return code, json.dumps(data), "application/json"
#             elif method == "DELETE":
#                 code, data = handle_delete_user(request, user_id)
#                 return code, json.dumps(data), "application/json"

#     # 404 Not Found
#     return 404, json.dumps({"error": "Path not found"}), "application/json"

import json

from handlers.user_handler import (
    handle_get_users,
    handle_get_user_by_id,
    handle_create_user,
    handle_update_user,
    handle_delete_user,
)


def route_request(request):
    """
    Dispatches the request to the appropriate handler
    based on method and path.

    Returns:
        (status_code, content, content_type)
    """

    method = request.method
    path = request.path

    print(f"Routing: {method} {path}")

    # CORS preflight
    if method == "OPTIONS":
        return 204, "", "text/plain"

    # Home page
    if method == "GET" and path == "/":
        html = """
        <html>
            <head>
                <title>Python HTTP Server</title>
            </head>

            <body style="
                font-family: sans-serif;
                padding: 50px;
                text-align: center;
            ">

                <h1>🚀 HTTP Web Server Running</h1>

                <p>
                    Custom-built using Python
                    Sockets & Threading.
                </p>

                <div style="
                    margin-top: 20px;
                    color: #666;
                ">

                    Try visiting
                    <a href="/users">/users</a>
                    or use Postman for REST testing.

                </div>

            </body>
        </html>
        """

        return 200, html, "text/html"

    # GET /users
    if path == "/users":

        if method == "GET":
            code, data = handle_get_users(request)

            return (
                code,
                json.dumps(data),
                "application/json"
            )

        # POST /users
        elif method == "POST":
            code, data = handle_create_user(request)

            return (
                code,
                json.dumps(data),
                "application/json"
            )

    # Dynamic routes /users/{id}
    if path.startswith("/users/"):

        parts = path.split("/")

        if len(parts) == 3:

            user_id = parts[2]

            # GET /users/{id}
            if method == "GET":
                code, data = handle_get_user_by_id(
                    request,
                    user_id
                )

                return (
                    code,
                    json.dumps(data),
                    "application/json"
                )

            # PUT /users/{id}
            elif method == "PUT":
                code, data = handle_update_user(
                    request,
                    user_id
                )

                return (
                    code,
                    json.dumps(data),
                    "application/json"
                )

            # DELETE /users/{id}
            elif method == "DELETE":
                code, data = handle_delete_user(
                    request,
                    user_id
                )

                return (
                    code,
                    json.dumps(data),
                    "application/json"
                )

    # 404
    return (
        404,
        json.dumps({
            "error": "Path not found"
        }),
        "application/json"
    )