import React, { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import API from '../api';

const UserProfilePage = () => {
  const { id } = useParams();
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  const fetchUser = async () => {
    try {
      const res = await API.get(`/users/${id}`);
      setUser(res.data);
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchUser();
  }, [id]);

  return (
    <div className="animate-fade-in-up p-6">
      {loading ? (
        <div className="skeleton h-16" />
      ) : (
        <div className="bg-white dark:bg-slate-800 border border-slate-100 dark:border-slate-700 p-5 rounded-md">
          <h2 className="text-xl font-bold text-slate-900 dark:text-white">{user.username}</h2>
          <p className="text-slate-500 dark:text-slate-400">User ID: {user.id}</p>
        </div>
      )}
    </div>
  );
};

export default UserProfilePage;