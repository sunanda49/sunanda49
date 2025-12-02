// src/App.js
import React, { useEffect, useState } from 'react';
import ChatWindow from './components/ChatWindow';
import Login from './login';
import { auth } from './firebase-config';
import { onAuthStateChanged } from 'firebase/auth';
import { signOut } from "firebase/auth";


function App() {
  const [user, setUser] = useState(null);
  console.log('user',user)

  useEffect(() => {
    const unsubscribe = onAuthStateChanged(auth, (currentUser) => {
      setUser(currentUser);
    });
    return () => unsubscribe();
  }, []);

  return (
    <div>
      <h1>Smart Support Chatbot</h1>
      {user ? <ChatWindow /> : <Login />}
      <button onClick={() => signOut(auth)}>Sign Out</button>
    </div>
  );
}

export default App;
