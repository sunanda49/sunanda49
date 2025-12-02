// Import the functions you need from the SDKs you need
import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
// TODO: Add SDKs for Firebase products that you want to use
// https://firebase.google.com/docs/web/setup#available-libraries

// Your web app's Firebase configuration
const firebaseConfig = {
  apiKey: "AIzaSyB8lFQT3SzMcRPGG4D04fz9e6pADxyUXF0",
  authDomain: "smart-chatbot-510f4.firebaseapp.com",
  projectId: "smart-chatbot-510f4",
  storageBucket: "smart-chatbot-510f4.firebasestorage.app",
  messagingSenderId: "229002934162",
  appId: "1:229002934162:web:e212273abd72a9afd9334b"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
export const auth = getAuth(app);
export default app;
