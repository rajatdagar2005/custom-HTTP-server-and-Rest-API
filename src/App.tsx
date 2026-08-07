// /**
//  * @license
//  * SPDX-License-Identifier: Apache-2.0
//  */

// import { useState, useEffect } from 'react';

// interface User {
//   id: number;
//   name: string;
//   email: string;
// }

// export default function App() {
//   const [users, setUsers] = useState<User[]>([]);
//   const [loading, setLoading] = useState(true);
//   const [error, setError] = useState<string | null>(null);
//   const [newUser, setNewUser] = useState({ name: '', email: '' });
//   const [editingUser, setEditingUser] = useState<User | null>(null);

//   useEffect(() => {
//     fetchUsers();
//   }, []);

//   const fetchUsers = async () => {
//     try {
//       const response = await fetch('/users');
//       if (!response.ok) throw new Error('Failed to fetch users');
//       const data = await response.json();
//       setUsers(data);
//       setError(null);
//     } catch (err) {
//       setError(err instanceof Error ? err.message : 'Unknown error');
//     } finally {
//       setLoading(false);
//     }
//   };

//   const createUser = async () => {
//     if (!newUser.name || !newUser.email) {
//       setError('Name and email are required');
//       return;
//     }
//     try {
//       const response = await fetch('/users', {
//         method: 'POST',
//         headers: { 'Content-Type': 'application/json' },
//         body: JSON.stringify(newUser),
//       });
//       if (!response.ok) {
//         const text = await response.text();
//         throw new Error(text || 'Failed to create user');
//       }
//       setNewUser({ name: '', email: '' });
//       setError(null);
//       fetchUsers();
//     } catch (err) {
//       setError(err instanceof Error ? err.message : 'Unknown error');
//     }
//   };

//   const updateUser = async (user: User) => {
//     try {
//       const response = await fetch(`/users/${user.id}`, {
//         method: 'PUT',
//         headers: { 'Content-Type': 'application/json' },
//         body: JSON.stringify(user),
//       });
//       if (!response.ok) throw new Error('Failed to update user');
//       setEditingUser(null);
//       fetchUsers();
//     } catch (err) {
//       setError(err instanceof Error ? err.message : 'Unknown error');
//     }
//   };

//   const deleteUser = async (id: number) => {
//     try {
//       const response = await fetch(`/users/${id}`, { method: 'DELETE' });
//       if (!response.ok) throw new Error('Failed to delete user');
//       fetchUsers();
//     } catch (err) {
//       setError(err instanceof Error ? err.message : 'Unknown error');
//     }
//   };

//   if (loading) return <div className="p-8 text-center text-gray-600">Loading...</div>;

//   return (
//     <div className="min-h-screen bg-gray-100 p-8">
//       <div className="max-w-4xl mx-auto">
//         <h1 className="text-3xl font-bold mb-2 text-gray-800">User Management</h1>
//         <p className="text-gray-600 mb-6">Manage users with the Python REST API backend</p>

//         {error && (
//           <div className="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded">
//             {error}
//           </div>
//         )}

//         {/* Add User Form */}
//         <div className="mb-6 p-6 bg-white rounded-lg shadow">
//           <h2 className="text-lg font-semibold mb-4 text-gray-800">Add New User</h2>
//           <div className="flex gap-2 mb-3">
//             <input
//               type="text"
//               placeholder="Name"
//               value={newUser.name}
//               onChange={(e) => setNewUser({ ...newUser, name: e.target.value })}
//               className="border border-gray-300 p-2 flex-1 rounded"
//             />
//             <input
//               type="email"
//               placeholder="Email"
//               value={newUser.email}
//               onChange={(e) => setNewUser({ ...newUser, email: e.target.value })}
//               className="border border-gray-300 p-2 flex-1 rounded"
//             />
//             <button
//               onClick={createUser}
//               className="bg-blue-500 hover:bg-blue-600 text-white px-6 py-2 rounded font-medium"
//             >
//               Add User
//             </button>
//           </div>
//         </div>

//         {/* Users List */}
//         <div className="space-y-3">
//           {users.length === 0 ? (
//             <div className="p-6 bg-white rounded-lg shadow text-center text-gray-600">
//               No users found. Create one to get started!
//             </div>
//           ) : (
//             users.map((user) => (
//               <div key={user.id} className="p-6 bg-white rounded-lg shadow flex justify-between items-center">
//                 {editingUser?.id === user.id ? (
//                   <div className="flex gap-2 flex-1">
//                     <input
//                       type="text"
//                       value={editingUser.name}
//                       onChange={(e) => setEditingUser({ ...editingUser, name: e.target.value })}
//                       className="border border-gray-300 p-2 flex-1 rounded"
//                     />
//                     <input
//                       type="email"
//                       value={editingUser.email}
//                       onChange={(e) => setEditingUser({ ...editingUser, email: e.target.value })}
//                       className="border border-gray-300 p-2 flex-1 rounded"
//                     />
//                     <button
//                       onClick={() => updateUser(editingUser)}
//                       className="bg-green-500 hover:bg-green-600 text-white px-4 py-2 rounded font-medium"
//                     >
//                       Save
//                     </button>
//                     <button
//                       onClick={() => setEditingUser(null)}
//                       className="bg-gray-500 hover:bg-gray-600 text-white px-4 py-2 rounded font-medium"
//                     >
//                       Cancel
//                     </button>
//                   </div>
//                 ) : (
//                   <>
//                     <div>
//                       <div className="font-semibold text-gray-800">{user.name}</div>
//                       <div className="text-gray-600 text-sm">{user.email}</div>
//                     </div>
//                     <div className="flex gap-2">
//                       <button
//                         onClick={() => setEditingUser(user)}
//                         className="bg-yellow-500 hover:bg-yellow-600 text-white px-4 py-2 rounded font-medium"
//                       >
//                         Edit
//                       </button>
//                       <button
//                         onClick={() => deleteUser(user.id)}
//                         className="bg-red-500 hover:bg-red-600 text-white px-4 py-2 rounded font-medium"
//                       >
//                         Delete
//                       </button>
//                     </div>
//                   </>
//                 )}
//               </div>
//             ))
//           )}
//         </div>
//       </div>
//     </div>
//   );
// }

/**
 * @license
 * SPDX-License-Identifier: Apache-2.0
 */

import { useState, useEffect } from "react";

interface User {
  id: number;
  name: string;
  email: string;
}

const API_URL = import.meta.env.VITE_API_URL || "";

export default function App() {
  const [users, setUsers] = useState<User[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  const [newUser, setNewUser] = useState({
    name: "",
    email: "",
  });

  const [editingUser, setEditingUser] =
    useState<User | null>(null);

  useEffect(() => {
    fetchUsers();
  }, []);

  const fetchUsers = async () => {
    try {
      const response = await fetch(
        `${API_URL}/users`
      );

      if (!response.ok) {
        throw new Error("Failed to fetch users");
      }

      const data = await response.json();

      setUsers(data);
      setError(null);

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unknown error"
      );
    } finally {
      setLoading(false);
    }
  };

  const createUser = async () => {
    if (!newUser.name || !newUser.email) {
      setError("Name and email are required");
      return;
    }

    try {
      const response = await fetch(
        `${API_URL}/users`,
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(newUser),
        }
      );

      if (!response.ok) {
        const text = await response.text();

        throw new Error(
          text || "Failed to create user"
        );
      }

      setNewUser({
        name: "",
        email: "",
      });

      setError(null);

      fetchUsers();

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unknown error"
      );
    }
  };

  const updateUser = async (user: User) => {
    try {
      const response = await fetch(
        `${API_URL}/users/${user.id}`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(user),
        }
      );

      if (!response.ok) {
        throw new Error(
          "Failed to update user"
        );
      }

      setEditingUser(null);

      fetchUsers();

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unknown error"
      );
    }
  };

  const deleteUser = async (id: number) => {
    try {
      const response = await fetch(
        `${API_URL}/users/${id}`,
        {
          method: "DELETE",
        }
      );

      if (!response.ok) {
        throw new Error(
          "Failed to delete user"
        );
      }

      fetchUsers();

    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : "Unknown error"
      );
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        Loading...
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-100 p-8">

      <div className="max-w-4xl mx-auto">

        <h1 className="text-3xl font-bold mb-2 text-gray-800">
          User Management
        </h1>

        <p className="text-gray-600 mb-6">
          Manage users with the Python REST API backend
        </p>

        {error && (
          <div className="
            mb-4
            p-3
            bg-red-100
            border
            border-red-400
            text-red-700
            rounded
          ">
            {error}
          </div>
        )}

        {/* Add User */}

        <div className="
          mb-6
          p-6
          bg-white
          rounded-lg
          shadow
        ">

          <h2 className="
            text-lg
            font-semibold
            mb-4
            text-gray-800
          ">
            Add New User
          </h2>

          <div className="
            flex
            gap-2
            mb-3
          ">

            <input
              type="text"
              placeholder="Name"
              value={newUser.name}
              onChange={(e) =>
                setNewUser({
                  ...newUser,
                  name: e.target.value,
                })
              }
              className="
                border
                border-gray-300
                p-2
                flex-1
                rounded
              "
            />

            <input
              type="email"
              placeholder="Email"
              value={newUser.email}
              onChange={(e) =>
                setNewUser({
                  ...newUser,
                  email: e.target.value,
                })
              }
              className="
                border
                border-gray-300
                p-2
                flex-1
                rounded
              "
            />

            <button
              onClick={createUser}
              className="
                bg-blue-500
                hover:bg-blue-600
                text-white
                px-6
                py-2
                rounded
                font-medium
              "
            >
              Add User
            </button>

          </div>
        </div>

        {/* Users */}

        <div className="space-y-3">

          {users.length === 0 ? (

            <div className="
              p-6
              bg-white
              rounded-lg
              shadow
              text-center
              text-gray-600
            ">
              No users found.
              Create one to get started!
            </div>

          ) : (

            users.map((user) => (

              <div
                key={user.id}
                className="
                  p-6
                  bg-white
                  rounded-lg
                  shadow
                  flex
                  justify-between
                  items-center
                "
              >

                {editingUser?.id === user.id ? (

                  <div className="
                    flex
                    gap-2
                    flex-1
                  ">

                    <input
                      type="text"
                      value={editingUser.name}
                      onChange={(e) =>
                        setEditingUser({
                          ...editingUser,
                          name: e.target.value,
                        })
                      }
                      className="
                        border
                        border-gray-300
                        p-2
                        flex-1
                        rounded
                      "
                    />

                    <input
                      type="email"
                      value={editingUser.email}
                      onChange={(e) =>
                        setEditingUser({
                          ...editingUser,
                          email: e.target.value,
                        })
                      }
                      className="
                        border
                        border-gray-300
                        p-2
                        flex-1
                        rounded
                      "
                    />

                    <button
                      onClick={() =>
                        updateUser(editingUser)
                      }
                      className="
                        bg-green-500
                        hover:bg-green-600
                        text-white
                        px-4
                        py-2
                        rounded
                        font-medium
                      "
                    >
                      Save
                    </button>

                    <button
                      onClick={() =>
                        setEditingUser(null)
                      }
                      className="
                        bg-gray-500
                        hover:bg-gray-600
                        text-white
                        px-4
                        py-2
                        rounded
                        font-medium
                      "
                    >
                      Cancel
                    </button>

                  </div>

                ) : (

                  <>

                    <div>

                      <div className="
                        font-semibold
                        text-gray-800
                      ">
                        {user.name}
                      </div>

                      <div className="
                        text-gray-600
                        text-sm
                      ">
                        {user.email}
                      </div>

                    </div>

                    <div className="
                      flex
                      gap-2
                    ">

                      <button
                        onClick={() =>
                          setEditingUser(user)
                        }
                        className="
                          bg-yellow-500
                          hover:bg-yellow-600
                          text-white
                          px-4
                          py-2
                          rounded
                          font-medium
                        "
                      >
                        Edit
                      </button>

                      <button
                        onClick={() =>
                          deleteUser(user.id)
                        }
                        className="
                          bg-red-500
                          hover:bg-red-600
                          text-white
                          px-4
                          py-2
                          rounded
                          font-medium
                        "
                      >
                        Delete
                      </button>

                    </div>

                  </>

                )}

              </div>

            ))

          )}

        </div>

      </div>

    </div>
  );
}