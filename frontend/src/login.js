// src/Login.js
import React from "react";
import { GoogleAuthProvider, signInWithPopup, getIdToken } from "firebase/auth";
import { auth } from "./firebase-config";
import axios from "axios";

const Login = () => {
  const handleGoogleLogin = async () => {
    const provider = new GoogleAuthProvider();
    try {
      const result = await signInWithPopup(auth, provider);
      const user = result.user;
      console.log("User info:", user);
      const idToken =await getIdToken(user);
      localStorage.setItem("token", idToken);

      axios.interceptors.request.use(async (config) => {
  const user = auth.currentUser;
  if (user) {
    const token = await user.getIdToken();  // This is the Firebase JWT
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
      
    } catch (error) {
      console.error("Error during sign-in:", error);
    }
  };

  return <button onClick={handleGoogleLogin}>Sign in with Google</button>;
};

export default Login;
