import React from 'react';
import { BrowserRouter, Routes, Route, Navigate, useNavigate } from 'react-router-dom';
import Dashboard from './pages/Dashboard';
import Login from './pages/Login';
import Register from './pages/Register';
import UserProfilePage from './pages/UserProfilePage';
import ReadingListPage from './pages/ReadingListPage';
import DiscussionPage from './pages/DiscussionPage';
import API from './api';
import LoginPage from './pages/LoginPage'
import RegisterPage from './pages/RegisterPage'
import UserPage from './pages/UserPage'

const PrivateRoute = ({ children }) =>
  localStorage.getItem('token') ? children : <Navigate to="/login" replace />;

function AppRoutes() {
  const navigate = useNavigate();
  const [dark, setDark] = React.useState(() => localStorage.getItem('theme') === 'dark');

  React.useEffect(() => {
    document.documentElement.classList.toggle('dark', dark);
    localStorage.setItem('theme', dark ? 'dark' : 'light');
  }, [dark]);

  const onLogout = () => {
    localStorage.removeItem('token');
    localStorage.removeItem('display_name');
    localStorage.removeItem('user_id');
    localStorage.removeItem('user_email');
    navigate('/login');
  };

  return (
    <Routes>
      <Route path="/dashboard" element={<PrivateRoute><Dashboard dark={dark} setDark={setDark} onLogout={onLogout} /></PrivateRoute>} />
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/users/:id" element={<PrivateRoute><UserProfilePage /></PrivateRoute>} />
      <Route path="/reading_lists" element={<PrivateRoute><ReadingListPage /></PrivateRoute>} />
      <Route path="/discussions" element={<PrivateRoute><DiscussionPage /></PrivateRoute>} />

      <Route path="/user" element={<PrivateRoute><UserPage /></PrivateRoute>} />
      <Route path="*" element={<Navigate to="/dashboard" replace />} />
      <Route path="/" element={<Navigate to="/dashboard" replace />} />
    </Routes>
  );
}

export default function App() {
  return (<BrowserRouter><AppRoutes /></BrowserRouter>);
}